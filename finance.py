from enum import Enum
from datetime import date


class TransactionTypes(Enum):
    income = "income"
    expense = "expense"


def add_transaction(transactions, amount, category, t_type, description=""):
    date_str = str(date.today())

    # optional: keep category consistent
    category = category.capitalize()

    transaction = (date_str, t_type.value, amount, category, description)

    transactions.append(transaction)

    print(f"{t_type.value.capitalize()} of ₹{amount} added under '{category}'")

    return transactions


def get_summary(transactions):
    total_income = 0.0
    total_expense = 0.0

    print("\n--- All Transactions ---")

    for transaction in transactions:
        print(f"{transaction[0]} | {transaction[1]} | ₹{transaction[2]} | {transaction[3]} | {transaction[4]}")

        if transaction[1] == TransactionTypes.income.value:
            total_income += transaction[2]
        elif transaction[1] == TransactionTypes.expense.value:
            total_expense += transaction[2]

    balance = total_income - total_expense

    print("\n--- Summary ---")
    print(f"Total Income: ₹{total_income}")
    print(f"Total Expense: ₹{total_expense}")
    print(f"Balance: ₹{balance}")


def filter_by_category(transactions, category):
    print("\n--- Filtered Transactions ---")

    filtered = []
    category = category.capitalize()

    for transaction in transactions:
        if transaction[3] == category:
            filtered.append(transaction)

    if not filtered:
        print(f"No transactions found for category: {category}")
    else:
        for fil in filtered:
            print(f"{fil[0]} | {fil[1]} | ₹{fil[2]} | {fil[3]} | {fil[4]}")

    return filtered
