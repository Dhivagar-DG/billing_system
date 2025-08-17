from django.core.management.base import BaseCommand
from billing.models import Product, CashDenomination

class Command(BaseCommand):
    help = "Seed initial products and cash denominations"

    def handle(self, *args, **kwargs):
        products = [
            {"name": "Apple", "product_id": "P001", "available_stocks": 100, "unit_price": 10.0, "tax_percentage": 5.0},
            {"name": "Banana", "product_id": "P002", "available_stocks": 150, "unit_price": 5.0, "tax_percentage": 2.0},
            {"name": "Milk (1L)", "product_id": "P003", "available_stocks": 50, "unit_price": 55.0, "tax_percentage": 12.0},
            {"name": "Bread", "product_id": "P004", "available_stocks": 40, "unit_price": 38.0, "tax_percentage": 5.0},
        ]
        for prod in products:
            Product.objects.update_or_create(product_id=prod["product_id"], defaults=prod)

        start_denoms = [
            (500, 100),
            (50, 100),
            (20, 100),
            (10, 100),
            (5, 100),
            (2, 100),
            (1, 100),
        ]
        for val, cnt in start_denoms:
            CashDenomination.objects.update_or_create(value=val, defaults={"count": cnt})

        self.stdout.write(self.style.SUCCESS("Seeded products and denominations."))
