from preprocess import load_and_clean_data

def analyze_data():
    df = load_and_clean_data()

    print("\nTotal Spending:", df["amount"].sum())

    print("\nSpending by Category:")
    print(df.groupby("category")["amount"].sum())

    print("\nAverage Spending:", df["amount"].mean())