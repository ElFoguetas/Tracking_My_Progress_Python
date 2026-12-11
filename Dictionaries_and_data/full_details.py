# Challenge: Add Park Details Mode

# 1. Make a `detail` Boolean variable. `detail` should be True if the user typed "detail" as a command line argument, and False if not. 
# 
# 2. Refactor the `show_results` function to include a detail mode, where: 
# - the function takes a second parameter called `detail` which is a Boolean. 
# - If detail is true, call format_detail on each matching park 
# - If detail is false, print the non-detailed results. 

# Expected output with no detail mode:
# $ python search.py yellow
# 1 park(s) found:
# Yellowstone - Wyoming, Montana, Idaho ($35)

# Expected output with detail mode:
# $ python search.py yellow detail
# 1 park(s) found:
#
# Yellowstone National Park
#     Description: The world's first national park. Sits atop a large volcanic system, known for its geysers and hot springs.
#     State(s): Wyoming, Montana, Idaho
#     Entrance fee: $35
#     Best seasons: summer, fall
#     Activities: wildlife watching, hiking, backpacking, scenic driving, fishing

import json
import sys

def load_parks():
  with open("parks.json", "r") as file:
    return json.load(file)

def find_matches(parks, search):
  matches = []
  for park in parks: 
    if search.lower() in park["name"].lower():
      matches.append(park)
  return matches

def format_detail(park):
    return f"""{park['full_name']}
    Description: {park['description']}
    State(s): {', '.join(park['states'])}
    Entrance fee: ${park['entrance_fee']}
    Best seasons: {', '.join(park['best_seasons'])}
    Activities: {', '.join(park['activities'])}"""

def show_results(matches, detail): # add detail parameter
  if not matches:
    print("No parks found.")
    return
  print(f"{len(matches)} park(s) found:")
  for park in matches: 
    # if detail is True, print park info using  the`format_detail` function
    # otherwise, print name/states/entrance fee
    if detail:
        states = ", ".join(park["states"])
        print(format_detail(park))
        print("")
    else:
        states = ", ".join(park["states"])
        print(f"{park['name']} - {states} (${park['entrance_fee']})")

if len(sys.argv) < 2: 
  print("Usage: python search.py <search term>")
  sys.exit()

search = sys.argv[1]
# set detail boolean: True if the sys.argv list contains "detail"
detail = "detail" in sys.argv

parks = load_parks()

matches = find_matches(parks, search)
show_results(matches, detail) # pass in `detail` boolean as an argument