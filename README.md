# Company Product Analysis

An end-to-end retail sales analysis project using a generated e-commerce dataset. It combines Python-based exploratory data analysis (EDA), business-focused charts and summary tables, and an optional MySQL schema and CSV loading workflow.

## Project goals

- Understand product, category, customer, order, and regional sales performance.
- Validate and join related data tables into an analysis-ready dataset.
- Calculate business KPIs and export reusable summary tables.
- Visualize monthly trends, product/category performance, order values, and regional sales.
- Practice a normalized MySQL schema for retail transactions.

## Analysis highlights

The EDA calculates total revenue, orders, customers, average order value, best-performing product and category, and top customer. It also creates:

- Monthly revenue trend
- Revenue by category and top 10 products
- Revenue share by region
- Order value distribution
- Product price spread by category
- Monthly revenue by region heatmap

Cancelled and returned orders are excluded from revenue analysis.

## Project structure

```text
Company_Product_analysis/
├── data/
│   ├── categories.csv
│   ├── customers.csv
│   ├── orders.csv
│   ├── order_items.csv
│   ├── products.csv
│   ├── dataset_notes.md
│   └── eda_outputs/                 # EDA summary CSVs
├── images/                          # Saved chart PNGs
├── notebooks/
│   ├── 01_eda_client_ready.py       # Main EDA script (Jupyter-style cells)
│   └── eda_client_presentation_guide.md
├── scripts/
│   └── generate_dataset.py          # Creates the sample CSV dataset
├── sql/
│   ├── 00_database_design_notes.md
│   ├── 01_create_tables.sql
│   ├── 02_insert_sample_data.sql
│   └── 03_load_generated_csv.sql
└── README.md
```

## Requirements

- Python 3.10 or newer
- PowerShell on Windows (commands below use PowerShell syntax)
- MySQL is only needed for the optional database workflow

The project does not currently include a `requirements.txt`; install the Python packages listed below.

## Setup

Open PowerShell in the project directory:

```powershell
cd "D:\DATA SCIENCE\project\python\Company_Product_analysis"
```

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents environment activation, you can invoke the environment's Python directly in the commands below, for example `.\.venv\Scripts\python.exe`.

Install the required packages:

```powershell
python -m pip install --upgrade pip
python -m pip install numpy pandas matplotlib seaborn
```

## Generate or refresh the dataset

Run this from the project root:

```powershell
python .\scripts\generate_dataset.py
```

The generator uses a fixed random seed and writes five CSV files into `data\`: categories, products, customers, orders, and order items. Running it again replaces those generated CSVs.

The current generated dataset contains 8 categories, 144 products, 1,400 customers, 3,800 orders, and 7,776 order items. The number of order items is determined by the generated order contents.

## Run the analysis

From the project root, run:

```powershell
python .\notebooks\01_eda_client_ready.py
```

The analysis prints data-quality checks, KPI results, summary tables, and client-oriented insights. It saves summary CSVs in `data\eda_outputs\` and chart images in `images\`. With an interactive Matplotlib backend, chart windows appear one at a time; close each window to advance to the next chart.

To save the chart files without opening windows:

```powershell
$env:MPLBACKEND = "Agg"
python .\notebooks\01_eda_client_ready.py
Remove-Item Env:MPLBACKEND
```

If you previously set `MPLBACKEND` to `Agg` and want interactive chart windows again, clear it before running:

```powershell
Remove-Item Env:MPLBACKEND -ErrorAction SilentlyContinue
python .\notebooks\01_eda_client_ready.py
```

The `.py` file uses `# %%` cell markers and can also be opened and run cell-by-cell in VS Code with the Python and Jupyter extensions.

## Output files

The analysis writes these summary tables to `data\eda_outputs\`:

- `kpi_summary.csv`
- `monthly_revenue.csv`
- `category_revenue.csv`
- `top_10_products.csv`
- `top_10_customers.csv`
- `region_revenue.csv`
- `city_revenue.csv`
- `order_value_table.csv`
- `customer_order_summary.csv`
- `monthly_region_heatmap.csv`

Charts are saved as PNG files in `images\`.

## Dataset overview

| CSV file | Contents |
| --- | --- |
| `categories.csv` | Category and department names |
| `products.csv` | Product names, categories, brands, prices, cost, stock, and launch dates |
| `customers.csv` | Customer names, contact, location, and signup dates |
| `orders.csv` | Order dates, statuses, payment methods, and shipping locations |
| `order_items.csv` | Products per order, quantities, unit prices, discounts, and line totals |

The table relationships are `Categories` to `Products`, `Customers` to `Orders`, and `Orders`/`Products` to `Order_Items`. See [sql/00_database_design_notes.md](sql/00_database_design_notes.md) for the schema explanation.

## Optional MySQL workflow

The SQL files are optional; the Python EDA reads CSV files directly and does not require MySQL.

1. Install and start MySQL.
2. Connect to your MySQL server using a MySQL client.
3. Run `sql/01_create_tables.sql` to create the database and tables.
4. To try a small example first, run `sql/02_insert_sample_data.sql`.
5. To load the generated CSV data, generate the dataset if needed, enable `LOCAL INFILE` in MySQL and your client, then run `sql/03_load_generated_csv.sql`.

**Important:** `01_create_tables.sql` drops and recreates the project tables. Do not run it if you need to preserve data already in those tables. `03_load_generated_csv.sql` truncates the tables before importing and currently contains absolute file paths for this machine; update each `LOAD DATA LOCAL INFILE` path to the location of your checkout. The client and server must both permit local infile loading.

## Troubleshooting

- **A CSV file is missing:** Run `python .\scripts\generate_dataset.py` from the project root.
- **A Python package import fails:** Activate `.venv` and run `python -m pip install numpy pandas matplotlib seaborn`.
- **Charts are saved but do not open:** Clear `MPLBACKEND` as shown in the interactive run instructions.
- **MySQL cannot find a CSV file:** Update the absolute paths in `sql/03_load_generated_csv.sql` and check `LOCAL INFILE` configuration.

## Presentation guide

For suggestions on explaining the analysis and charts to stakeholders, see [notebooks/eda_client_presentation_guide.md](notebooks/eda_client_presentation_guide.md).
