# 📊 E-commerce Analytics Dashboard (Plotly Dash)

A **professional, interactive E-commerce Analytics Dashboard** built using **Plotly Dash + Pandas**, designed to showcase real-world analytics skills for recruiters and hiring managers.

This project analyzes the **Brazilian E-commerce (Olist) dataset** and delivers business-ready insights through KPIs, filters, and interactive visualizations.

---

## 🚀 Live Features

- 📅 **Date Range Filter** (dynamic updates)
- 🛒 **Product Category Filter with Icons**
- 💰 **Business KPIs** (Revenue, Orders, Customers, AOV, Churn)
- 📈 **Monthly Revenue Trend (Animated)**
- 📊 **Revenue by Product Category**
- ⚠️ **Customer Churn Identification (90-day inactivity logic)**
- 🎨 **Modern, colorful, recruiter-grade UI**
- ✨ **Smooth animations & transitions**

---

## 🧠 Business Questions Answered

- How is revenue trending month-over-month?
- Which product categories generate the highest revenue?
- What is the average order value?
- How many customers are repeat vs one-time buyers?
- How many customers are churned based on inactivity?
- How do KPIs change across time and categories?

---

## 🛠️ Tech Stack

- **Python**
- **Pandas** – data processing & aggregation
- **Plotly Express** – interactive visualizations
- **Dash (Plotly)** – web application framework
- **CSS (inline)** – UI styling & animations

---

## 📂 Project Structure

```
E-commerce Analytics/
│
├── app.py                 # Main Dash application
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
│
└── data/                  # Kaggle (Olist) dataset CSV files
    ├── olist_customers_dataset.csv
    ├── olist_orders_dataset.csv
    ├── olist_order_items_dataset.csv
    └── olist_products_dataset.csv
```

---

## 📊 Key KPIs Explained

| KPI | Description |
|----|------------|
| Total Revenue | Sum of all product prices |
| Total Orders | Unique orders placed |
| Total Customers | Unique customers |
| Average Order Value | Revenue ÷ Orders |
| Churned Customers | No purchase in last 90 days |

---

## 📈 Dashboard Logic Highlights

- **Revenue Calculation**: Based on order item prices
- **Churn Definition**: Customer inactive for more than 90 days
- **Filters**: All KPIs and charts update dynamically
- **Performance**: Aggregations handled efficiently with Pandas

---

## ▶️ How to Run Locally

### 1️⃣ Clone the Repository
```bash
git clone <your-repo-url>
cd E-commerce\ Analytics
```

### 2️⃣ Create & Activate Virtual Environment (Recommended)
```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the App
```bash
python app.py
```

Open your browser at:
```
http://127.0.0.1:8050
```

---

## 📦 Dataset Source

- **Brazilian E-Commerce Public Dataset (Olist)**
- Source: Kaggle
- Contains real-world orders, customers, and product data

---

## 🎯 Why This Project Matters

This project demonstrates:
- End-to-end data analysis
- Business-focused KPI design
- Interactive dashboard development
- Clean UI/UX thinking
- Recruiter-ready portfolio quality

It is suitable for roles such as:
- Junior Data Analyst
- Junior Data Scientist
- Business Intelligence Analyst
- Analytics Engineer (Entry-level)

---

## 📸 Screenshots

> Add dashboard screenshots here for maximum recruiter impact.

---

## 🔗 Author

**Tonumay Bhattacharya**  
Aspiring Data Scientist | Analytics | GenAI  

- LinkedIn: *https://www.linkedin.com/in/tonumay-bhattacharya-049887365/*  
- GitHub: *https://github.com/tonumayworkspace-creator?tab=repositories*

---

## ⭐ If You Like This Project

Please ⭐ the repository and feel free to connect or provide feedback.

