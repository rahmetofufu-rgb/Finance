from add_expense import add_expense
from analyze import analyze_data
from dashboard import show_dashboard
from prediction import predict_spending

def main():
    while True:
        print("\n==== FINANCE TRACKER ====")
        print("1. Add Expense")
        print("2. Analyze Data")
        print("3. Dashboard")
        print("4. Predict Spending")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            analyze_data()
        elif choice == "3":
            show_dashboard()
        elif choice == "4":
            predict_spending()
        elif choice == "5":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()