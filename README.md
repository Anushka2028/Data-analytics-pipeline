#  Data Analytics Pipeline with Automated Dashboard

##  Overview

This project implements an **end-to-end Data Analytics Pipeline** that processes raw sales data, stores it in a database, performs business KPI analysis, and visualizes insights through an interactive dashboard.

The system simulates a **real-world analytics workflow used by companies**, including automated data ingestion, data cleaning, database storage, KPI reporting, and dashboard visualization.

---

##  System Architecture

Raw Data (CSV / Generated Data)
↓
Data Ingestion (Python)
↓
Data Cleaning & Transformation (Pandas)
↓
SQL Database Storage (SQLite)
↓
KPI Analysis
↓
Interactive Dashboard (Streamlit)

---

## Technologies Used

* Python
* Pandas
* SQLite
* Streamlit
* Matplotlib
* Requests (API ingestion)
* Logging

---

##  Features

✔ Automated Data Pipeline
✔ Data Cleaning and Transformation
✔ SQL Database Storage
✔ Business KPI Analysis
✔ Automated Pipeline Scheduler
✔ API-based Data Ingestion
✔ Large Dataset Generation (10k+ records)
✔ Interactive Analytics Dashboard

---

##  Project Structure

```
Data-analytics-pipeline
│
├── run_pipeline.py
├── scheduler.py
├── generate_dataset.py
│
├── pipeline
│   ├── api_ingestion.py
│   ├── data_ingestion.py
│   ├── data_cleaning.py
│   ├── data_storage.py
│   └── kpi_analysis.py
│
├── dashboard
│   └── dashboard.py
│
├── database
│   └── sales.db
│
├── logs
│   └── pipeline.log
│
├── data
│   └── raw_sales.csv
│
└── requirements.txt
```

---

##  KPIs Generated

The pipeline calculates key business metrics such as:

* Total Revenue
* Revenue by Product
* Sales by Region
* Sales Trend Over Time
* Top Performing Products

---

##  How to Run the Project

###  Install dependencies

```
pip install -r requirements.txt
```

---

###  Generate dataset (optional)

```
python generate_dataset.py
```

---

###  Run the analytics pipeline

```
python run_pipeline.py
```

---

###  Start the dashboard

```
streamlit run dashboard/dashboard.py
```

Then open in browser:

```
http://localhost:8501
```

---

## Dashboard Insights

The interactive dashboard provides:

* Revenue performance overview
* Product-wise sales comparison
* Region-wise revenue distribution
* Time-series sales trends

---

## Dashboard Preview

(Add screenshot here)

```
images/dashboard.png
```

---

## Example KPI Output

```
===== KPI REPORT =====

Total Revenue: ₹1,250,000

Revenue by Product:
Laptop       ₹600,000
Monitor      ₹250,000
Keyboard     ₹150,000
Mouse        ₹100,000
Headphones   ₹150,000
```

---

##  Future Improvements

* Integration with cloud data warehouses
* Real-time streaming analytics
* Advanced predictive analytics models
* Deployment using Docker

---

##  Author
Anushka Bhaleghare
