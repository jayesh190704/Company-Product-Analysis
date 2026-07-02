from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
import random

import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
SEED = 42


@dataclass(frozen=True)
class CategoryTemplate:
    category_name: str
    department_name: str
    product_prefixes: list[str]
    product_nouns: list[str]
    brands: list[str]
    price_range: tuple[int, int]


def build_categories() -> list[CategoryTemplate]:
    return [
        CategoryTemplate(
            "Electronics",
            "Technology",
            ["Smart", "Wireless", "Portable", "Digital", "Ultra"],
            ["Mouse", "Keyboard", "Speaker", "Headphones", "Webcam", "Power Bank"],
            ["Voltify", "TechNova", "SoundMax", "ByteWave"],
            (499, 4999),
        ),
        CategoryTemplate(
            "Home Appliances",
            "Home",
            ["Compact", "Premium", "Eco", "Daily", "Turbo"],
            ["Mixer", "Air Fryer", "Kettle", "Blender", "Toaster", "Juicer"],
            ["HomeEase", "KitchenPro", "BrightLiving", "CookMate"],
            (899, 6999),
        ),
        CategoryTemplate(
            "Fashion",
            "Apparel",
            ["Classic", "Casual", "Urban", "Comfort", "Slim"],
            ["T-Shirt", "Jeans", "Shirt", "Hoodie", "Jacket", "Backpack"],
            ["UrbanWear", "StyleNest", "ModaOne", "CarryOn"],
            (399, 3499),
        ),
        CategoryTemplate(
            "Beauty",
            "Personal Care",
            ["Fresh", "Daily", "Pure", "Glow", "Soft"],
            ["Face Wash", "Shampoo", "Moisturizer", "Body Lotion", "Serum", "Sunscreen"],
            ["GlowCare", "PureSkin", "AuraLife", "DermaGlow"],
            (199, 1499),
        ),
        CategoryTemplate(
            "Sports",
            "Lifestyle",
            ["Active", "Fit", "Pro", "Power", "Flex"],
            ["Shoes", "Yoga Mat", "Dumbbell Set", "Water Bottle", "Track Pants", "Gym Bag"],
            ["FitStep", "MoveOn", "PeakPlay", "FlexCore"],
            (299, 4999),
        ),
        CategoryTemplate(
            "Groceries",
            "Daily Essentials",
            ["Natural", "Fresh", "Organic", "Family", "Healthy"],
            ["Rice Pack", "Cooking Oil", "Tea Box", "Snack Combo", "Dry Fruits", "Cereal Pack"],
            ["DailyKart", "NutriLife", "FarmDrop", "FreshLeaf"],
            (149, 1999),
        ),
        CategoryTemplate(
            "Books",
            "Media",
            ["Beginner", "Practical", "Modern", "Complete", "Essential"],
            ["Python Guide", "SQL Handbook", "Data Workbook", "Business Book", "Analytics Notes", "Career Guide"],
            ["ReadSphere", "SkillPress", "InsightHub", "LearnLeaf"],
            (249, 1199),
        ),
        CategoryTemplate(
            "Office Supplies",
            "Business",
            ["Professional", "Executive", "Daily", "Smart", "Premium"],
            ["Notebook", "Desk Organizer", "Planner", "Pen Set", "Office Chair Cushion", "Laptop Stand"],
            ["WorkMate", "OfficePro", "DeskCraft", "PlanWise"],
            (149, 2599),
        ),
    ]


def generate_categories(templates: list[CategoryTemplate]) -> pd.DataFrame:
    records = []
    for index, template in enumerate(templates, start=1):
        records.append(
            {
                "category_id": index,
                "category_name": template.category_name,
                "department_name": template.department_name,
            }
        )
    return pd.DataFrame(records)


def generate_products(templates: list[CategoryTemplate], products_per_category: int = 18) -> pd.DataFrame:
    rows = []
    product_id = 1

    for category_id, template in enumerate(templates, start=1):
        launch_start = datetime(2023, 1, 1)
        for _ in range(products_per_category):
            prefix = random.choice(template.product_prefixes)
            noun = random.choice(template.product_nouns)
            brand = random.choice(template.brands)
            name = f"{prefix} {noun}"
            price = random.randint(*template.price_range)
            cost_price = round(price * random.uniform(0.55, 0.75), 2)
            stock_quantity = random.randint(25, 300)
            launch_date = launch_start + timedelta(days=random.randint(0, 700))

            rows.append(
                {
                    "product_id": product_id,
                    "product_name": name,
                    "category_id": category_id,
                    "brand_name": brand,
                    "price": round(price, 2),
                    "cost_price": cost_price,
                    "stock_quantity": stock_quantity,
                    "launch_date": launch_date.date().isoformat(),
                }
            )
            product_id += 1

    products = pd.DataFrame(rows)

    # Add a short suffix to duplicate names so every product stays easy to identify.
    products["duplicate_rank"] = products.groupby("product_name").cumcount() + 1
    products["product_name"] = np.where(
        products["duplicate_rank"] > 1,
        products["product_name"] + " " + products["duplicate_rank"].astype(str),
        products["product_name"],
    )
    return products.drop(columns=["duplicate_rank"])


def generate_customers(customer_count: int = 1400) -> pd.DataFrame:
    first_names = [
        "Aarav", "Vivaan", "Aditya", "Arjun", "Rohan", "Karan", "Vikram", "Rahul",
        "Priya", "Ananya", "Sneha", "Neha", "Aisha", "Pooja", "Ishita", "Kavya",
        "Meera", "Sanjay", "Nikhil", "Tanya", "Simran", "Divya", "Ritika", "Manish",
    ]
    last_names = [
        "Sharma", "Verma", "Patel", "Singh", "Iyer", "Mehta", "Nair", "Gupta",
        "Jain", "Kapoor", "Reddy", "Bose", "Joshi", "Malhotra", "Mishra", "Khanna",
    ]
    cities = [
        ("Delhi", "Delhi", "North"),
        ("Mumbai", "Maharashtra", "West"),
        ("Pune", "Maharashtra", "West"),
        ("Ahmedabad", "Gujarat", "West"),
        ("Jaipur", "Rajasthan", "North"),
        ("Chandigarh", "Chandigarh", "North"),
        ("Lucknow", "Uttar Pradesh", "North"),
        ("Bengaluru", "Karnataka", "South"),
        ("Chennai", "Tamil Nadu", "South"),
        ("Hyderabad", "Telangana", "South"),
        ("Kochi", "Kerala", "South"),
        ("Kolkata", "West Bengal", "East"),
        ("Bhubaneswar", "Odisha", "East"),
        ("Patna", "Bihar", "East"),
        ("Guwahati", "Assam", "East"),
        ("Indore", "Madhya Pradesh", "Central"),
        ("Bhopal", "Madhya Pradesh", "Central"),
        ("Nagpur", "Maharashtra", "Central"),
    ]

    rows = []
    signup_start = datetime(2023, 1, 1)

    for customer_id in range(1, customer_count + 1):
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        city, state, region = random.choice(cities)
        signup_date = signup_start + timedelta(days=random.randint(0, 850))
        gender = random.choice(["Male", "Female"])
        email = f"{first_name.lower()}.{last_name.lower()}{customer_id}@email.com"

        rows.append(
            {
                "customer_id": customer_id,
                "first_name": first_name,
                "last_name": last_name,
                "gender": gender,
                "email": email,
                "city": city,
                "state": state,
                "region": region,
                "signup_date": signup_date.date().isoformat(),
            }
        )

    return pd.DataFrame(rows)


def random_datetime(start: datetime, end: datetime) -> datetime:
    total_seconds = int((end - start).total_seconds())
    return start + timedelta(seconds=random.randint(0, total_seconds))


def generate_orders(customers: pd.DataFrame, order_count: int = 3800) -> pd.DataFrame:
    order_start = datetime(2024, 1, 1, 8, 0, 0)
    order_end = datetime(2025, 6, 30, 22, 0, 0)
    statuses = ["Delivered", "Delivered", "Delivered", "Delivered", "Shipped", "Cancelled", "Returned"]
    payment_methods = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Cash on Delivery"]

    rows = []
    customer_ids = customers["customer_id"].tolist()
    customer_lookup = customers.set_index("customer_id")

    for order_id in range(1, order_count + 1):
        customer_id = random.choice(customer_ids)
        customer = customer_lookup.loc[customer_id]
        order_date = random_datetime(order_start, order_end)

        rows.append(
            {
                "order_id": order_id,
                "customer_id": customer_id,
                "order_date": order_date.strftime("%Y-%m-%d %H:%M:%S"),
                "order_status": random.choice(statuses),
                "payment_method": random.choice(payment_methods),
                "shipping_city": customer["city"],
                "shipping_state": customer["state"],
                "shipping_region": customer["region"],
            }
        )

    return pd.DataFrame(rows)


def generate_order_items(orders: pd.DataFrame, products: pd.DataFrame) -> pd.DataFrame:
    products_lookup = products.set_index("product_id")
    product_ids = products["product_id"].tolist()
    rows = []
    order_item_id = 1

    for order_id in orders["order_id"]:
        item_count = random.choices([1, 2, 3, 4], weights=[0.35, 0.35, 0.2, 0.1], k=1)[0]
        selected_products = random.sample(product_ids, item_count)

        for product_id in selected_products:
            product = products_lookup.loc[product_id]
            quantity = random.choices([1, 2, 3, 4, 5], weights=[0.45, 0.25, 0.15, 0.1, 0.05], k=1)[0]
            discount_pct = random.choices([0, 5, 10, 15, 20], weights=[0.45, 0.2, 0.2, 0.1, 0.05], k=1)[0]
            unit_price = float(product["price"])
            line_total = round(quantity * unit_price * (1 - discount_pct / 100), 2)

            rows.append(
                {
                    "order_item_id": order_item_id,
                    "order_id": int(order_id),
                    "product_id": int(product_id),
                    "quantity": quantity,
                    "unit_price": unit_price,
                    "discount_pct": float(discount_pct),
                    "line_total": line_total,
                }
            )
            order_item_id += 1

    return pd.DataFrame(rows)


def save_csv(dataframe: pd.DataFrame, filename: str) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    dataframe.to_csv(DATA_DIR / filename, index=False)


def main() -> None:
    random.seed(SEED)
    np.random.seed(SEED)

    templates = build_categories()
    categories = generate_categories(templates)
    products = generate_products(templates, products_per_category=18)
    customers = generate_customers(customer_count=1400)
    orders = generate_orders(customers, order_count=3800)
    order_items = generate_order_items(orders, products)

    save_csv(categories, "categories.csv")
    save_csv(products, "products.csv")
    save_csv(customers, "customers.csv")
    save_csv(orders, "orders.csv")
    save_csv(order_items, "order_items.csv")

    total_records = sum(len(df) for df in [categories, products, customers, orders, order_items])
    print("Dataset generated successfully.")
    print(f"Categories: {len(categories)}")
    print(f"Products: {len(products)}")
    print(f"Customers: {len(customers)}")
    print(f"Orders: {len(orders)}")
    print(f"Order Items: {len(order_items)}")
    print(f"Total rows across all tables: {total_records}")


if __name__ == "__main__":
    main()
