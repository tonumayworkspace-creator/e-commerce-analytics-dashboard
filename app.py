# ==========================================
# FULL-WIDTH FILTER + ICON DROPDOWN
# Project: E-commerce Analytics
# ==========================================

import pandas as pd
from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# ------------------------------------------
# Initialize App
# ------------------------------------------
app = Dash(__name__)
app.title = "E-commerce Analytics"

# ------------------------------------------
# Load Data
# ------------------------------------------
customers = pd.read_csv("data/olist_customers_dataset.csv")

orders = pd.read_csv(
    "data/olist_orders_dataset.csv",
    parse_dates=["order_purchase_timestamp"]
).rename(columns={"order_purchase_timestamp": "order_date"})

order_items = pd.read_csv("data/olist_order_items_dataset.csv")
products = pd.read_csv("data/olist_products_dataset.csv").rename(
    columns={"product_category_name": "category"}
)

df = (
    orders.merge(customers, on="customer_id", how="left")
          .merge(order_items, on="order_id", how="left")
          .merge(products, on="product_id", how="left")
)

df["revenue"] = df["price"]

# ------------------------------------------
# Filters
# ------------------------------------------
category_options = [
    {"label": f"🛒 {cat}", "value": cat}
    for cat in sorted(df["category"].dropna().unique())
]

min_date = df["order_date"].min()
max_date = df["order_date"].max()

# ------------------------------------------
# Layout
# ------------------------------------------
app.layout = html.Div(
    style={
        "fontFamily": "Inter, Segoe UI, Arial",
        "background": "linear-gradient(180deg, #f0f4ff, #eef2f7)",
        "padding": "16px"
    },
    children=[

        # HEADER
        html.Div(
            style={
                "textAlign": "center",
                "padding": "14px",
                "background": "linear-gradient(90deg, #667eea, #764ba2)",
                "borderRadius": "14px",
                "color": "white",
                "boxShadow": "0 4px 12px rgba(0,0,0,0.25)",
                "maxWidth": "1200px",
                "margin": "0 auto"
            },
            children=[
                html.H3("E-commerce Analytics Dashboard", style={"margin": "0"}),
                html.Small("Sales • Customers • Retention • Churn")
            ]
        ),

        # FULL-WIDTH FILTER BAR (CENTERED CONTENT)
        html.Div(
            style={
                "width": "100%",
                "marginTop": "16px"
            },
            children=[
                html.Div(
                    style={
                        "maxWidth": "1200px",
                        "margin": "0 auto",
                        "display": "grid",
                        "gridTemplateColumns": "1fr 1fr",
                        "gap": "20px",
                        "backgroundColor": "white",
                        "padding": "16px",
                        "borderRadius": "14px",
                        "boxShadow": "0 3px 8px rgba(0,0,0,0.15)",
                        "alignItems": "end"
                    },
                    children=[

                        # Date Range
                        html.Div(
                            style={"display": "flex", "flexDirection": "column"},
                            children=[
                                html.Label(
                                    "📅 Date Range",
                                    style={"fontWeight": "600", "marginBottom": "6px"}
                                ),
                                dcc.DatePickerRange(
                                    id="date_filter",
                                    start_date=min_date,
                                    end_date=max_date,
                                    display_format="YYYY-MM-DD"
                                )
                            ]
                        ),

                        # Category Dropdown (With Icons)
                        html.Div(
                            style={"display": "flex", "flexDirection": "column"},
                            children=[
                                html.Label(
                                    "🛒 Category",
                                    style={"fontWeight": "600", "marginBottom": "6px"}
                                ),
                                dcc.Dropdown(
                                    id="category_filter",
                                    options=category_options,
                                    placeholder="🛒 All Categories",
                                    clearable=True
                                )
                            ]
                        ),
                    ]
                )
            ]
        ),

        html.Div(id="kpi_section", style={"marginTop": "18px"}),
        html.Div(id="charts_section", style={"marginTop": "20px"})
    ]
)

# ------------------------------------------
# Callback
# ------------------------------------------
@app.callback(
    Output("kpi_section", "children"),
    Output("charts_section", "children"),
    Input("date_filter", "start_date"),
    Input("date_filter", "end_date"),
    Input("category_filter", "value")
)
def update_dashboard(start_date, end_date, category):

    dff = df.copy()

    if start_date and end_date:
        dff = dff[
            (dff["order_date"] >= start_date) &
            (dff["order_date"] <= end_date)
        ]

    if category:
        dff = dff[dff["category"] == category]

    revenue = dff["revenue"].sum()
    orders = dff["order_id"].nunique()
    customers = dff["customer_id"].nunique()
    aov = revenue / orders if orders else 0

    last_order = dff.groupby("customer_id")["order_date"].max().reset_index()
    churned = (dff["order_date"].max() - last_order["order_date"]).dt.days.gt(90).sum()

    # KPI GRID
    kpis = html.Div(
        style={
            "maxWidth": "1200px",
            "margin": "0 auto",
            "display": "grid",
            "gridTemplateColumns": "repeat(5, 1fr)",
            "gap": "12px"
        },
        children=[
            kpi("💰", "Revenue", f"${revenue:,.0f}", "#43cea2", "#185a9d"),
            kpi("🧾", "Orders", f"{orders:,}", "#f7971e", "#ffd200"),
            kpi("👥", "Customers", f"{customers:,}", "#fc5c7d", "#6a82fb"),
            kpi("📊", "AOV", f"${aov:,.0f}", "#7f00ff", "#e100ff"),
            kpi("⚠️", "Churned", f"{churned:,}", "#ff416c", "#ff4b2b"),
        ]
    )

    monthly = (
        dff.groupby(dff["order_date"].dt.to_period("M"))["revenue"]
        .sum()
        .reset_index()
    )
    monthly["order_date"] = monthly["order_date"].astype(str)

    line_fig = px.line(
        monthly,
        x="order_date",
        y="revenue",
        title="📈 Monthly Revenue Trend",
        template="simple_white",
        color_discrete_sequence=["#667eea"]
    )

    category_df = (
        dff.groupby("category")["revenue"]
        .sum()
        .reset_index()
        .sort_values("revenue", ascending=False)
    )

    bar_fig = px.bar(
        category_df,
        x="category",
        y="revenue",
        title="📊 Revenue by Category",
        template="simple_white",
        color_discrete_sequence=["#43cea2"]
    )

    charts = html.Div(
        style={"maxWidth": "1200px", "margin": "0 auto"},
        children=[
            chart_box(line_fig),
            chart_box(bar_fig, margin=True)
        ]
    )

    return kpis, charts

# ------------------------------------------
# UI Components
# ------------------------------------------
def kpi(icon, title, value, c1, c2):
    return html.Div(
        style={
            "background": f"linear-gradient(135deg, {c1}, {c2})",
            "padding": "14px",
            "borderRadius": "14px",
            "color": "white",
            "textAlign": "center",
            "boxShadow": "0 4px 10px rgba(0,0,0,0.25)"
        },
        children=[
            html.Div(icon, style={"fontSize": "20px"}),
            html.Small(title),
            html.H4(value, style={"margin": "4px 0 0 0"})
        ]
    )

def chart_box(fig, margin=False):
    return html.Div(
        style={
            "backgroundColor": "white",
            "padding": "16px",
            "borderRadius": "14px",
            "marginTop": "16px" if margin else "0",
            "boxShadow": "0 4px 10px rgba(0,0,0,0.18)"
        },
        children=[dcc.Graph(figure=fig)]
    )

# ------------------------------------------
# Run App
# ------------------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050)
