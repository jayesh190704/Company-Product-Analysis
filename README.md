# Company Product Analysis

An end-to-end retail sales analysis project using Python and an optional MySQL workflow. It explores product and category performance, customer purchasing behavior, monthly revenue, and regional sales using a generated e-commerce dataset.

## Project Overview

This project demonstrates a practical data analytics workflow:

1. Generate category, product, customer, order, and order-item datasets.
2. Perform data cleaning and data quality checks.
3. Join related tables into an analysis-ready dataset.
4. Calculate business KPIs and summary tables.
5. Perform Exploratory Data Analysis (EDA).
6. Create visualizations and generate business insights.

Python analysis uses CSV files directly. MySQL is optional.

## Business Questions

- Which products generate the highest revenue?
- Which categories perform best?
- Who are the top customers?
- What are the monthly sales trends?
- Which regions generate the most revenue?
- How does order value vary?

Cancelled and returned orders are excluded from revenue analysis.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- MySQL
- SQL
- CSV

## Project Structure

```text
Company_Product_analysis/
├── data/
│   ├── categories.csv
│   ├── customers.csv
│   ├── order_items.csv
│   ├── orders.csv
│   ├── products.csv
│   ├── dataset_notes.md
│   └── eda_outputs/
├── images/
├── notebooks/
│   ├── 01_eda_client_ready.py
│   └── eda_client_presentation_guide.md
├── scripts/
│   └── generate_dataset.py
├── sql/
│   ├── 00_database_design_notes.md
│   ├── 01_create_tables.sql
│   ├── 02_insert_sample_data.sql
│   └── 03_load_generated_csv.sql
└── README.md
```

## Requirements

- Python 3.10 or newer
- VS Code
- MySQL (optional)

## Setup

Clone the repository:

```bash
git clone https://github.com/jayesh190704/Company-Product-Analysis.git
```

Navigate to the project:

```bash
cd Company-Product-Analysis
```

Create virtual environment:

```bash
py -m venv .venv
```

Activate virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install numpy pandas matplotlib seaborn
```

## Generate Dataset

```bash
python scripts/generate_dataset.py
```

The dataset generator creates five CSV files:

- Categories
- Products
- Customers
- Orders
- Order Items

The generated dataset contains 8 categories, 144 products, 1,400 customers, 3,800 orders, and 7,776 order items.

## Run Data Analysis

```bash
python notebooks/01_eda_client_ready.py
```

The analysis performs:

- Data cleaning and validation
- Missing value analysis
- Duplicate checking
- Data merging
- Business KPI calculations
- Exploratory Data Analysis
- Business insights generation

## Analysis and Visualizations

The project generates the following visualizations:

- Monthly Revenue Trend
- Revenue by Category
- Top 10 Products by Revenue
- Revenue Share by Region
- Order Value Distribution
- Product Price Distribution by Category
- Monthly Revenue by Region Heatmap

## Output Files

Analysis results are exported into `data/eda_outputs/`.

- kpi_summary.csv
- monthly_revenue.csv
- category_revenue.csv
- top_10_products.csv
- top_10_customers.csv
- region_revenue.csv
- city_revenue.csv
- order_value_table.csv
- customer_order_summary.csv
- monthly_region_heatmap.csv

Charts are saved in the `images/` directory.

## MySQL Database Workflow

MySQL is optional for this project.

SQL scripts are available in the `sql/` directory:

1. Database and table creation
2. Sample data insertion
3. Generated CSV data loading
4. Database design documentation

**Note:** Some SQL scripts drop or truncate existing tables. Back up important data before executing them.

## Skills Demonstrated

- Python Programming
- SQL and Database Design
- Data Cleaning
- Data Analysis
- Exploratory Data Analysis
- Data Visualization
- Business Analytics
- Data Interpretation

## Future Improvements

- Interactive Power BI Dashboard
- Advanced SQL Analytics
- Automated Report Generation
- Interactive Business Intelligence Dashboard

## Author

**Jayesh Marathe**

- GitHub: https://github.com/jayesh190704
- LinkedIn: https://www.linkedin.com/in/jayeshmarathe9723
