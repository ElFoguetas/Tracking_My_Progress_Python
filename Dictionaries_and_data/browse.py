# Challenge: Save Results to a File

# 1. Import the format_detail function from parkfinder.
# 2. At the bottom of the file, you'll want to make sure that the matches list has matches. If there are matches, print them to a file called results.txt. 
#    - open results.txt for writing 
#    - loop through the matches. for each match: 
#       - format with format_detail()
#       - write to results.txt
#       - use a newline to visually seperate each match in the file
#    - when the loop is finished, print a confirmation message to the terminal: 
#      "Wrote <number> park(s) to results.txt"

# Expected contents of results.txt:
# Arches National Park
#     Description: Desert park outside Moab, with over 2,000 sandstone arches.
#     State(s): Utah
#     Entrance fee: $30
#     Best seasons: spring, fall
#     Activities: hiking, climbing, stargazing, scenic driving
#
# Canyonlands National Park
#   Description: ...

# See hints.md if you get stuck!

import sys
from parkfinder import load_parks, show_results, format_detail

def filter_by_state(parks, state):
    matches = []
    for park in parks: 
        for park_state in park["states"]: 
            if park_state.lower() == state.lower(): 
                matches.append(park)
    return matches

def filter_by_activity(parks, activity):
    matches = []
    for park in parks:
        if activity.lower() in park["activities"]:
            matches.append(park)
    return matches

if len(sys.argv) < 2:
    print("Usage: python browse.py <state> [activity]") 
    sys.exit()

state = sys.argv[1]

parks = load_parks()
matches = filter_by_state(parks, state)

if len(sys.argv) > 2: 
    activity = sys.argv[2]
    matches = filter_by_activity(matches, activity)

show_results(matches, False)

if len(matches) > 1:
    with open("results.txt", "w") as file:
        for match in matches:
            file.write(f"{format_detail(match)}\n\n")
            
    print(f"Wrote {len(matches)} park(s) to results.txt")
            