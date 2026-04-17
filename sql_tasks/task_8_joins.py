import sqlite3

def get_customer_spend():
    conn = sqlite3.connect('parts_avatar.db')
    cursor = conn.cursor()
    
    # Task: Join Customers, Orders, and Order_Items to calculate 
    # total spend (price * quantity) per Customer Name.
    query = """
    SELECT name, SUM(price * quantity) as total_spend
    FROM
        Customers NATURAL JOIN Orders
        NATURAL JOIN Order_Items
    GROUP BY
        customer_id
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    print(results)
    return results

get_customer_spend()

# 