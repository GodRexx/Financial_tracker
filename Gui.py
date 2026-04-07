import PySimpleGUI as sg
from finance import add_transaction, get_summary, filter_by_category, TransactionTypes
from file_handler import load_data, save_data

sg.theme("DarkTeal9")

transactions = load_data()

def format_data(data):
    return [list(t) for t in data]

def update_balance():
    income = sum(t[2] for t in transactions if t[1] == "income")
    expense = sum(t[2] for t in transactions if t[1] == "expense")
    balance = income - expense
    window["balance"].update(f"Balance: ₹{balance}")

layout = [
    [sg.Text("💰 Financial Tracker", font=("Helvetica", 22, "bold"), justification="center", expand_x=True)],

    [sg.Text("Balance: ₹0", key="balance", font=("Helvetica", 14))],

    [sg.Frame("Add Transaction", [
        [sg.Text("Amount", size=(12,1)), sg.Input(key="amount", size=(25,1))],
        [sg.Text("Category", size=(12,1)), sg.Input(key="category", size=(25,1))],
        [sg.Text("Type", size=(12,1)), sg.Combo(["income", "expense"], key="type", size=(23,1))],
        [sg.Text("Description", size=(12,1)), sg.Input(key="description", size=(25,1))]
    ], expand_x=True)],

    [sg.Push(),
     sg.Button("➕ Add", key="add", size=(10,1)),
     sg.Button("📊 Summary", key="summary", size=(10,1)),
     sg.Button("🔍 Filter", key="filter", size=(10,1)),
     sg.Push()],

    [sg.Table(
        values=format_data(transactions),
        headings=["Date", "Type", "Amount", "Category", "Description"],
        key="table",
        expand_x=True,
        expand_y=True,
        row_height=25,
        alternating_row_color="#1f2c3a",
        justification="center"
    )],

    [sg.Push(), sg.Button("💾 Save & Exit", key="exit", size=(15,1))]
]

# ✅ IMPORTANT FIX: finalize=True
window = sg.Window("Finance Tracker", layout, resizable=True, size=(700, 500), finalize=True)

# ✅ Now safe to update UI
update_balance()

while True:
    event, values = window.read()

    if event == sg.WINDOW_CLOSED or event == "exit":
        save_data(transactions)
        break

    if event == "add":
        try:
            amount = float(values["amount"])
            category = values["category"]
            desc = values["description"]

            if values["type"] == "income":
                t_type = TransactionTypes.income
            else:
                t_type = TransactionTypes.expense

            add_transaction(transactions, amount, category, t_type, desc)

            # Update UI
            window["table"].update(values=format_data(transactions))
            update_balance()

            # Clear inputs
            window["amount"].update("")
            window["category"].update("")
            window["description"].update("")

            sg.popup("Transaction Added ✅")

        except:
            sg.popup("Invalid input!")

    elif event == "summary":
        get_summary(transactions)

    elif event == "filter":
        filtered = filter_by_category(transactions, values["category"])
        window["table"].update(values=format_data(filtered))

window.close()