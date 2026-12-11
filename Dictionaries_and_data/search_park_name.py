# Challenge: Search Parks by Name

# Add the ability to search parks by name. A user should be able to pass a search parameter as a command line argument and get back all parks whose names match the search. For now, search.py should print the list of matching parks dictionaries. We'll format the results later. 

# Expected output:
# $ python search.py anyon
# [{'name': 'Bryce Canyon', ...}, {'name': 'Canyonlands', ...}, {'name': 'Grand Canyon', ...}]

# Expected output with no search text:
# $ python search.py
# Usage: python search.py <search term>

import json
import sys
# import sys so search.py can read command-line arguments

def load_parks():
  with open("parks.json", "r") as file:
    return json.load(file)

if len(sys.argv) < 2: 
    print("Usage: python search.py <search term>")
    sys.exit()

# Write find_match
def find_matches(parks, search):
  # Create a new, empty list to hold matches. 
  # Loop through parks and check if the search term appears in the park dictionary's name. Make sure the comparison is case insensitive. Append matches to the new list. 
  # When the loop is done, return the new list. 
  # See hints.md if you need help!
  
  name_parks = []
  for name in parks:
      print(name)
      if search.lower().strip() in name["name"].strip().lower():
          name_parks.append(name)
  return name_parks  
      

# Write a guard that makes sure at least two command line arguments have been passed in. If less than two have been passed in, print a usage statement and exit the program. 

# Now that you've checked to make sure a search term exists, save the search term to a variable.


parks = load_parks()
found_parks = find_matches(parks, sys.argv[1])
# Replace this print statement with a call to find_matches(parks, search). Save the results to a variable, and print the results to make sure your filter is working. 
print(found_parks)