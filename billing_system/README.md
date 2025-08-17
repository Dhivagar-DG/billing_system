# Billing System (Django)

A mini billing & invoicing system built with Django.

## Features
- Products with stock, price, and tax.
- Billing page to add multiple product lines dynamically.
- Denomination inputs with **bounded change-making** based on shop inventory.
- Generates invoice and **sends email asynchronously** (console backend).
- View customer's past purchases and drill down to item details.
- Seed script to load demo products and cash denominations.

## Assumptions
- The customer's **Paid Amount must equal** the sum of the denomination counts provided.
- Change must be **exactly** possible from shop's current denominations; otherwise the bill is not finalized and an error is shown.
- Email backend uses Django's **console backend** for easy evaluation (prints to terminal). Replace with SMTP if needed.

## Quick Start

```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser  # optional, to access /admin
python manage.py seed_products

python manage.py runserver
```

- Open http://127.0.0.1:8000 to use the billing page.
- Admin at http://127.0.0.1:8000/admin

## How to Test
1. Use email like `test@example.com`.
2. Add product rows with IDs such as `P001`, `P002` (see seed data).
3. Enter denomination counts (e.g., ₹500 x 1, ₹100 x 1) **and** set Paid Amount to match.
4. Submit to generate bill and view Page 2. Check your run console for the emailed invoice text.

## Changing Denominations
Edit counts in the Admin under **Cash Denomination** or modify `seed_products` to set starting inventory.

## Notes
- Code uses atomic transactions and input validation.
- Minimal CSS; focus on Model & View logic per the task requirements.
