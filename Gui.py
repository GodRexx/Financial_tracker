import FreeSimpleGUI as sg
from finance import add_transaction, get_summary, filter_by_category, TransactionTypes
from file_handler import load_data, save_data

transactions = load_data()

# Layout
layout = [
    [sg.Text("💰 Financial Tracker", font=("Arial", 16))],

    [sg.Text("Amount:"), sg.Input(key="amount")],
    [sg.Text("Category:"), sg.Input(key="category")],
    [sg.Text("Type:"), sg.Combo(["income", "expense"], key="type")],
    [sg.Text("Description:"), sg.Input(key="description")],

    [sg.Button("Add Transaction", key="add"),
     sg.Button("View Summary", key="summary"),
     sg.Button("Filter Category", key="filter")],

    [sg.Output(size=(50, 12))],

    [sg.Button("Save & Exit", key="exit")]
]

window = sg.Window("Financial Tracker", layout)

while True:
    event, values = window.read()

    if event == sg.WINDOW_CLOSED or event == "exit":
        save_data(transactions)
        break

    if event == "add":
        try:
            amount = float(values["amount"])
            category = values["category"]
            description = values["description"]

            if values["type"] == "income":
                t_type = TransactionTypes.income
            else:
                t_type = TransactionTypes.expense

            add_transaction(transactions, amount, category, t_type, description)

        except:
            print("Invalid input!")

    elif event == "summary":
        get_summary(transactions)

    elif event == "filter":
        filter_by_category(transactions, values["category"])

window.close()