import datetime
import requests

CATEGORIES = ("Food", "Rent", "Freelance", "Utilities", "Entertainment")
API_URL = "https://open.er-api.com/v6/latest/USD" 


class Transaction:

    def __init__(self, amount, category, trans_type, date):
        self.amount = float(amount)
        self.category = category
        self.trans_type = trans_type.lower()
        self.date = date

    def __str__(self):
        sign = "+" if self.trans_type == "income" else "-"
        return f"[{self.date}] {self.category:<14} | {self.trans_type.capitalize():<7} | {sign}${self.amount:,.2f}"


class BudgetManager:

    def __init__(self):
        self.transactions = []

    def add_transaction(self, amount, category, trans_type, date):
        record = Transaction(amount, category, trans_type, date)
        self.transactions.append(record)

    def get_net_balance(self):
        total_income = sum(
            t.amount for t in self.transactions if t.trans_type == "income"
        )
        total_expense = sum(
            t.amount for t in self.transactions if t.trans_type == "expense"
        )
        return total_income, total_expense, total_income - total_expense

    def get_active_summary_sets(self):
        unique_categories = {t.category for t in self.transactions}
        unique_dates = {t.date for t in self.transactions}
        return unique_categories, unique_dates

def convert_currency(usd_amount, target_currency):
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()

        rates = data.get("rates", {})
        target_currency = target_currency.upper().strip()

        if target_currency not in rates:
            print(f"Error: Currency code '{target_currency}' not found.")
            return None

        converted = usd_amount * rates[target_currency]
        return converted, rates[target_currency]

    except requests.exceptions.RequestException as err:
        print(f"Network/API error occurred: {err}")
        return None
    except ValueError:
        print("Error: Unable to parse JSON response from the API.")
        return None

def get_valid_amount():
    while True:
        try:
            value = float(input("Enter amount ($): "))
            if value <= 0:
                print("Amount must be greater than zero.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def get_valid_category():
    print("\nAvailable Categories:")
    for idx, cat in enumerate(CATEGORIES, start=1):
        print(f"  {idx}. {cat}")

    while True:
        try:
            choice = int(input("Select category number: "))
            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]
            print(f"Please enter a number between 1 and {len(CATEGORIES)}.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def get_valid_type():
    while True:
        t_type = input("Enter type ('income' or 'expense'): ").strip().lower()
        if t_type in ("income", "expense"):
            return t_type
        print("Invalid type. Please type 'income' or 'expense'.")

    
def main():
    manager = BudgetManager()

    while True:
        print("\n=== Freelancer Financial Tracker ===")
        print("1. Log a new transaction (Income or Expense)")
        print("2. View all active transactions")
        print("3. Calculate and display current net balance")
        print("4. Convert net balance to foreign currency (Live API)")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            t_type = get_valid_type()
            category = get_valid_category()
            amount = get_valid_amount()
            date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
            date_str = date_input if date_input else str(datetime.date.today())

            manager.add_transaction(amount, category, t_type, date_str)
            print("Transaction logged successfully.")

        elif choice == "2":
            if not manager.transactions:
                print("No transactions recorded yet.")
            else:
                print("\n--- Active Transactions ---")
                for record in manager.transactions:
                    print(record)

                active_cats, active_dates = manager.get_active_summary_sets()
                print(f"\nUnique Categories Used: {', '.join(sorted(active_cats))}")
                print(f"Active Dates: {', '.join(sorted(active_dates))}")

        elif choice == "3":
            income, expense, net = manager.get_net_balance()
            print("\n--- Financial Summary ---")
            print(f"Total Income:   ${income:,.2f}")
            print(f"Total Expenses: ${expense:,.2f}")
            print(f"Net Balance:    ${net:,.2f}")

        elif choice == "4":
            _, _, net_usd = manager.get_net_balance()
            print(f"Current Net Balance: ${net_usd:,.2f} USD")
            target = input("Enter target 3-letter currency code (e.g., EUR, GBP, JPY): ")
            result = convert_currency(net_usd, target)
            if result is not None:
                converted_val, rate = result
                print(f"Exchange Rate: 1 USD = {rate} {target.upper().strip()}")
                print(f"Converted Balance: {converted_val:,.2f} {target.upper().strip()}")

        elif choice == "5":
            print("Exiting Budget Tracker. Goodbye!")
            break

        else:
            print("Invalid menu choice. Please select 1 through 5.")


if __name__ == "__main__":
    main() 
