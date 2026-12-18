# Company Product Analysis

An end-to-end retail sales analysis project using Python and an optional MySQL workflow. It explores product and category performance, customer purchasing behavior, monthly revenue, and regional sales using a generated e-commerce dataset.

## Project overview

The project demonstrates a practical data-analysis workflow:

1. Generate related category, product, customer, order, and order-item data.
2. Inspect data types, missing values, and duplicate rows.
3. Join the tables into an analysis-ready sales dataset.
4. Calculate business KPIs and summary tables.
5. Create charts and export results for reporting.

The Python analysis reads CSV files directly; MySQL is optional and is not required to run the EDA.

## Business questions

- How much revenue was generated, and how does it change over time?
- Which products and categories contribute the most revenue?
- Which customers and regions generate the most revenue?
- What does the order value distribution look like?
- How do product prices vary between categories?

Cancelled and returned orders are excluded from revenue analysis.

## Technologies

- Python
- pandas and NumPy
- Matplotlib and Seaborn
- MySQL (optional)
- CSV

## Project structure

```text
Company_Product_analysis/
├── data/
│   ├── categories.csv
│   ├── customers.csv
│   ├── order_items.csv
│   ├── orders.csv
│   ├── products.csv
│   ├── dataset_notes.md
│   └── eda_outputs/                 # Generated summary CSVs
├── images/                          # Generated chart PNGs
├── notebooks/
│   ├── 01_eda_client_ready.py       # Main EDA script; supports # %% cells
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

- Python 3.10 or newer is recommended.
- PowerShell commands below are written for Windows.
- MySQL is only needed for the optional database workflow.

This repository does not currently include a `requirements.txt`; the dependencies are installed directly below.

## Setup

Open PowerShell in the project root:

```powershell
cd "D:\DATA SCIENCE\project\python\Company_Product_analysis"
```

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the Python dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install numpy pandas matplotlib seaborn
```

If PowerShell blocks activation, use the virtual environment's interpreter directly, for example:

```powershell
.\.venv\Scripts\python.exe -m pip install numpy pandas matplotlib seaborn
```

## Generate the dataset

From the project root:

```powershell
python .\scripts\generate_dataset.py
```

This writes five CSV files to `data\`. Running the generator again replaces those generated files. The generator uses a fixed random seed.

The current dataset contains 8 categories, 144 products, 1,400 customers, 3,800 orders, and 7,776 order items. The order-item count depends on the generated order contents.

## Run the analysis

Run the full EDA from the project root:

```powershell
python .\notebooks\01_eda_client_ready.py
```

The script prints data previews, shapes, missing-value and duplicate checks, KPI results, summary tables, and a short business insight summary. It saves the generated summary tables in `data\eda_outputs\` and chart images in `images\`.

With an interactive Matplotlib backend, chart windows open one at a time. Close each window to continue to the next chart. If charts do not open, clear a previously set headless backend:

```powershell
Remove-Item Env:MPLBACKEND -ErrorAction SilentlyContinue
python .\notebooks\01_eda_client_ready.py
```

To run without opening chart windows (the chart images are still saved):

```powershell
$env:MPLBACKEND = "Agg"
python .\notebooks\01_eda_client_ready.py
Remove-Item Env:MPLBACKEND
```

The analysis file uses `# %%` cell markers and can also be run cell-by-cell in VS Code with the Python and Jupyter extensions.

## Analysis and output files

The analysis creates these charts:

- Monthly revenue trend
- Revenue by category
- Top 10 products by revenue
- Revenue share by region
- Order value distribution
- Product price spread by category
- Monthly revenue by region heatmap

It exports the following CSV summary tables to `data\eda_outputs\`:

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

## Dataset overview

| File                | Contents                                                                 |
| ------------------- | ------------------------------------------------------------------------ |
| `categories.csv`  | Category and department names                                            |
| `products.csv`    | Product names, categories, brands, prices, cost, stock, and launch dates |
| `customers.csv`   | Customer names, email, location, and signup dates                        |
| `orders.csv`      | Order dates, statuses, payment methods, and shipping locations           |
| `order_items.csv` | Products per order, quantities, unit prices, discounts, and line totals  |

The relational model links categories to products, customers to orders, and orders/products to order items. See [sql/00_database_design_notes.md](sql/00_database_design_notes.md) for the schema details.

## Optional MySQL workflow

The SQL scripts can be used to practice loading and querying the same data in MySQL:

1. Install and start MySQL, then connect with a MySQL client.
2. Run `sql/01_create_tables.sql` to create the database and tables.
3. Optionally run `sql/02_insert_sample_data.sql` to insert a small sample dataset.
4. Generate the CSV dataset if needed, enable `LOCAL INFILE` in MySQL and in the client, then run `sql/03_load_generated_csv.sql` to import it.

**Caution:** `01_create_tables.sql` drops and recreates the project tables. `03_load_generated_csv.sql` truncates the tables before importing. Back up any data you need before running these scripts. The CSV loading script contains absolute paths from the original development machine; update each `LOAD DATA LOCAL INFILE` path to match your local checkout. Both the MySQL server and client must permit local infile loading.

## Troubleshooting

- **A CSV file is missing:** Run `python .\scripts\generate_dataset.py` from the project root.
- **A package import fails:** Activate `.venv` and install the dependencies listed in Setup.
- **Charts are saved but no windows appear:** Clear `MPLBACKEND` using the interactive command above.
- **MySQL cannot find a CSV file:** Update the absolute paths in `sql/03_load_generated_csv.sql` and check `LOCAL INFILE` settings.

## Presentation guide

See [notebooks/eda_client_presentation_guide.md](notebooks/eda_client_presentation_guide.md) for suggestions on presenting the analysis and charts to stakeholders.

## Author

**Jayesh Marathe**

- GitHub: [jayesh190704](https://github.com/jayesh190704)
- LinkedIn: [jayeshmarathe9723](https://www.linkedin.com/in/jayeshmarathe9723)
