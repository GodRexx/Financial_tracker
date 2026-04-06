from finance import add_transaction, get_summary, filter_by_category, TransactionTypes
from file_handler import load_data, save_data


def show_menu():
    print("\n1. Add transaction"
          "\n2. Get summary"
          "\n3. Filter by category"
          "\n4. Save & Exit")


def main():
    transactions = load_data()

    print("Welcome to Finance Tracker!")

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")

            t_type_input = input("Type (income/expense): ").lower()

            if t_type_input == "income":
                t_type = TransactionTypes.income
            elif t_type_input == "expense":
                t_type = TransactionTypes.expense
            else:
                print("Invalid type!")
                continue

            desc = input("Enter description (optional): ")

            add_transaction(transactions, amount, category, t_type, desc)

        elif choice == "2":
            get_summary(transactions)

        elif choice == "3":
            category = input("Enter category to filter: ")
            filter_by_category(transactions, category)

        elif choice == "4":
            save_data(transactions)
            print("Data saved. Exiting...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()