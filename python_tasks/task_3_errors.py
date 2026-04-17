# Task: Error Handling & Resilience
# Goal: Calculate a discount safely.

def calculate_discount(price, discount_percent):
    """
    Instructions: Handle cases where discount_percent is 0 
    or if inputs are strings/None. Return 0 for invalid inputs.
    """
    if not discount_percent:
        return 0
    try:
        discount_converted = float(discount_percent)
    except (ValueError, TypeError) as e:
        return 0
    return price * discount_converted / 100
        
    

# Test Case
print(calculate_discount(100, "10")) # Should return 0 or handle conversion
print(calculate_discount(100, 0))    # Should return 0