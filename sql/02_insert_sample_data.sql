-- Step 1: Sample data for learning and testing the database design.
-- This file inserts a small number of rows so you can verify joins and analysis.
-- Later, we can generate the full 8,000 to 15,000 record dataset for the project.

USE company_product_analysis;

-- Insert product categories first because Products depends on Categories.
INSERT INTO Categories (category_name, department_name)
VALUES
    ('Electronics', 'Technology'),
    ('Home Appliances', 'Home'),
    ('Fashion', 'Apparel'),
    ('Beauty', 'Personal Care'),
    ('Sports', 'Lifestyle');

-- Insert products next.
INSERT INTO Products (product_name, category_id, brand_name, price, cost_price, stock_quantity, launch_date)
VALUES
    ('Wireless Mouse', 1, 'LogiTech', 799.00, 450.00, 120, '2024-01-10'),
    ('Bluetooth Headphones', 1, 'SoundMax', 2499.00, 1500.00, 80, '2024-02-15'),
    ('Air Fryer 4L', 2, 'KitchenPro', 5499.00, 3600.00, 40, '2024-03-01'),
    ('Cotton T-Shirt', 3, 'UrbanWear', 699.00, 300.00, 200, '2024-01-20'),
    ('Running Shoes', 5, 'FitStep', 3199.00, 2100.00, 75, '2024-04-05'),
    ('Face Wash', 4, 'GlowCare', 299.00, 120.00, 150, '2024-02-01'),
    ('Laptop Backpack', 3, 'CarryOn', 1599.00, 900.00, 60, '2024-03-12'),
    ('Mixer Grinder', 2, 'HomeBlend', 3899.00, 2500.00, 35, '2024-05-01');

-- Insert customers before orders because Orders depends on Customers.
INSERT INTO Customers (first_name, last_name, gender, email, city, state, region, signup_date)
VALUES
    ('Aarav', 'Sharma', 'Male', 'aarav.sharma@email.com', 'Delhi', 'Delhi', 'North', '2024-01-05'),
    ('Priya', 'Verma', 'Female', 'priya.verma@email.com', 'Mumbai', 'Maharashtra', 'West', '2024-01-12'),
    ('Rohan', 'Mehta', 'Male', 'rohan.mehta@email.com', 'Ahmedabad', 'Gujarat', 'West', '2024-02-08'),
    ('Sneha', 'Iyer', 'Female', 'sneha.iyer@email.com', 'Chennai', 'Tamil Nadu', 'South', '2024-02-15'),
    ('Vikram', 'Singh', 'Male', 'vikram.singh@email.com', 'Jaipur', 'Rajasthan', 'North', '2024-03-10'),
    ('Neha', 'Patel', 'Female', 'neha.patel@email.com', 'Pune', 'Maharashtra', 'West', '2024-03-18');

-- Insert order headers.
INSERT INTO Orders (customer_id, order_date, order_status, payment_method, shipping_city, shipping_state, shipping_region)
VALUES
    (1, '2024-04-02 10:15:00', 'Delivered', 'UPI', 'Delhi', 'Delhi', 'North'),
    (2, '2024-04-03 18:20:00', 'Delivered', 'Credit Card', 'Mumbai', 'Maharashtra', 'West'),
    (3, '2024-04-05 12:05:00', 'Delivered', 'Cash on Delivery', 'Ahmedabad', 'Gujarat', 'West'),
    (2, '2024-05-01 14:40:00', 'Delivered', 'UPI', 'Mumbai', 'Maharashtra', 'West'),
    (4, '2024-05-06 09:10:00', 'Shipped', 'Debit Card', 'Chennai', 'Tamil Nadu', 'South'),
    (5, '2024-05-08 20:25:00', 'Delivered', 'UPI', 'Jaipur', 'Rajasthan', 'North'),
    (6, '2024-05-09 11:55:00', 'Cancelled', 'UPI', 'Pune', 'Maharashtra', 'West');

-- Insert order line items.
-- line_total = quantity * unit_price * (1 - discount_pct / 100)
INSERT INTO Order_Items (order_id, product_id, quantity, unit_price, discount_pct, line_total)
VALUES
    (1, 1, 2, 799.00, 0.00, 1598.00),
    (1, 6, 1, 299.00, 0.00, 299.00),
    (2, 2, 1, 2499.00, 10.00, 2249.10),
    (2, 7, 1, 1599.00, 0.00, 1599.00),
    (3, 4, 3, 699.00, 5.00, 1992.15),
    (4, 3, 1, 5499.00, 8.00, 5059.08),
    (4, 6, 2, 299.00, 0.00, 598.00),
    (5, 8, 1, 3899.00, 0.00, 3899.00),
    (5, 4, 2, 699.00, 0.00, 1398.00),
    (6, 5, 1, 3199.00, 15.00, 2719.15),
    (7, 1, 1, 799.00, 0.00, 799.00);
