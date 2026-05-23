import csv
import sys
import datetime

# --- Data Loading Functions ---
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

# --- Data Saving Functions ---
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

# --- Main Program Logic ---
def main():
    # Check for correct command line arguments
    if len(sys.argv) != 3:
        print("Usage: python grocery_system.py <transactions.csv> <groceries.csv>")
        return

    transaction_file = sys.argv[1]
    grocery_file = sys.argv[2]

    # Load data into memory
    users = load_users()
    groceries = load_groceries(grocery_file)
    transactions = load_transactions(transaction_file)

    # Authentication
    print("=== Welcome to the Grocery Store System ===")
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username]['password'] == password:
        user_role = users[username]['role']
        print(f"\nLogin successful! Welcome {username} ({user_role}).")
    else:
        print("Invalid username or password. Exiting.")
        return

    # Menu Loop
    while True:
        print("\n--- Main Menu ---")
        print("1. Enter a sales transaction")
        if user_role == 'manager':
            print("2. Enter a new grocery product")
        print("3. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            print("\n-- Available Groceries --")
            for g_id, g_data in groceries.items():
                print(f"ID: {g_id} | Name: {g_data['grocery_name']} | Price: ${g_data['price']} | Stock: {g_data['stock']}")
            
            g_id = input("\nEnter Grocery ID: ").strip()
            if g_id in groceries:
                try:
                    qty = int(input("Enter quantity sold: "))
                    stock_available = int(groceries[g_id]['stock'])
                    
                    if qty > stock_available:
                        print("Error: Not enough stock!")
                    else:
                        # Process transaction
                        price = float(groceries[g_id]['price'])
                        payment = qty * price
                        now = datetime.datetime.now()
                        
                        transactions.append({
                            'date': now.strftime("%Y-%m-%d"),
                            'time': now.strftime("%H:%M:%S"),
                            'grocery_id': g_id,
                            'quantity': qty,
                            'payment': f"{payment:.2f}"
                        })
                        
                        # Update stock in memory
                        groceries[g_id]['stock'] = str(stock_available - qty)
                        print(f"Transaction successful! Total payment: ${payment:.2f}")
                except ValueError:
                    print("Invalid quantity entered.")
            else:
                print("Grocery ID not found.")

        elif choice == '2' and user_role == 'manager':
            print("\n-- Add New Grocery Product --")
            new_id = f"G{len(groceries) + 1:03d}" # Auto-generate ID like G004
            name = input("Enter grocery name: ")
            try:
                price = float(input("Enter price: "))
                stock = int(input("Enter initial stock: "))
                
                groceries[new_id] = {
                    'grocery_id': new_id,
                    'grocery_name': name,
                    'price': f"{price:.2f}",
                    'stock': str(stock)
                }
                print(f"Product added successfully with ID: {new_id}")
            except ValueError:
                print("Invalid price or stock entered.")

        elif choice == '3':
            print("\nSaving data and logging out...")
            save_groceries(grocery_file, groceries)
            save_transactions(transaction_file, transactions)
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()