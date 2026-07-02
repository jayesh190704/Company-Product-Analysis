# Generated Dataset Notes

This project uses a generated retail and e-commerce style dataset.
The dataset is realistic enough for a portfolio project but simple enough for a beginner to understand.

## Tables

- `categories.csv`
- `products.csv`
- `customers.csv`
- `orders.csv`
- `order_items.csv`

## Planned size

The generator is designed to create roughly:

- 8 categories
- 144 products
- 1400 customers
- 3800 orders
- around 9000 order items

That gives a total of about 14000 rows across all tables, which matches the project requirement.

## Why this dataset works well

- It supports sales analysis by month, category, product, and customer
- It includes discounts and quantities
- It includes customer location for city, state, and region analysis
- It includes order status and payment method for extra business questions

## How to regenerate

Run:

```bash
python scripts/generate_dataset.py
```

Then load the CSV files into MySQL using:

- `sql/01_create_tables.sql`
- `sql/03_load_generated_csv.sql`
