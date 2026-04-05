import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from preprocess import load_and_clean_data
import matplotlib.pyplot as plt

def predict_spending():
    df = load_and_clean_data()

    daily = df.groupby("date")["amount"].sum().reset_index()

    daily["days"] = (daily["date"] - daily["date"].min()).dt.days

    X = daily[["days"]]
    y = daily["amount"]

    model = LinearRegression()
    model.fit(X, y)

    future_days = np.array(range(daily["days"].max()+1,
                                daily["days"].max()+8)).reshape(-1, 1)

    predictions = model.predict(future_days)

    # Plot
    plt.plot(daily["date"], y, label="Actual")

    future_dates = pd.date_range(start=daily["date"].max(), periods=7)
    plt.plot(future_dates, predictions, label="Predicted")

    plt.legend()
    plt.title("Spending Prediction")
    plt.show()