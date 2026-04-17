import sqlite3

def get_pending_customers():
    conn = sqlite3.connect('parts_avatar.db')
    cursor = conn.cursor()
    
    # Task: Select customer email and order_date where status is 'Pending'.
    query = """
    SELECT email, order_date
    FROM 
        Customers NATURAL JOIN Orders
    WHERE
        status = 'Pending'
    """
    
    cursor.execute(query)
    result = cursor.fetchall()
    print(result)
    return result

get_pending_customers()