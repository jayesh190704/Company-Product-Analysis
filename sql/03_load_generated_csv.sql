-- Step 2: Load the generated CSV dataset into MySQL.
-- Before running this file:
-- 1. Run 01_create_tables.sql
-- 2. Run the Python generator script to create CSV files inside the data folder
-- 3. Make sure MySQL LOCAL INFILE is enabled

USE company_product_analysis;

-- Disable foreign key checks for safe truncation and loading order.
SET FOREIGN_KEY_CHECKS = 0;

TRUNCATE TABLE Order_Items;
TRUNCATE TABLE Orders;
TRUNCATE TABLE Products;
TRUNCATE TABLE Customers;
TRUNCATE TABLE Categories;

SET FOREIGN_KEY_CHECKS = 1;

-- Load parent tables first.
LOAD DATA LOCAL INFILE 'D:/DATA SCIENCE/project/python/Company_Product_analysis/data/categories.csv'
INTO TABLE Categories
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(category_id, category_name, department_name);

LOAD DATA LOCAL INFILE 'D:/DATA SCIENCE/project/python/Company_Product_analysis/data/products.csv'
INTO TABLE Products
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(product_id, product_name, category_id, brand_name, price, cost_price, stock_quantity, launch_date);

LOAD DATA LOCAL INFILE 'D:/DATA SCIENCE/project/python/Company_Product_analysis/data/customers.csv'
INTO TABLE Customers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(customer_id, first_name, last_name, gender, email, city, state, region, signup_date);

LOAD DATA LOCAL INFILE 'D:/DATA SCIENCE/project/python/Company_Product_analysis/data/orders.csv'
INTO TABLE Orders
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(order_id, customer_id, order_date, order_status, payment_method, shipping_city, shipping_state, shipping_region);

LOAD DATA LOCAL INFILE 'D:/DATA SCIENCE/project/python/Company_Product_analysis/data/order_items.csv'
INTO TABLE Order_Items
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(order_item_id, order_id, product_id, quantity, unit_price, discount_pct, line_total);

-- Reset the next auto increment value based on the imported data.
ALTER TABLE Categories AUTO_INCREMENT = 1000;
ALTER TABLE Products AUTO_INCREMENT = 1000;
ALTER TABLE Customers AUTO_INCREMENT = 10000;
ALTER TABLE Orders AUTO_INCREMENT = 100000;
ALTER TABLE Order_Items AUTO_INCREMENT = 100000;
