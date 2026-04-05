import pandas as pd

def load_and_clean_data():
    df = pd.read_csv("data/expenses.csv")

    df["date"] = pd.to_datetime(df["date"])
    df = df.dropna()

    df["category"] = df["category"].str.strip().str.title()

    return df