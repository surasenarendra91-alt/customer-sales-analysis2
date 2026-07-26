"""
Interactive Sales Dashboard
============================
Week 6 Project: Data Visualization Mastery with Seaborn & Plotly

This script loads sales_data.csv, generates a set of statistical
visualizations with Seaborn, builds an interactive Plotly dashboard,
and saves all chart images to the visualizations/ folder.

Author: Your Name
Date: 2026
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ---------------------------------------------------------------
# 0. Setup
# ---------------------------------------------------------------
OUTPUT_DIR = "visualizations"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Cohesive color palette used across every chart
PALETTE = ["#264653", "#2A9D8F", "#E9C46A", "#F4A261", "#E76F51"]
sns.set_theme(style="whitegrid", palette=PALETTE, font_scale=1.05)
plt.rcParams["figure.dpi"] = 120


def load_data(path="sales_data.csv"):
    df = pd.read_csv(path, parse_dates=["Date"])
    df["Revenue"] = df["Price"] * df["UnitsSold"]
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    return df


# ---------------------------------------------------------------
# 1. Seaborn: Box plot — Price distribution by Category
# ---------------------------------------------------------------
def plot_box(df):
    plt.figure(figsize=(9, 6))
    sns.boxplot(x="Category", y="Price", data=df, palette=PALETTE)
    plt.title("Price Distribution by Category", fontsize=15, fontweight="bold")
    plt.xlabel("Category")
    plt.ylabel("Price ($)")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/01_boxplot_price_by_category.png")
    plt.close()


# ---------------------------------------------------------------
# 2. Seaborn: Violin plot — Units sold by Customer Segment
# ---------------------------------------------------------------
def plot_violin(df):
    plt.figure(figsize=(9, 6))
    sns.violinplot(x="CustomerSegment", y="UnitsSold", data=df, palette=PALETTE)
    plt.title("Units Sold Distribution by Customer Segment", fontsize=15, fontweight="bold")
    plt.xlabel("Customer Segment")
    plt.ylabel("Units Sold")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/02_violin_units_by_segment.png")
    plt.close()


# ---------------------------------------------------------------
# 3. Seaborn: Correlation heatmap
# ---------------------------------------------------------------
def plot_heatmap(df):
    numeric_df = df[["Price", "UnitsSold", "Revenue"]]
    corr = numeric_df.corr()
    plt.figure(figsize=(6, 5))
    sns.heatmap(corr, annot=True, cmap="YlGnBu", fmt=".2f", linewidths=0.5, square=True)
    plt.title("Correlation Heatmap (Numerical Features)", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/03_correlation_heatmap.png")
    plt.close()


# ---------------------------------------------------------------
# 4. Seaborn: 2x2 subplot dashboard grid
# ---------------------------------------------------------------
def plot_2x2_grid(df):
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Sales Overview — Multi-Plot Dashboard", fontsize=17, fontweight="bold")

    # Top-left: bar chart, revenue by category
    rev_by_cat = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
    sns.barplot(x=rev_by_cat.values, y=rev_by_cat.index, ax=axes[0, 0], palette=PALETTE)
    axes[0, 0].set_title("Total Revenue by Category")
    axes[0, 0].set_xlabel("Revenue ($)")

    # Top-right: line plot, monthly revenue trend
    monthly = df.groupby("Month")["Revenue"].sum().reset_index()
    sns.lineplot(x="Month", y="Revenue", data=monthly, marker="o", ax=axes[0, 1], color=PALETTE[1])
    axes[0, 1].set_title("Monthly Revenue Trend")
    axes[0, 1].tick_params(axis="x", rotation=45)

    # Bottom-left: countplot, orders by segment
    sns.countplot(x="CustomerSegment", data=df, ax=axes[1, 0], palette=PALETTE)
    axes[1, 0].set_title("Order Count by Customer Segment")

    # Bottom-right: scatter, price vs units sold
    sns.scatterplot(x="Price", y="UnitsSold", hue="Category", data=df,
                     ax=axes[1, 1], palette=PALETTE, s=60)
    axes[1, 1].set_title("Price vs. Units Sold")
    axes[1, 1].legend(fontsize=8)

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(f"{OUTPUT_DIR}/04_2x2_dashboard_grid.png")
    plt.close()


# ---------------------------------------------------------------
# 5. Plotly: Interactive charts (hover, dropdown, animation)
# ---------------------------------------------------------------
def build_interactive_dashboard(df):
    # 5a. Interactive scatter with hover info
    fig1 = px.scatter(
        df, x="Price", y="UnitsSold", color="Category", size="Revenue",
        hover_data=["CustomerSegment", "Date"],
        color_discrete_sequence=PALETTE,
        title="Interactive: Price vs Units Sold (hover for details)"
    )
    fig1.write_html(f"{OUTPUT_DIR}/05_interactive_scatter.html")

    # 5b. Interactive bar chart with dropdown to switch metric
    rev_by_cat = df.groupby("Category")["Revenue"].sum().reset_index()
    units_by_cat = df.groupby("Category")["UnitsSold"].sum().reset_index()

    fig2 = go.Figure()
    fig2.add_trace(go.Bar(x=rev_by_cat["Category"], y=rev_by_cat["Revenue"],
                           name="Revenue", marker_color=PALETTE[0]))
    fig2.add_trace(go.Bar(x=units_by_cat["Category"], y=units_by_cat["UnitsSold"],
                           name="Units Sold", marker_color=PALETTE[2], visible=False))

    fig2.update_layout(
        title="Interactive: Category Performance (use dropdown)",
        updatemenus=[{
            "buttons": [
                {"label": "Revenue", "method": "update",
                 "args": [{"visible": [True, False]}, {"yaxis": {"title": "Revenue ($)"}}]},
                {"label": "Units Sold", "method": "update",
                 "args": [{"visible": [False, True]}, {"yaxis": {"title": "Units Sold"}}]},
            ],
            "direction": "down", "x": 1.0, "y": 1.15
        }]
    )
    fig2.write_html(f"{OUTPUT_DIR}/06_interactive_dropdown_bar.html")

    # 5c. Animated trend over time by category
    daily = df.groupby(["Month", "Category"])["Revenue"].sum().reset_index()
    fig3 = px.bar(
        daily, x="Category", y="Revenue", color="Category",
        animation_frame="Month", range_y=[0, daily["Revenue"].max() * 1.2],
        color_discrete_sequence=PALETTE,
        title="Animated: Monthly Revenue by Category"
    )
    fig3.write_html(f"{OUTPUT_DIR}/07_animated_monthly_revenue.html")

    # 5d. Combined subplot dashboard (Plotly)
    fig4 = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Revenue Share by Category", "Segment Distribution"),
        specs=[[{"type": "domain"}, {"type": "domain"}]]
    )
    fig4.add_trace(go.Pie(labels=rev_by_cat["Category"], values=rev_by_cat["Revenue"],
                          marker=dict(colors=PALETTE)), row=1, col=1)
    seg_counts = df["CustomerSegment"].value_counts()
    fig4.add_trace(go.Pie(labels=seg_counts.index, values=seg_counts.values,
                          marker=dict(colors=PALETTE[1:])), row=1, col=2)
    fig4.update_layout(title_text="Interactive: Sales Composition Dashboard")
    fig4.write_html(f"{OUTPUT_DIR}/08_interactive_pie_dashboard.html")

    print("Interactive HTML charts saved to visualizations/")


# ---------------------------------------------------------------
# Main
# ---------------------------------------------------------------
def main():
    df = load_data("sales_data.csv")

    plot_box(df)
    plot_violin(df)
    plot_heatmap(df)
    plot_2x2_grid(df)
    build_interactive_dashboard(df)

    print("\nAll visualizations generated successfully!")
    print(f"Static charts (Seaborn/Matplotlib) and interactive charts (Plotly) "
          f"are saved in the '{OUTPUT_DIR}/' folder.")


if __name__ == "__main__":
    main()
