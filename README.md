# 📊 Sales Performance Dashboard

An interactive sales analytics dashboard built with **Streamlit** and **Plotly**, using the classic **Superstore** retail dataset.

> **Resume-ready project** demonstrating: data wrangling with Pandas, interactive charting with Plotly, multi-page Streamlit app design, KPI analytics, and drill-through reporting.

---

## 🖥️ Live Features

| Feature | Description |
|---|---|
| **KPI Cards** | Total Revenue, Total Orders, Avg Order Value, Return Rate, Profit Margin |
| **Monthly Trend** | Line chart — Revenue & Profit over time (2019–2022) |
| **Top 10 Products** | Horizontal bar chart by revenue |
| **Region Map** | US Choropleth — revenue by state |
| **Drill-Through** | Region → State → Category → individual orders table |
| **Slicers** | Year · Category · Region · Segment — all charts update live |
| **Heatmaps** | Segment × Ship Mode, Region × Category |
| **Bubble Chart** | Sub-category Sales vs Profit |

---

## 🚀 Quick Start

### 1. Clone / download the project
```bash
git clone <your-repo-url>
cd sales_dashboard
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app.py
```

The dashboard opens automatically at **http://localhost:8501**

---

## 📁 Project Structure

```
sales_dashboard/
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── data/
    └── superstore.csv   # Superstore retail dataset (9,994 orders)
```

---

## 📦 Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3.9+** | Core language |
| **Streamlit** | Web app framework |
| **Plotly** | Interactive charts |
| **Pandas** | Data wrangling |
| **NumPy** | Numerical ops |

All tools are **100% free and open-source**.

---

## 📊 Dataset

- **Source:** Superstore Sales (popular Kaggle / Tableau sample dataset)
- **Size:** 9,994 orders
- **Period:** 2019 – 2022
- **Columns:** Order ID, Date, Customer, Region, State, Category, Sub-Category, Product, Sales, Quantity, Discount, Profit, Ship Mode, Segment

---

## 💡 Key Concepts Demonstrated

- **Multi-filter interactivity** — sidebar slicers that update all charts
- **KPI delta calculation** — YoY comparison logic
- **Drill-through reporting** — Region → State → Orders table with live search
- **Choropleth mapping** — US state-level revenue map
- **Dark-themed UI** — Custom CSS injected into Streamlit
- **Performance** — `@st.cache_data` for fast data reloads

---

## 🌐 Deploy for Free

### Streamlit Cloud (recommended)
1. Push to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repo → set `app.py` as main file → Deploy

### Other free options
- **Render** — connect GitHub repo, set start command: `streamlit run app.py --server.port $PORT`
- **Railway** — similar GitHub-based deploy

---

## 📸 Screenshots

Run locally and take screenshots for your resume/portfolio — the dark theme looks great!

---

*Built for portfolio / resume purposes. Dataset is synthetic but modeled on the classic Tableau Superstore sample.*
