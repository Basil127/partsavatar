# Task: List Comprehension & Filtering
# Instructions: Complete the function to return only even IDs 
# greater than 100, sorted in descending order.

def filter_orders(order_ids):
    orders_over_100 = [order for order in order_ids if order > 100 and order % 2 == 0]
    orders_over_100.sort(reverse=True)
    return orders_over_100

# Test Case
test_data = [10, 105, 120, 44, 202, 300, 75, 110]
# Expected Output: [300, 202, 120, 110]
print(filter_orders(test_data))