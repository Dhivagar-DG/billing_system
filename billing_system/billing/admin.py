from django.contrib import admin
from .models import Product, Customer, Purchase, PurchaseItem, CashDenomination

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "product_id", "available_stocks", "unit_price", "tax_percentage")
    search_fields = ("name", "product_id")

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("email",)
    search_fields = ("email",)

class PurchaseItemInline(admin.TabularInline):
    model = PurchaseItem
    extra = 0

@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "date", "total_amount", "paid_amount")
    inlines = [PurchaseItemInline]

@admin.register(CashDenomination)
class CashDenominationAdmin(admin.ModelAdmin):
    list_display = ("value", "count")
    ordering = ("-value",)
