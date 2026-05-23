import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict

def filter_by_month_range(transactions, start_month, end_month):
    # months format YYYY-MM
    filtered = []
    for t in transactions:
        t_month = t['date'][:7]
        if start_month <= t_month <= end_month:
            filtered.append(t)
    return filtered

def filter_by_date_range(transactions, start_date, end_date):
    # date format YYYY-MM-DD
    filtered = []
    for t in transactions:
        if start_date <= t['date'] <= end_date:
            filtered.append(t)
    return filtered

def plot_monthly_overall_sales(transactions, start_month, end_month):
    filtered_data = filter_by_month_range(transactions, start_month, end_month)
    if not filtered_data:
        print("No data available for this period.")
        return

    monthly_sales = defaultdict(float)
    monthly_counts = defaultdict(int)

    for t in filtered_data:
        month = t['date'][:7]
        monthly_sales[month] += float(t['payment'])
        monthly_counts[month] += 1

    months = sorted(monthly_sales.keys())
    sales_values = [monthly_sales[m] for m in months]
    sales_counts = [monthly_counts[m] for m in months]

    fig, ax1 = plt.subplots()

    ax1.set_xlabel('Month')
    ax1.set_ylabel('Total Sales Value ($)', color='tab:blue')
    line1 = ax1.plot(months, sales_values, color='tab:blue', marker='o', label='Sales Value')
    ax1.tick_params(axis='y', labelcolor='tab:blue')

    ax2 = ax1.twinx()  
    ax2.set_ylabel('Number of Sales', color='tab:red')  
    line2 = ax2.plot(months, sales_counts, color='tab:red', marker='x', label='Sales Count', linestyle='dashed')
    ax2.tick_params(axis='y', labelcolor='tab:red')

    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc='upper left')

    plt.title('Monthly Sales Value and Number of Sales')
    plt.grid(True, alpha=0.3)
    plt.show()

def plot_product_monthly_sales(transactions, product_id, start_month, end_month, product_name):
    filtered_data = [t for t in filter_by_month_range(transactions, start_month, end_month) if t['grocery_id'] == product_id]
    if not filtered_data:
        print("No data available for this product in the given period.")
        return

    monthly_sales = defaultdict(float)
    monthly_counts = defaultdict(int)

    for t in filtered_data:
        month = t['date'][:7]
        monthly_sales[month] += float(t['payment'])
        monthly_counts[month] += 1

    months = sorted(monthly_sales.keys())
    sales_values = [monthly_sales[m] for m in months]
    sales_counts = [monthly_counts[m] for m in months]

    fig, ax1 = plt.subplots()

    ax1.set_xlabel('Month')
    ax1.set_ylabel('Total Sales Value ($)', color='tab:green')
    line1 = ax1.plot(months, sales_values, color='tab:green', marker='s', label='Sales Value')
    ax1.tick_params(axis='y', labelcolor='tab:green')

    ax2 = ax1.twinx()  
    ax2.set_ylabel('Number of Sales', color='tab:orange')  
    line2 = ax2.plot(months, sales_counts, color='tab:orange', marker='^', label='Sales Count', linestyle='dotted')
    ax2.tick_params(axis='y', labelcolor='tab:orange')

    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc='upper left')

    plt.title(f'Monthly Sales Performance: {product_name} ({product_id})')
    plt.grid(True, alpha=0.3)
    plt.show()

def plot_total_sales_bar(transactions, groceries, start_date, end_date):
    filtered_data = filter_by_date_range(transactions, start_date, end_date)
    if not filtered_data:
        print("No data available for this period.")
        return

    product_sales = defaultdict(float)
    for t in filtered_data:
        product_sales[t['grocery_id']] += float(t['payment'])

    # Sort in descending order
    sorted_sales = sorted(product_sales.items(), key=lambda x: x[1], reverse=True)
    
    product_names = [groceries.get(item[0], {}).get('grocery_name', item[0]) for item in sorted_sales]
    sales_values = [item[1] for item in sorted_sales]

    y_pos = np.arange(len(product_names))
    
    plt.figure(figsize=(10, 6))
    plt.bar(y_pos, sales_values, align='center', alpha=0.7, color='purple')
    plt.xticks(y_pos, product_names, rotation=45, ha="right")
    plt.ylabel('Total Sales Value ($)')
    plt.title(f'Total Sales Value per Product\n({start_date} to {end_date})')
    plt.tight_layout()
    plt.show()

def plot_top_products_pie(transactions, groceries, start_date, end_date):
    filtered_data = filter_by_date_range(transactions, start_date, end_date)
    if not filtered_data:
        print("No data available for this period.")
        return

    product_sales = defaultdict(float)
    total_sales = 0.0
    for t in filtered_data:
        val = float(t['payment'])
        product_sales[t['grocery_id']] += val
        total_sales += val

    sorted_sales = sorted(product_sales.items(), key=lambda x: x[1], reverse=True)
    
    labels = []
    sizes = []
    
    # Top 5 products
    top_5 = sorted_sales[:5]
    for item in top_5:
        labels.append(groceries.get(item[0], {}).get('grocery_name', item[0]))
        sizes.append(item[1])
        
    # Remaining products
    if len(sorted_sales) > 5:
        remaining_sales = sum([item[1] for item in sorted_sales[5:]])
        labels.append('Remaining Products')
        sizes.append(remaining_sales)

    plt.figure(figsize=(8, 8))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
    plt.title(f'Top 5 Products Contribution\n({start_date} to {end_date})')
    
    # Adding a caption at the bottom
    plt.figtext(0.5, 0.01, f"Total Sales Value: ${total_sales:.2f}", ha="center", fontsize=12, bbox={"facecolor":"orange", "alpha":0.2, "pad":5})
    plt.show()