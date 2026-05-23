import sys
import datetime
import data_handler
import store_operations
import analytics

def display_transaction_results(results, groceries):
    if not results:
        print("No transaction records found.")
        return
    print("\n--- Search Results ---")
    for t in results:
        g_name = groceries.get(t['grocery_id'], {}).get('grocery_name', 'Unknown')
        print(f"Date: {t['date']} | Time: {t['time']} | Product: {g_name} ({t['grocery_id']}) | Qty: {t['quantity']} | Paid: ${t['payment']}")

def main():
    if len(sys.argv) != 3:
        print("Usage: python main_system.py <transactions.csv> <groceries.csv>")
        return

    transaction_file = sys.argv[1]
    grocery_file = sys.argv[2]

    # Load resources
    users = data_handler.load_users()
    groceries = data_handler.load_groceries(grocery_file)
    transactions = data_handler.load_transactions(transaction_file)

    print("=== Welcome to the Advanced Grocery Store System (with Analytics) ===")
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username]['password'] == password:
        user_role = users[username]['role']
        print(f"\nLogin successful! Welcome {username} ({user_role}).")
    else:
        print("Invalid credentials. Exiting.")
        return

    while True:
        print("\n--- Main Menu ---")
        print("1. Enter a sales transaction")
        print("2. Search transactions by date")
        print("3. Search transactions by grocery name")
        print("4. Search transactions by name and date range")
        
        if user_role == 'manager':
            print("5. Enter a new grocery product")
            print("6. Change details of an existing grocery product")
            
        print("\n--- Analytics & Reporting ---")
        print("7. Display monthly overall sales (Line Graph)")
        print("8. Display monthly sales for a specific product (Line Graph)")
        print("9. Display total sales per product (Bar Chart)")
        print("10. Display Top 5 products contribution (Pie Chart)")
        print("\n11. Logout & Save")

        choice = input("Enter choice: ")

        if choice == '1':
            print("\n-- Product Mapping --")
            for g_id, g_data in groceries.items():
                print(f"ID: {g_id} -> {g_data['grocery_name']} (${g_data['price']}) [Stock: {g_data['stock']}]")
            
            g_id = input("\nEnter Grocery ID: ").strip()
            if g_id in groceries:
                try:
                    qty = int(input("Enter quantity: "))
                    stock_avail = int(groceries[g_id]['stock'])
                    if qty > stock_avail:
                        print("Error: Insufficient stock!")
                    else:
                        payment = qty * float(groceries[g_id]['price'])
                        now = datetime.datetime.now()
                        transactions.append({
                            'date': now.strftime("%Y-%m-%d"),
                            'time': now.strftime("%H:%M:%S"),
                            'grocery_id': g_id,
                            'quantity': qty,
                            'payment': f"{payment:.2f}"
                        })
                        groceries[g_id]['stock'] = str(stock_avail - qty)
                        print(f"Transaction recorded! Total: ${payment:.2f}")
                except ValueError:
                    print("Invalid input.")
            else:
                print("ID not found.")

        elif choice == '2':
            date_input = input("Enter date (YYYY-MM-DD): ").strip()
            res = store_operations.search_by_date(transactions, date_input)
            display_transaction_results(res, groceries)

        elif choice == '3':
            name_input = input("Enter grocery product name (partial allowed): ").strip()
            res = store_operations.search_by_product_name(transactions, groceries, name_input)
            display_transaction_results(res, groceries)

        elif choice == '4':
            name_input = input("Enter grocery product name: ").strip()
            start_d = input("Enter start date (YYYY-MM-DD): ").strip()
            end_d = input("Enter end date (YYYY-MM-DD): ").strip()
            res = store_operations.search_by_name_and_date(transactions, groceries, name_input, start_d, end_d)
            display_transaction_results(res, groceries)

        elif choice == '5' and user_role == 'manager':
            new_id = f"G{len(groceries) + 1:03d}"
            name = input("Product Name: ")
            try:
                price = input("Price: ")
                stock = input("Stock: ")
                groceries[new_id] = {'grocery_id': new_id, 'grocery_name': name, 'price': f"{float(price):.2f}", 'stock': str(int(stock))}
                print(f"Added with ID: {new_id}")
            except ValueError:
                print("Invalid data layout.")

        elif choice == '6' and user_role == 'manager':
            print("\n-- Product Mapping --")
            for g_id, g_data in groceries.items():
                print(f"ID: {g_id} -> {g_data['grocery_name']}")
            
            target_id = input("\nEnter Grocery ID to update: ").strip()
            p_input = input("Enter new price (Leave blank to keep current): ").strip()
            s_input = input("Enter new stock level (Leave blank to keep current): ").strip()
            
            if store_operations.update_grocery(groceries, target_id, p_input, s_input):
                print("Product updated successfully in memory.")
            else:
                print("Grocery ID not found.")

        elif choice == '7':
            print("\n--- Monthly Overall Sales ---")
            start_m = input("Enter start month (YYYY-MM): ").strip()
            end_m = input("Enter end month (YYYY-MM): ").strip()
            analytics.plot_monthly_overall_sales(transactions, start_m, end_m)

        elif choice == '8':
            print("\n--- Monthly Product Sales ---")
            print("-- Product Mapping --")
            for g_id, g_data in groceries.items():
                print(f"ID: {g_id} -> {g_data['grocery_name']}")
            target_id = input("\nEnter Grocery ID: ").strip()
            
            if target_id in groceries:
                start_m = input("Enter start month (YYYY-MM): ").strip()
                end_m = input("Enter end month (YYYY-MM): ").strip()
                g_name = groceries[target_id]['grocery_name']
                analytics.plot_product_monthly_sales(transactions, target_id, start_m, end_m, g_name)
            else:
                print("Grocery ID not found.")

        elif choice == '9':
            print("\n--- Total Sales per Product ---")
            start_d = input("Enter start date (YYYY-MM-DD): ").strip()
            end_d = input("Enter end date (YYYY-MM-DD): ").strip()
            analytics.plot_total_sales_bar(transactions, groceries, start_d, end_d)

        elif choice == '10':
            print("\n--- Top 5 Products Contribution ---")
            start_d = input("Enter start date (YYYY-MM-DD): ").strip()
            end_d = input("Enter end date (YYYY-MM-DD): ").strip()
            analytics.plot_top_products_pie(transactions, groceries, start_d, end_d)

        elif choice == '11':
            print("\nSaving configurations and logging out...")
            data_handler.save_groceries(grocery_file, groceries)
            data_handler.save_transactions(transaction_file, transactions)
            print("Done! Goodbye.")
            break
        else:
            print("Invalid choice configuration.")

if __name__ == "__main__":
    main()