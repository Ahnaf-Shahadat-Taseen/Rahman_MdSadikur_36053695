def search_by_date(transactions, date_str):
    results = [t for t in transactions if t['date'] == date_str]
    return results

def search_by_product_name(transactions, groceries, name_query):
    # Case-insensitive partial match er jonno lower() use kora hoyeche
    query = name_query.lower()
    matched_ids = [g_id for g_id, g_data in groceries.items() if query in g_data['grocery_name'].lower()]
    
    results = [t for t in transactions if t['grocery_id'] in matched_ids]
    return results

def search_by_name_and_date(transactions, groceries, name_query, start_date, end_date):
    query = name_query.lower()
    matched_ids = [g_id for g_id, g_data in groceries.items() if query in g_data['grocery_name'].lower()]
    
    results = []
    for t in transactions:
        if t['grocery_id'] in matched_ids and (start_date <= t['date'] <= end_date):
            results.append(t)
    return results

def update_grocery(groceries, g_id, price_input, stock_input):
    if g_id not in groceries:
        return False
    
    if price_input:
        groceries[g_id]['price'] = f"{float(price_input):.2f}"
    if stock_input:
        groceries[g_id]['stock'] = str(int(stock_input))
    return True