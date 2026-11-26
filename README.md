<<<<<<< HEAD
# ⚡ TransitIQ — Campus Mobility Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.40%2B-FF4B4B?style=for-the-badge&logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75?style=for-the-badge&logo=plotly)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-150458?style=for-the-badge&logo=pandas)
![Platform](https://img.shields.io/badge/Platform-SaaS%20Analytics-A3E635?style=for-the-badge)

> **TransitIQ** is a modern, enterprise-grade Campus Mobility Intelligence SaaS platform engineered for **Chandigarh Group of Colleges (CGC), Jhanjeri, Mohali**. It empowers institutional transportation managers, administrators, and logistics coordinators to analyze bus fleet usage, passenger demand patterns, seat capacity utilization, and operational temporal trends to make data-driven scheduling decisions.

---

## 🏛️ Institutional Context

* **Institution:** Chandigarh Group of Colleges (CGC), Jhanjeri, Mohali, Punjab
* **Project Type:** Data Science Mini Project / Portfolio Analytics Platform
* **Service Catchment Areas Covered:** Chandigarh, Mohali, Kharar, Landran, Panchkula, Zirakpur, Derabassi, Patiala, Banur, Ambala, Ludhiana, Mandi Gobindgarh, and Chamkaur Sahib.

---

## 🚀 Key Platform Features

### 1. 📊 Mobility Overview & Executive Diagnostics
* **Live Dynamic KPI Cards:** Real-time metrics for **Total Ridership**, **Scheduled Trips**, **Average Capacity Utilization (%)**, and **Peak Demand Windows**.
* **Executive Diagnostics Narrative:** Automatically synthesizes high-density artery reports, fleet health grades, and operational recommendations.

### 2. 🛣️ Route Intelligence
* **Corridor Volume Comparison:** Interactive horizontal bar charts comparing cumulative passenger volume across all 6 campus routes.
* **Capacity Utilization (%) vs. 75% Target:** Visualizes seat occupancy against institutional capacity thresholds to flag underutilized buses or potential overcrowding.
* **Corridor Analytical Summary Table:** Granular tabular metrics broken down by Origin Hub, Total Runs, Volume, Average per Trip, and Occupancy Rate.

### 3. ⏱️ Time Analytics
* **Operational Shift Volume Distribution:** Detailed analysis comparing Morning (inbound rush), Afternoon (intermittent shifts), and Evening (dispersal rush).
* **Academic Weekday Transit Trajectory:** Monday through Sunday passenger traffic patterns highlighting peak instruction days versus weekend minimal operations.
* **Peak Window Alert Banner:** Highlights the specific shift driving maximum transit load.

### 4. 📈 Mobility Trends
* **Longitudinal Ridership Timeline:** Interactive time-series tracking daily passenger numbers.
* **7-Day Rolling Moving Average:** Dashed smoothing spline curve to isolate underlying commuter demand growth from weekend dips.

### 5. 🔍 Data Explorer & Export
* **Searchable & Sortable Data Table:** Explore all raw records matching active sidebar filters.
* **Instant Filtered CSV Export:** Download customized subsets of transport records with a single click.

### 6. 🛡️ Data Quality & Governance Audit
* **Scorecard Verification:** Automated auditing for missing passenger counts, unrecorded capacities, non-positive numbers, and duplicate entries.
* **Zero-Division Protection:** Automatically assigns `NaN` occupancy rates to records with missing/invalid capacities to safeguard mathematical calculations.
* **Administrative Review Table:** Isolates flagged records requiring clerical verification.

---

## 🎨 Design System

TransitIQ features a bespoke, dark-mode design system inspired by **Linear**, **Vercel**, and **Stripe**:
* **Canvas Surface:** Deep Obsidian Charcoal (`#0B0F17`)
* **Card Surfaces:** Dark Slate Elevated (`#111827` and `#162032`)
* **Accent Colors:** Electric Lime (`#A3E635`), Emerald Green (`#10B981`), and Sky Cyan (`#38BDF8`)
* **Border Radii:** Consistent `16px` rounded corners with subtle borders (`rgba(255, 255, 255, 0.08)`)
* **Micro-interactions:** Smooth hover elevation, rounded chart corners, and high-contrast typography (`Plus Jakarta Sans` / `Inter`).

---

## 🏗️ Architecture & Project Directory Structure

```text
Campus Transport Analysis/
│
├── data/
│   ├── sample_transport_data.csv   # 486 verified synthetic trip records for CGC Jhanjeri
│   └── README.md                   # Complete data dictionary & schema documentation
│
├── src/
│   ├── __init__.py                 # Marks src as an importable Python package
│   ├── data_loader.py              # Schema validation, error handling, date parsing & quality audit
│   ├── analysis.py                 # Pure Pandas aggregations, averages, busiest routes & KPIs
│   └── visualizer.py               # Enterprise Plotly dark chart functions
│
├── app.py                          # Streamlit SaaS web application entry point
├── tests_suite.py                  # Automated unit and regression test runner (5/5 suites)
├── requirements.txt                # Production dependency locks
├── .gitignore                      # Git exclusion rules for clean repository state
└── README.md                       # Comprehensive project documentation
```

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Data Processing & Analytics:** Pandas, NumPy
* **Data Visualization:** Plotly Express & Plotly Graph Objects
* **Frontend Web Framework:** Streamlit
* **Styling:** Custom Scoped CSS (Design Tokens, Grid System, Responsive Media Queries)

---

## 💻 Installation & Local Execution

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/Campus-Transport-Analysis.git
cd Campus-Transport-Analysis
```

### 2. Set Up a Virtual Environment (Recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Required Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Test Suite
```bash
python tests_suite.py
```

### 5. Launch the Dashboard
```bash
streamlit run app.py
```
*The TransitIQ platform will open automatically in your browser at `http://localhost:8501`.*

---

## 🔄 Project Workflow

```
+----------------------------------+
|      CSV Dataset Ingestion       |
|  (Default Fleet or User Upload)  |
+-----------------+----------------+
                  |
                  v
+-----------------+----------------+
|     src/data_loader.py           |
|  - Schema Validation (10 cols)   |
|  - Quality Audit & Imputation    |
|  - Zero-Division Protection      |
+-----------------+----------------+
                  |
                  v
+-----------------+----------------+
|       src/analysis.py            |
|  - Route Summaries & Averages    |
|  - Shift & Weekday Aggregation   |
|  - Dynamic Executive KPIs        |
+-----------------+----------------+
                  |
                  v
+-----------------+----------------+
|      src/visualizer.py           |
|  - Linear/Vercel Dark Theme      |
|  - Plotly Interactive Visuals    |
|  - Responsive Container Padding  |
+-----------------+----------------+
                  |
                  v
+-----------------+----------------+
|             app.py               |
|  - Modern Collapsible Sidebar    |
|  - 6-Section Enterprise Tabs     |
|  - Dynamic Filter Reactivity     |
+----------------------------------+
```

---

## 📋 CSV Data Schema

Custom uploaded datasets must adhere to the following 10-column schema:

| Column Header | Type | Format / Example | Description |
| :--- | :--- | :--- | :--- |
| `date` | Date String | `YYYY-MM-DD` | Date of the transport trip |
| `weekday` | String | `Monday`, `Tuesday` | Day of the week |
| `route_id` | String | `CGC-R01` | Unique route identifier |
| `route_name` | String | `Chandigarh - Mohali Express` | Full corridor title |
| `starting_area` | String | `Chandigarh` | Origin hub / catchment area |
| `bus_id` | String | `BUS-R01-01` | Neutral bus fleet ID |
| `departure_time` | String | `07:45 AM` | Departure timestamp |
| `time_slot` | String | `Morning`, `Evening` | Operational shift window |
| `passenger_count` | Integer | `42` | Actual passengers on the trip |
| `bus_capacity` | Integer | `52` | Maximum seated capacity of the bus |

---

## ⚠️ Academic Disclaimer

> **Synthetic Educational Model:** The default dataset contains programmatically generated synthetic records tailored for academic demonstration at **Chandigarh Group of Colleges (CGC), Jhanjeri**. It models regional transit corridors (Kharar, Mohali, Panchkula, Patiala, etc.) accurately, but does not expose real student personal identities, official Punjab driver assignments, or proprietary institutional GPS tracking logs.

---

## 🔮 Future Enhancements

* **Predictive ML Demand Forecasting:** Implementing an autoregressive model (ARIMA/Prophet) to forecast next-semester bus pass demand per route.
* **Fleet Carbon Footprint Tracker:** Estimating greenhouse gas emissions saved by campus transit versus single-occupant private commuting.
* **Multi-Campus Multi-Tenant Mode:** Extending the platform architecture to support multiple affiliated institutions across Punjab.

---

## 📄 License
This project is developed for educational purposes under the **MIT License**.
=======
# TransitIQ-Campus-Mobility-Analytics
A Data Science mini project for campus transportation analytics, route intelligence, passenger demand analysis and fleet capacity optimization.
>>>>>>> origin/main
