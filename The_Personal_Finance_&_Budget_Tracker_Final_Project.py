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
