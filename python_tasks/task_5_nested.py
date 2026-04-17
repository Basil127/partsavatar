# Task: Deep Dictionary Navigation
# Instructions: Extract 'year'. If any key is missing, return "Unknown".

def get_vehicle_year(data):
    vehicle_specs = data.get('specs', {})
    model_info = vehicle_specs.get('model_info', {})
    year = model_info.get('year', None)
    return year or "Unknown"

# Test Case
vehicle = {'specs': {'model_info': {'year': 2024}}}
# Expected: 2024
print(get_vehicle_year(vehicle))
vehicle = {'specs': {'model_info': {'yer': 2024}}}
# Expected: 2024
print(get_vehicle_year(vehicle))
print(get_vehicle_year({}))