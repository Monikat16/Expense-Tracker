import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# ------------------------------------
# Initialize CSV File
# ------------------------------------
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Amount", "Category", "Description"])


# ------------------------------------
# Add Expense
# ------------------------------------
def add_expense():
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")  # Validate date format

        amount = float(input("Enter amount: "))
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

        category = input("Enter category: ").strip()
        if not category:
            raise ValueError("Category cannot be empty")

        description = input("Enter description: ")

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, amount, category, description])

        print("✅ Expense added successfully.")

    except ValueError as e:
        print("❌ Error:", e)
    except Exception as e:
        print("❌ Unexpected error:", e)


# ------------------------------------
# View All Expenses
# ------------------------------------
def view_all_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            print("\n--- All Expenses ---")
            for row in reader:
                print(
                    f"{row['Date']} | ₹{row['Amount']} | "
                    f"{row['Category']} | {row['Description']}"
                )

    except FileNotFoundError:
        print("❌ Expense file not found.")
    except Exception as e:
        print("❌ Error:", e)


# ------------------------------------
# Category-Wise Summary
# ------------------------------------
def category_wise_summary():
    summary = {}

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                category = row["Category"]
                amount = float(row["Amount"])
                summary[category] = summary.get(category, 0) + amount

        print("\n--- Category Wise Summary ---")
        for category, total in summary.items():
            print(f"{category}: ₹{total}")

    except Exception as e:
        print("❌ Error:", e)


# ------------------------------------
# Monthly Report Generation
# ------------------------------------
def monthly_report():
    try:
        month = input("Enter month (YYYY-MM): ")
        total = 0

        print(f"\n--- Monthly Report for {month} ---")

        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Date"].startswith(month):
                    amount = float(row["Amount"])
                    total += amount
                    print(
                        f"{row['Date']} | {row['Category']} | "
                        f"₹{amount} | {row['Description']}"
                    )

        print(f"\nTotal Expense for {month}: ₹{total}")

    except Exception as e:
        print("❌ Error:", e)


# ------------------------------------
# Main Menu
# ------------------------------------
def main():
    initialize_file()

    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-Wise Summary")
        print("4. Monthly Report")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            category_wise_summary()
        elif choice == "4":
            monthly_report()
        elif choice == "5":
            print("✅ Application exited.")
            break
        else:
            print("❌ Invalid choice. Please try again.")


# ------------------------------------
# Program Entry Point
# ------------------------------------
if __name__ == "__main__":
    main()