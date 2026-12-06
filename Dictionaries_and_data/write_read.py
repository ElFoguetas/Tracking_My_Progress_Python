# Food Truck Challenge!
# 1. Import the json module. Open food_trucks.json and load the file.
# 2. Every truck now accepts credit cards. To each truck, programmatically add an accepts_credit_cards key set to True.
# 3. Save food_trucks back to food_trucks.json, indented by 4.
# 4. Load food_trucks.json again and print the first truck to confirm the new key was saved.

# Expected output:
# {'name': 'Nifty Kimchi', 'cuisine': 'Korean', 'rating': 4.6, 'price_range': '$$', 'has_vegan_option': True, 'accepts_credit_cards': True}

import json

with open("food_truck.json", "r") as file:
    food_trucks = json.load(file)
    
for credit_card in food_trucks:
        credit_card["accepts_credit_cards"] = True

with open("food_truck.json", "w") as file:
    json.dump(food_trucks, file, indent=4)
    
with open("food_truck.json", "r") as file:
    updated_food_trucks = json.load(file)
    
print(updated_food_trucks[0])