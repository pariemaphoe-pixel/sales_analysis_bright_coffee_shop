# Bright Coffee Shop — Sales Analysis

A structured, end-to-end analysis of a multi-location coffee shop chain using SQL and Python.
The project reveals the top-performing stores, product categories, hourly demand, weekday vs weekend behavior, and revenue correlations.

## Table of Contents

- [Executive Summary](#executive-summary)
- [Business Objectives](#business-objectives)
- [Dataset Overview](#dataset-overview)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Key Findings](#key-findings)
- [SQL Analysis Walkthrough](#sql-analysis-walkthrough)
- [Python Visualization Pipeline](#python-visualization-pipeline)
- [Business Recommendations](#business-recommendations)
- [How to Reproduce](#how-to-reproduce)
- [Dependencies](#dependencies)
- [Project Files](#project-files)
- [Next Steps](#next-steps)

---

## Executive Summary

This case study analyzes **149,117 sales transactions** from Bright Coffee Shop across three New York City locations: **Hell's Kitchen, Astoria, and Lower Manhattan**.

The analysis uses:

- **SQL on Databricks** for exploration and aggregation
- **Python** for data processing and visualization

The key business questions are:

- Which store generates the most revenue?
- Which product categories and items are most profitable?
- When are the busiest and most profitable hours?
- How do weekday and weekend sales compare?
- Does transaction volume reliably predict revenue?

**Total revenue analyzed:** $698,812.33

---

## Business Objectives

| Objective | Question Answered |
|---|---|
| **Store benchmarking** | Which location performs best, and by how much? |
| **Category focus** | Where should inventory and promotions be concentrated? |
| **Product prioritization** | Which SKUs drive the most revenue? |
| **Staffing optimization** | When are peak demand windows and how should shifts be staffed? |
| **Weekday vs weekend strategy** | Are weekend promotions or staffing adjustments needed? |
| **Pricing strategy** | Does transaction volume reliably predict revenue? |

---

## Dataset Overview

| Item | Detail |
|---|---|
| **Source file** | `Bright_Coffee_Shop_Analysis_-_Case_Study_1.csv` |
| **Records** | 149,117 transactions |
| **Period** | January 2023 - June 2023 |
| **Stores** | 3 NYC locations |

### Column Reference

| Column | Type | Description |
|---|---|---|
| `transaction_id` | Integer | Unique transaction identifier |
| `transaction_date` | Date | Date of transaction |
| `transaction_time` | Time | Time of transaction |
| `transaction_qty` | Integer | Units sold |
| `store_id` | Integer | Numeric store identifier |
| `store_location` | String | Store name / location |
| `product_id` | Integer | Unique product identifier |
| `unit_price` | Decimal | Price per unit |
| `product_category` | String | High-level category (Coffee, Tea, Bakery, etc.) |
| `product_type` | String | Category-specific product type |
| `product_detail` | String | Full item name including size |

---

## Tech Stack

| Tool | Purpose |
|---|---|
| **Databricks SQL** | Data exploration, cleaning, aggregation, correlation analysis |
| **Python 3.10+** | Processing summary data and generating visual outputs |
| **pandas** | Data manipulation and CSV summarization |
| **matplotlib** | Chart creation |
| **seaborn** | Statistical visualization and styled plots |

---

## Project Structure

| Path | Description |
|---|---|
| `README.md` | Project documentation |
| `requirements.txt` | Python dependencies |
| `sales_analysis.sql` | SQL queries for the case study |
| `scripts/process_and_visualize.py` | Full pipeline: raw CSV → summaries → charts |
| `scripts/visualize.py` | Chart generation from existing summary CSVs |
| `data/` | Summary CSV outputs and aggregated tables |
| `images/` | Generated chart images |
| `Bright_Coffee_Shop_Analysis_-_Case_Study_1.csv` | Raw transaction dataset |

---

## Key Findings

### 1. Store Performance

| Store | Revenue | Share |
|---|---|---|
| **Hell's Kitchen** | $236,511.17 | 33.8% |
| **Astoria** | $232,243.91 | 33.2% |
| **Lower Manhattan** | $230,057.25 | 32.9% |

> All three stores are closely balanced, with Hell's Kitchen leading by a narrow margin.

### 2. Revenue by Category

| Rank | Category | Revenue | Share |
|---|---|---|---|
| 1 | **Coffee** | $269,952.45 | 38.6% |
| 2 | **Tea** | $196,405.95 | 28.1% |
| 3 | **Bakery** | $82,315.64 | 11.8% |
| 4 | **Drinking Chocolate** | $72,416.00 | 10.4% |
| 5 | **Coffee Beans** | $40,085.25 | 5.7% |

> Coffee is the dominant revenue driver, contributing more than all other categories combined.

### 3. Top Products by Revenue

| Rank | Product | Revenue |
|---|---|---|
| 1 | **Barista Espresso** | $91,406.20 |
| 2 | **Brewed Chai Tea** | $77,081.95 |
| 3 | **Hot Chocolate** | $72,416.00 |
| 4 | **Gourmet Brewed Coffee** | $70,034.60 |
| 5 | **Brewed Black Tea** | $47,932.00 |

> `Barista Espresso` alone makes up 13.1% of total revenue.

### 4. Peak Hours

| Time Window | Demand Level |
|---|---|
| **8:00 AM - 10:00 AM** | Highest |
| **7:00 AM - 8:00 AM** | Strong |
| **10:00 AM - 12:00 PM** | Moderate |
| **Afternoon / Evening** | Lower |

Top hourly revenue examples:

| Date / Hour | Revenue |
|---|---|
| 2023-06-17 10:00 | $1,211.25 |
| 2023-06-14 09:00 | $1,187.25 |
| 2023-05-14 09:00 | $1,185.50 |
| 2023-06-14 08:00 | $1,180.70 |

> The 8–10 AM window is the most critical period for operations.

### 5. Weekday vs Weekend Sales

| Day Type | Revenue | Share |
|---|---|---|
| **Weekdays** | $503,587.54 | ~72% |
| **Weekends** | $195,224.79 | ~28% |

> Weekdays drive nearly three-quarters of revenue; weekend performance is important but lower.

### 6. Correlation Analysis

| Level | Correlation | Interpretation |
|---|---|---|
| Transaction level | **0.356** | Moderate correlation; revenue depends on product mix and price |
| Store × category | **0.984** | Very strong correlation; higher volume within a segment reliably means higher revenue |

> Operationally, segment-level volume is a stronger revenue predictor than individual transaction quantity.

---

## SQL Analysis Walkthrough

The SQL logic is contained in `sales_analysis.sql`. Key sections include:

### Data Exploration

```sql
SELECT *
FROM workspace.default.bright_coffee_shop_case_study_1
LIMIT 100;

SELECT DISTINCT product_category
FROM workspace.default.bright_coffee_shop_case_study_1;
```

### Revenue by Store

```sql
SELECT store_location,
       SUM(transaction_qty * unit_price) AS revenue
FROM workspace.default.bright_coffee_shop_case_study_1
GROUP BY store_location;
```

### Time Engineering

```sql
ALTER TABLE workspace.default.bright_coffee_shop_case_study_1
ADD COLUMN clean_transaction_time STRING;

UPDATE workspace.default.bright_coffee_shop_case_study_1
SET clean_transaction_time = date_format(transaction_time, 'HH:mm:ss');
```

### Hourly Revenue Bucketing

```sql
SELECT date_trunc('hour', clean_transaction_time) AS sales_per_hour,
       SUM(CAST(transaction_qty * unit_price AS DECIMAL(10,2))) AS total_sales,
       COUNT(*) AS total_transactions
FROM workspace.default.bright_coffee_shop_case_study_1
GROUP BY 1
ORDER BY sales_per_hour ASC;
```

### Time-of-Day Segmentation by Store

```sql
SELECT store_location,
       CASE
         WHEN HOUR(clean_transaction_time) BETWEEN 5 AND 11 THEN 'Morning'
         WHEN HOUR(clean_transaction_time) BETWEEN 12 AND 16 THEN 'Afternoon'
         WHEN HOUR(clean_transaction_time) BETWEEN 17 AND 20 THEN 'Evening'
         ELSE 'Night'
       END AS time_period,
       SUM(CAST(transaction_qty * unit_price AS DECIMAL(10,2))) AS total_sales
FROM workspace.default.bright_coffee_shop_case_study_1
GROUP BY store_location, time_period
ORDER BY store_location, total_sales DESC;
```

### Weekday vs Weekend

```sql
SELECT CASE
         WHEN dayofweek(transaction_date) IN (1, 7) THEN 'Weekend'
         ELSE 'Weekday'
       END AS day_type,
       SUM(unit_price * transaction_qty) AS total_sales
FROM workspace.default.bright_coffee_shop_case_study_1
GROUP BY day_type;
```

### Segment-Level Correlation

```sql
SELECT store_id,
       product_category,
       month(transaction_date),
       SUM(transaction_qty) AS total_qty,
       SUM(transaction_qty * unit_price) AS revenue,
       CORR(SUM(transaction_qty), SUM(transaction_qty * unit_price))
         OVER (PARTITION BY store_id, product_category) AS segment_correlation
FROM workspace.default.bright_coffee_shop_case_study_1
GROUP BY store_id, product_category, month(transaction_date)
ORDER BY store_id, segment_correlation DESC;
```

---

## Python Visualization Pipeline

| Script | Purpose |
|---|---|
| `scripts/process_and_visualize.py` | Full pipeline: raw CSV → summaries → charts |
| `scripts/visualize.py` | Regenerate charts from existing summary CSVs only |

Use `process_and_visualize.py` when the raw dataset changes or when starting from scratch.
Use `visualize.py` when summary files are already present and only the images need refreshing.

---

## Business Recommendations

### Store Operations

- Keep all three stores balanced; the network is healthy.
- Use **Hell's Kitchen** as a performance benchmark.
- Investigate **Lower Manhattan** for possible traffic, marketing, or menu issues.

### Product & Inventory Strategy

- Promote **Barista Espresso** heavily; it is the top revenue driver.
- Maintain strong support for **Tea**, the second-largest category.
- Create **coffee + bakery bundles** to increase basket value.

### Staffing & Scheduling

- Schedule peak staffing from **8:00 AM to 10:00 AM**.
- Use slower afternoon and evening hours for training and restocking.

### Weekday vs Weekend

- Align staffing to the 72% weekday revenue share.
- Add **weekend promotions** to improve lower traffic days.

### Pricing Strategy

- Focus on **product mix** rather than transaction volume.
- Encourage upsells to higher-margin items and larger sizes.

---

## How to Reproduce

### Prerequisites

- Python 3.10 or higher
- `pip`

### Clone repository

```bash
git clone https://github.com/your-username/bright-coffee-shop-analysis.git
cd bright-coffee-shop-analysis
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run full pipeline

```bash
python scripts/process_and_visualize.py
```

### Regenerate charts only

```bash
python scripts/visualize.py
```

> For SQL execution, import `sales_analysis.sql` into Databricks and map the table references to the uploaded dataset.

---

## Dependencies

| Tool | Version |
|---|---|
| `pandas` | `>=1.4` |
| `matplotlib` | `>=3.5` |
| `seaborn` | `>=0.12` |

Install with:

```bash
pip install -r requirements.txt
```

> SQL queries are written for **Databricks / Spark SQL**.

---

## Project Files

| File | Description |
|---|---|
| `README.md` | Project documentation |
| `sales_analysis.sql` | All SQL queries for the case study |
| `Bright_Coffee_Shop_Analysis_-_Case_Study_1.csv` | Raw transaction dataset |
| `requirements.txt` | Python package requirements |
| `scripts/process_and_visualize.py` | Full data pipeline + chart generation |
| `scripts/visualize.py` | Chart generation from precomputed summaries |
| `data/qty_revenue_by_segment.csv` | Segment-level aggregation for correlation analysis |
| `data/` | Summary CSV outputs |
| `images/revenue_by_store.png` | Revenue by store chart |
| `images/revenue_by_category.png` | Revenue by category chart |
| `images/top_products.png` | Top products by revenue chart |
| `images/sales_by_hour.png` | Hourly sales distribution chart |
| `images/weekday_vs_weekend.png` | Weekday vs weekend comparison chart |
| `images/quantity_vs_revenue.png` | Quantity vs revenue scatter plot |

---

## Next Steps

- Add **cost data** to compute net margin per store.
- Perform **basket analysis** to identify common product combinations.
- Build an **interactive dashboard** with Streamlit or Power BI.
- Add **monthly trend analysis** for seasonality and inventory planning.
- Run a **weekend promotion A/B test** to close the weekday/weekend gap.

---

Built with SQL on Databricks and Python to support smarter coffee shop decisions.
