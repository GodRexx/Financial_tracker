file_name = "transactions.txt"

def save_data(transactions):
    with open(file_name, 'w') as f:
        for t in transactions:
            line = "|".join(map(str, t))
            f.write(line + "\n")


def load_data():
    transactions = []

    try:
        with open(file_name, 'r') as f:
            for line in f:
                parts = line.strip().split("|",4)

                if len(parts) == 5:
                    date, t_type, amount, category, desc = parts
                    transactions.append(
                        (date, t_type, float(amount), category, desc)
                    )
    except FileNotFoundError:
        pass

    return transactions