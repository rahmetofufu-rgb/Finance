import plotly.express as px
import plotly.io as pio
from preprocess import load_and_clean_data

pio.renderers.default = "browser"

def show_dashboard():
    df = load_and_clean_data()

    if df.empty:
        print("No data to display.")
        return

    # ===== 1. CATEGORY SUMMARY =====
    cat = df.groupby("category")["amount"].sum().reset_index()

    # ===== 2. DONUT CHART =====
    fig1 = px.pie(
        cat,
        values="amount",
        names="category",
        title="Spending Distribution"
    )
    fig1.update_traces(hole=0.5)  # 🔥 makes it donut
    fig1.show()

    # ===== 3. BAR CHART =====
    fig2 = px.bar(
        cat,
        x="category",
        y="amount",
        title="Spending by Category",
        text_auto=True
    )
    fig2.show()

    # ===== 4. LINE CHART (TIME TREND) =====
    df["date"] = df["date"].sort_values()
    daily = df.groupby("date")["amount"].sum().reset_index()

    fig3 = px.line(
        daily,
        x="date",
        y="amount",
        title="Spending Over Time",
        markers=True
    )
    fig3.show()

    # ===== 5. SUMMARY =====
    total = df["amount"].sum()
    avg = df["amount"].mean()

    print("\n===== DASHBOARD SUMMARY =====")
    print(f"Total Spending: {total}")
    print(f"Average Spending: {avg}")