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
