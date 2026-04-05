import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from preprocess import load_and_clean_data
import pandas as pd

# Set renderer
import plotly.io as pio
pio.renderers.default = "browser"

# Load data
df = load_and_clean_data()
if df.empty:
    print("No data to display.")
    exit()

# Group by category
cat = df.groupby("category")["amount"].sum().reset_index()

# Prepare daily data for line/area charts
df["date"] = pd.to_datetime(df["date"])
daily = df.groupby("date")["amount"].sum().reset_index()

# Create subplot figure: 2 rows x 3 columns
fig = make_subplots(
    rows=2, cols=3,
    subplot_titles=("Column Chart", "Pie Chart", "Line Chart",
                    "Bar Chart", "Area Chart", "Column-Line Chart"),
    specs=[[{"type": "bar"}, {"type": "pie"}, {"type": "scatter"}],
           [{"type": "bar"}, {"type": "scatter"}, {"type": "xy"}]]
)

# ===== Column Chart =====
fig.add_trace(
    go.Bar(x=cat["category"], y=cat["amount"], name="Column"),
    row=1, col=1
)

# ===== Pie Chart =====
fig.add_trace(
    go.Pie(labels=cat["category"], values=cat["amount"], hole=0.5, name="Pie"),
    row=1, col=2
)

# ===== Line Chart =====
fig.add_trace(
    go.Scatter(x=daily["date"], y=daily["amount"], mode="lines+markers", name="Line"),
    row=1, col=3
)

# ===== Bar Chart =====
fig.add_trace(
    go.Bar(x=cat["amount"], y=cat["category"], orientation="h", name="Bar"),
    row=2, col=1
)

# ===== Area Chart =====
fig.add_trace(
    go.Scatter(x=daily["date"], y=daily["amount"], fill="tozeroy", name="Area"),
    row=2, col=2
)

# ===== Column-Line Chart =====
fig.add_trace(
    go.Bar(x=cat["category"], y=cat["amount"], name="Column"), row=2, col=3
)
fig.add_trace(
    go.Scatter(x=cat["category"], y=cat["amount"].rolling(1).mean(), mode="lines+markers", name="Line"),
    row=2, col=3
)

# Update layout
fig.update_layout(
    height=800,
    width=1200,
    title_text="Dashboard - Multiple Chart Types",
    showlegend=False
)

fig.show()