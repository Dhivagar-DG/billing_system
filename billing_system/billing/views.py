from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.contrib import messages
from django.core.mail import EmailMessage
from threading import Thread
from math import floor

from .models import Product, Customer, Purchase, PurchaseItem, CashDenomination
from .email_handler import prepare_mail

def send_invoice_async(response):
    Thread(target=prepare_mail, args=[response]).start()

def get_denominations():
    return list(CashDenomination.objects.order_by('-value').values_list('value', flat=True))

def calc_total_and_items(product_ids, quantities):
    total = 0.0
    items = []
    for pid, qty in zip(product_ids, quantities):
        if not pid:
            continue
        product = Product.objects.filter(product_id=pid).first()
        if not product:
            raise ValueError(f"Invalid Product ID: {pid}")
        qty = int(qty or 0)
        if qty <= 0:
            raise ValueError(f"Invalid quantity for product {pid}")
        if product.available_stocks < qty:
            raise ValueError(f"Insufficient stock for {product.name}. Available: {product.available_stocks}")
        line_total = (product.unit_price * qty) * (1 + product.tax_percentage / 100)
        items.append((product, qty, line_total))
        total += line_total
    if not items:
        raise ValueError("No valid product lines provided.")
    return total, items

def bounded_change(all_denoms_desc, inventory_map, amount):
    remaining = int(round(amount))
    used = {}
    for d in all_denoms_desc:
        if remaining <= 0:
            break
        avail = inventory_map.get(d, 0)
        take = min(avail, remaining // d)
        if take > 0:
            used[d] = take
            remaining -= d * take
    return used, remaining

def parse_paid_denoms(post_dict):
    denom_counts = {}
    for k, v in post_dict.items():
        if k.startswith("denom_"):
            try:
                val = int(k.split("_", 1)[1])
                count = int(v or 0)
                if count > 0:
                    denom_counts[val] = count
            except Exception:
                pass
    return denom_counts

def billing_form(request):
    denoms = CashDenomination.objects.order_by('-value')
    return render(request, "billing/page1.html", {"denoms": denoms})

@transaction.atomic
def generate_bill(request):
    if request.method != "POST":
        return redirect("billing_form")

    email = request.POST.get("email", "").strip().lower()
    paid_amount_str = request.POST.get("paid_amount", "0").strip()
    product_ids = request.POST.getlist("product_id[]")
    quantities = request.POST.getlist("quantity[]")

    try:
        paid_amount = float(paid_amount_str)
    except ValueError:
        messages.error(request, "Paid amount must be a valid number.")
        return redirect("billing_form")

    try:
        total_amount, items = calc_total_and_items(product_ids, quantities)
    except ValueError as e:
        messages.error(request, str(e))
        return redirect("billing_form")

    if paid_amount < total_amount:
        messages.error(request, f"Paid amount (₹{paid_amount:.2f}) is less than total (₹{total_amount:.2f}).")
        return redirect("billing_form")

    customer_denoms = parse_paid_denoms(request.POST)
    sum_from_denoms = sum(v * k for k, v in customer_denoms.items())

    if int(round(sum_from_denoms)) != int(round(paid_amount)):
        messages.error(request, "Paid amount does not match the sum of provided denominations.")
        return redirect("billing_form")

    customer, _ = Customer.objects.get_or_create(email=email)
    purchase = Purchase.objects.create(customer=customer, total_amount=0, paid_amount=paid_amount, change_given={})

    for product, qty, line_total in items:
        product.available_stocks -= qty
        product.save()
        PurchaseItem.objects.create(purchase=purchase, product=product, quantity=qty, price_with_tax=line_total)

    purchase.total_amount = total_amount

    inv = {cd.value: cd for cd in CashDenomination.objects.all()}
    for val, cnt in customer_denoms.items():
        if val not in inv:
            inv[val] = CashDenomination.objects.create(value=val, count=0)
        inv[val].count += cnt
        inv[val].save()

    change_due = paid_amount - total_amount
    all_denoms_desc = get_denominations()
    inventory_map = {v: inv[v].count for v in inv}
    used_map, remaining = bounded_change(all_denoms_desc, inventory_map, change_due)

    if remaining != 0:
        messages.error(request, "Insufficient denominations in shop to return exact change. Try different payment.")
        raise transaction.TransactionManagementError("Cannot make exact change.")

    for val, cnt in used_map.items():
        inv[val].count -= cnt
        inv[val].save()

    purchase.change_given = used_map
    purchase.save()

    items_obj = [] 
    for it in purchase.items.select_related('product').all():
        unit_price = it.product.unit_price
        qty = it.quantity
        tax_percentage = it.product.tax_percentage
        total_price_without_tax = (unit_price * qty)
        items_obj.append(
            {
                'product_id': it.product.product_id,
                'product_name': it.product.name,
                'unit_price': unit_price,
                'qty': qty,
                'tax': tax_percentage,
                'tax_amount': (total_price_without_tax * tax_percentage) / 100,
                'total_price_without_tax': total_price_without_tax,
                'total_price_item': it.price_with_tax,
            }
        )

    net_price = sum(map(lambda x: x['total_price_item'], items_obj))
    response = {
        "id": purchase.id,
        "total_price_without_tax": sum(map(lambda x: x['total_price_without_tax'], items_obj)),
        "total_tax": sum(map(lambda x: x['tax_amount'], items_obj)),
        "net_price": net_price,
        "rounded_price": floor(net_price),
        "balance": change_due,
        "change_given": used_map,
        "email_id": email,
        "date": purchase.date,
        "items_obj": items_obj,

    }
    
    send_invoice_async(response)

    return render(request, "billing/bill_success.html", {"response": response})


def purchase_history(request):
    email = request.GET.get("email", "").strip().lower()
    purchases = []
    if email:
        customer = Customer.objects.filter(email=email).first()
        if customer:
            purchases = customer.purchase_set.order_by("-date").all()
        else:
            messages.info(request, "No customer found with that email.")
    return render(request, "billing/history.html", {"purchases": purchases, "email": email})

def purchase_detail(request, pk):
    items_obj = [] 
    purchase = get_object_or_404(Purchase, pk=pk)
    for it in purchase.items.select_related('product').all():
        unit_price = it.product.unit_price
        qty = it.quantity
        tax_percentage = it.product.tax_percentage
        total_price_without_tax = (unit_price * qty)
        items_obj.append(
            {
                'product_id': it.product.product_id,
                'product_name': it.product.name,
                'unit_price': unit_price,
                'qty': qty,
                'tax': tax_percentage,
                'tax_amount': (total_price_without_tax * tax_percentage) / 100,
                'total_price_without_tax': total_price_without_tax,
                'total_price_item': it.price_with_tax,
            }
        )

    net_price = sum(map(lambda x: x['total_price_item'], items_obj))
    response = {
        "id": purchase.id,
        "total_price_without_tax": sum(map(lambda x: x['total_price_without_tax'], items_obj)),
        "total_tax": sum(map(lambda x: x['tax_amount'], items_obj)),
        "net_price": net_price,
        "rounded_price": floor(net_price),
        "balance": purchase.paid_amount - purchase.total_amount,
        "change_given": purchase.change_given,
        "email_id": purchase.customer.email,
        "date": purchase.date,
        "items_obj": items_obj,

    }

    
    return render(request, "billing/purchase_detail.html", {"response": response})
