import sqlite3

def get_popular_skus():
    conn = sqlite3.connect('parts_avatar.db')
    cursor = conn.cursor()
    
    # Task: Return SKUs where the SUM of quantity across all orders is > 1.
    query = """
    SELECT sku
    FROM Order_Items
    GROUP BY sku
    HAVING SUM(quantity) > 1
    """
    
    cursor.execute(query)
    results = cursor.fetchall()
    print(results)
    return results

get_popular_skus()

# [('BRK-99',), ('WIPER-22',)]