import csv

def load_users(filename="users.csv"):
    users = {}
    try:
        with open(filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                users[row['username']] = row
    except FileNotFoundError:
        print(f"Error: Could not find {filename}")
    return users

def load_groceries(filename):
    groceries = {}
    try:
        with open(filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                groceries[row['grocery_id']] = row
    except FileNotFoundError:
        print(f"Error: Could not find {filename}")
    return groceries

def load_transactions(filename):
    transactions = []
    try:
        with open(filename, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                transactions.append(row)
    except FileNotFoundError:
        print(f"Error: Could not find {filename}")
    return transactions

def save_groceries(filename, groceries):
    with open(filename, mode='w', newline='') as file:
        fieldnames = ['grocery_id', 'grocery_name', 'price', 'stock']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for g_id, data in groceries.items():
            writer.writerow(data)

def save_transactions(filename, transactions):
    with open(filename, mode='w', newline='') as file:
        fieldnames = ['date', 'time', 'grocery_id', 'quantity', 'payment']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for t in transactions:
            writer.writerow(t)