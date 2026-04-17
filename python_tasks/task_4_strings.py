# Task: String Formatting
# Goal: Transform a raw SKU into a readable title.

def format_sku(sku_string):
    """
    Instructions: Convert 'engine-oil-10w30' to 'Engine Oil 10w30'.
    """
    sku_no_dash = sku_string.split('-')
    title_list = [word.capitalize() for word in sku_no_dash]
    title = ' '.join(title_list)
    return title

# Test: format_sku("brake-pads-ceramic") -> "Brake Pads Ceramic"
print(format_sku("brake-pads-ceramic"))
print(format_sku("engine-oil-10w30"))

