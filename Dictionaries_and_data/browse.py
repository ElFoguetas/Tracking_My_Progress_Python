import sys
from parkfinder import load_parks, show_results

def filter_by_state(parks, state):
    # make a new list to hold matches
    matches = [] 
    for park in parks:
            for park_state in park["states"]:
                if park_state.lower() == state.lower():
                    matches.append(park)
    return matches

# Challenge: Browse by Activity

# 1. Write filter_by_activity(parks, activity) that return parks that match the passed in 
#    activity. Browsing should be case-insensitive. Hint: activities are stored in lowercase, so only the passed in activity needs lowercasing (that means no nested loop necessary!)
# 2. Update the usage message so users knows they can optionally browse by activity. Square brackets tell the user the activity is optional.
# 3. Before calling show_results() at the bottom of the file, write an if
#    statement that checks whether sys.argv has more than 2 items. If it
#    does, that means the `activity` was passed in. If `activity` was passed in:
#    - Save sys.argv's third argument to a variable named activity.
#    - Call filter_by_activity() with matches from filer_by_state and activity, and save the
#      result to matches

# Expected output with a state and an activity:
# $ python browse.py utah climbing
# 4 park(s) found:
# Arches - Utah ($30)
# Canyonlands - Utah ($30)
# Capitol Reef - Utah ($20)
# Zion - Utah ($35)

# Expected output with a state only:
# $ python browse.py utah
# 5 park(s) found:
# Arches - Utah ($30)
# Bryce Canyon - Utah ($35)
# Canyonlands - Utah ($30)
# Capitol Reef - Utah ($20)
# Zion - Utah ($35)

# Expected output with an activity no park in the state offers:
# $ python browse.py utah snorkeling
# No parks found.

# Expected output with no arguments:
# $ python browse.py
# Usage: python browse.py <state> [activity]

# step 1: write filter_by_activity

def filter_by_activity(parks, activity):
     activity_list = []
     for park_activity in parks:
            if activity.lower() in park_activity["activities"]:
                activity_list.append(park_activity)
     return activity_list

if len(sys.argv) < 2:
    print("Usage: python browse.py <state> [activity]") # step 2: add [activity]
    sys.exit()

state = sys.argv[1]

parks = load_parks()
matches = filter_by_state(parks, state)
# step 3: if sys.argv length is more than 2, filter by activity trying to
if len(sys.argv) > 2:
     activity = sys.argv[2]
     matches = filter_by_activity(matches, activity)

show_results(matches, False)