# 📊 Interactive Sales Dashboard

**Week 6 Project — Data Visualization Mastery with Seaborn & Plotly**

## 1. Project Overview

This project analyzes a sample sales dataset (`sales_data.csv`, 100 rows × 5 columns)
to explore **sales trends**, **customer segmentation**, and **product performance**.
It combines Seaborn for statistical, publication-quality static charts with Plotly
for interactive, hover-enabled, and animated visualizations, then brings everything
together in a cohesive dashboard layout.

**Goals:**
- Practice Seaborn statistical chart types (box, violin, heatmap, multi-plot grids)
- Build interactive Plotly charts (hover tooltips, dropdown filters, animation)
- Apply a consistent color scheme and professional styling across all charts
- Package the analysis into a reusable script and a walkthrough notebook

## 2. Dataset

| Column          | Type    | Description                              |
|-----------------|---------|-------------------------------------------|
| Date            | date    | Order date                                |
| Category        | string  | Product category (Electronics, Clothing…) |
| Price           | float   | Unit price ($)                            |
| UnitsSold       | int     | Number of units sold in the order         |
| CustomerSegment | string  | Premium / Standard / Budget               |

`Revenue` (Price × UnitsSold) and `Month` are derived columns added during analysis.

## 3. Setup Instructions

```bash
# 1. Clone the repository
git clone https://github.com/surasenarendra91-alt/customer-sales-analysis.git
cd customer-sales-analysis

# 2. Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the dashboard script (regenerates all charts)
python dashboard.py

# 5. Or explore interactively in Jupyter
jupyter notebook dashboard.ipynb
```

All generated charts (static PNGs + interactive HTML files) are written to the
`visualizations/` folder.

## 4. Code Structure

```
customer-sales-analysis/
│
├── dashboard.py              # Standalone script: loads data, builds & saves all charts
├── dashboard.ipynb           # Annotated notebook walkthrough with narrative + insights
├── sales_data.csv            # Sample dataset (100 rows, 5 columns)
├── requirements.txt          # Python dependencies
├── dashboard_demo.gif        # Animated preview of the static dashboard charts
├── README.md                 # This file
└── visualizations/
    ├── 01_boxplot_price_by_category.png
    ├── 02_violin_units_by_segment.png
    ├── 03_correlation_heatmap.png
    ├── 04_2x2_dashboard_grid.png
    ├── 05_interactive_scatter.html
    ├── 06_interactive_dropdown_bar.html
    ├── 07_animated_monthly_revenue.html
    └── 08_interactive_pie_dashboard.html
```

**Architecture:** `dashboard.py` is organized into single-purpose functions
(`load_data`, `plot_box`, `plot_violin`, `plot_heatmap`, `plot_2x2_grid`,
`build_interactive_dashboard`) orchestrated by `main()`. Each function is
independently testable and reusable — e.g. you can import `load_data` and
`plot_box` into another script without running the whole pipeline.

## 5. Dashboard Guide — Chart Interpretation

| # | Chart | Type | What it shows |
|---|-------|------|----------------|
| 1 | Price Distribution by Category | Seaborn box plot | Median, IQR, and outlier prices per category — useful for spotting pricing spread and anomalies. |
| 2 | Units Sold by Customer Segment | Seaborn violin plot | Full distribution shape of order sizes per segment, beyond just median/quartiles. |
| 3 | Correlation Heatmap | Seaborn heatmap | Linear relationships between Price, Units Sold, and Revenue. |
| 4 | 2×2 Multi-Plot Grid | Seaborn subplots | Revenue by category (bar), monthly revenue trend (line), order count by segment (count), price vs. units sold (scatter) — a full statistical overview in one figure. |
| 5 | Interactive Scatter | Plotly | Price vs. Units Sold, bubble-sized by Revenue, with hover tooltips showing segment and date. |
| 6 | Interactive Dropdown Bar | Plotly | Switch between Revenue and Units Sold views per category using the dropdown menu. |
| 7 | Animated Monthly Revenue | Plotly animation | Press "Play" to watch category revenue evolve month over month. |
| 8 | Sales Composition Dashboard | Plotly pie subplot | Revenue share by category and customer segment distribution side by side. |

## 6. Technical Details

- **Styling:** A single 5-color palette (`#264653, #2A9D8F, #E9C46A, #F4A261, #E76F51`)
  is applied consistently across every Seaborn and Plotly chart for visual cohesion.
- **Data pipeline:** `pandas` is used for loading, type parsing (`Date` as datetime),
  and derived-column engineering (`Revenue`, `Month`).
- **Static rendering:** `matplotlib`/`seaborn` render PNGs at 120 DPI for
  presentation-quality output.
- **Interactivity:** `plotly.express` and `plotly.graph_objects` are used for
  hover tooltips, `updatemenus` dropdown filters, and `animation_frame` transitions.
  Multi-panel Plotly layouts use `make_subplots` with `domain`-type specs for pie charts.

## 7. Testing Evidence

Validation performed before submission:

1. **Data integrity check** — confirmed `sales_data.csv` loads with the expected
   shape `(100, 5)` and no missing values (`df.isna().sum().sum() == 0`).
2. **Script execution** — `python dashboard.py` runs end-to-end without errors and
   produces all 8 expected files in `visualizations/`.
3. **Notebook execution** — `dashboard.ipynb` was executed top-to-bottom
   (`jupyter nbconvert --execute`) with no cell errors; all outputs are baked into
   the notebook for review without needing to re-run it.
4. **Visual spot-check** — each chart was manually reviewed to confirm titles,
   axis labels, legends, and color consistency render correctly.
5. **Interactive check** — each Plotly HTML file was opened in-browser to confirm
   hover tooltips, the dropdown menu, and the animation play button function as intended.

## 8. Notes & Limitations

- `sales_data.csv` included here is a **synthetically generated demo dataset**
  (seeded for reproducibility) meant to exercise all the required chart types.
  Swap in real sales data with the same column names to get meaningful business insights.
- Interactive `.html` files are self-contained (Plotly JS is bundled) and can be
  opened directly in any browser without a server.
