# Finance Tracker

A simple **Python‑based personal finance tracker** that lets you:

✔️ Add daily expenses  
✔️ Analyze spending by category and total costs  
✔️ Display interactive dashboards  
✔️ Predict future spending trends  

This tool is great for **tracking personal expenses** and getting basic insights into your spending.

---

## 🛠️ Features

- **Add Expense:** Record date, category, amount, and description  
- **Analyze Data:** Shows total spending, spending per category, and average spending  
- **Dashboard:** Visual charts (donut, bar, time trend) of your expenses  
- **Prediction:** Basic spending forecast using linear regression

---

## 📁 Repository Structure


Finance/
├── data/
│ └── expenses.csv ← Stores recorded expenses
├── add_expense.py ← Adds a new expense
├── analyze.py ← Shows spending statistics
├── dashboard.py ← Uses Plotly charts
├── main.py ← Main menu interface
├── prediction.py ← Predicts future spending
├── preprocess.py ← Loads and cleans data
├── requirements.txt ← Project dependencies


---

## 🚀 Getting Started

### 1. Clone the Repo

```bash
git clone https://github.com/rahmetofufu-rgb/Finance.git
cd Finance
2. Install Dependencies

Create a virtual environment (optional):

python -m venv venv
source venv/bin/activate   # On Windows use venv\Scripts\activate

Install required packages:

pip install -r requirements.txt
📌 How to Use

Run the main program:

python main.py

A menu will appear:

==== FINANCE TRACKER ====
1. Add Expense
2. Analyze Data
3. Dashboard
4. Predict Spending
5. Exit

Choose an option (1‑5) to interact with the tool.

📊 What Each Option Does
1) Add Expense

Records an expense to data/expenses.csv.

2) Analyze Data

Prints:

Total spending
Spending by category
Average daily spend
3) Dashboard

Shows spending visuals using Plotly charts:

Donut chart by category
Bar chart by category
Line chart of spending over time
4) Predict Spending

Uses Linear Regression to forecast spending for the next 7 days.

📦 Dependencies

See requirements.txt:

pandas
numpy
scikit-learn
matplotlib
plotly

Install with:

pip install pandas numpy scikit-learn matplotlib plotly
💡 Notes
Make sure data/expenses.csv exists before adding expenses.
Empty data will show warnings in charts and predictions.



---

If you want, I can reformat this README to include badges (like Python version, license, build status) or tailor it to a **professional project portfolio** style.
::contentReference[oaicite:1]{index=1}
