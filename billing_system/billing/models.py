from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    product_id = models.CharField(max_length=50, unique=True)
    available_stocks = models.PositiveIntegerField()
    unit_price = models.FloatField()
    tax_percentage = models.FloatField()

    def __str__(self):
        return f"{self.name} ({self.product_id})"

class Customer(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email

class Purchase(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    total_amount = models.FloatField()
    paid_amount = models.FloatField()
    change_given = models.JSONField(default=dict)

    def __str__(self):
        return f"Purchase #{self.id} - {self.customer.email}"

class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    price_with_tax = models.FloatField()

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

class CashDenomination(models.Model):
    value = models.PositiveIntegerField(unique=True)
    count = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-value"]

    def __str__(self):
        return f"{self.value} x {self.count}"
