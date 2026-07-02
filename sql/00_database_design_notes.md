# Step 1 - Database Design Notes

This project is based on a simple retail or e-commerce business.
The goal is to track products, customers, orders, and sales performance.

## Why these tables?

### 1. `Categories`
This table stores broad product groups such as Electronics, Fashion, and Beauty.

Why it matters:
- It helps analyze revenue by category.
- It makes product reporting easier.
- It avoids repeating category names in every product row.

### 2. `Products`
This table stores product details such as name, price, cost, stock, and category.

Why it matters:
- It helps compare product sales and profitability.
- It helps identify top-selling and low-selling products.
- It connects each product to a category.

### 3. `Customers`
This table stores customer profile and location details.

Why it matters:
- It helps analyze customer behavior.
- It helps identify top customers.
- It supports city, state, and region level analysis.

### 4. `Orders`
This table stores one row per order.

Why it matters:
- It stores order date and payment method.
- It connects the customer to the transaction.
- It helps calculate total orders, monthly orders, and customer order counts.

### 5. `Order_Items`
This table stores each product purchased inside an order.

Why it matters:
- A single order can contain multiple products.
- It stores quantity, selling price, discount, and line total.
- Most sales and revenue analysis comes from this table.

## Table relationships

- One category can have many products.
- One product belongs to one category.
- One customer can place many orders.
- One order belongs to one customer.
- One order can contain many order items.
- One product can appear in many order items.

## Relationship summary

- `Categories` 1 -> many `Products`
- `Customers` 1 -> many `Orders`
- `Orders` 1 -> many `Order_Items`
- `Products` 1 -> many `Order_Items`

## Why `Order_Items` is necessary

Suppose one customer places one order and buys:
- 1 Wireless Mouse
- 2 Face Wash
- 1 Backpack

If we only had an `Orders` table, there would be no clean place to store all those products.
That is why `Order_Items` is used.
It breaks one order into multiple product rows.

## Business metrics this design supports

With this schema, we can answer questions like:
- What is the total revenue?
- Which product sells the most?
- Which category gives the highest revenue?
- Which city places the most orders?
- Who are the top customers?
- What is the monthly sales trend?

## Beginner interview explanation

You can explain the design like this:

"I created a normalized retail sales database with five tables.
`Customers` stores customer details, `Products` stores product information, and `Categories` groups products.
`Orders` stores transaction headers, while `Order_Items` stores product-level sales inside each order.
This structure avoids duplication and makes SQL analysis like sales by product, category, customer, and month much easier."
