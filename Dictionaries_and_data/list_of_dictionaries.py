# Challenge: Food Truck Directory
# 1. Loop over the list of food trucks and print a directory containing each food truck's name and cuisine. 
# 2. If the truck has a vegan option, add an additional line that says " - vegan options available" 

# Expected output:
# Nifty Kimchi (Korean) - vegan options available
# Robo Taco (Mexican)
# Da Spot Grill (Hawaiian) - vegan options available

food_trucks = [
    {
        "name": "Nifty Kimchi",
        "cuisine": "Korean",
        "has_vegan_option": True,
    },
    {
        "name": "Robo Taco",
        "cuisine": "Mexican",
        "has_vegan_option": False,
    },
    {
        "name": "Da Spot Grill",
        "cuisine": "Hawaiian",
        "has_vegan_option": True,
    },
]

for food in food_trucks:
    if food["has_vegan_option"]:
        print(f"{food['name']} ({food['cuisine']}) - vegan options available")
    else:
        print(f"{food['name']} ({food['cuisine']})")