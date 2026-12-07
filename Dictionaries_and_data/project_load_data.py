# Challenge: Load the Park Data

# 1. Import the json module
# 2. Create a load_parks() function. Inside it, open parks.json for reading. The function should return the result of json.load() rather than save it to a variable. 
# 3. Call load_parks() and store the return value in a variable named parks.
# 4. Print how many parks loaded. Hint: Check the length of the `parks` array. 

# Expected output:
# Loaded 57 parks

import json

def load_parks(file_name):
    with open(file_name, "r") as file:
        return json.load(file)
    
parks = load_parks("parks.json")
print(f"Loaded {len(parks)} parks")