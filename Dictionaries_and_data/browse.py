# Challenge: Create a Shared Module
# - Create a new file `parkfinder.py` to hold shared functions. 
# - Move `load_parks()`, `format_detail()`, and `show_results()` to `parkfinder.py`.
# - Import load_parks() and show_results() from parkfinder into search.py and browse.py.
# - Run both tools. search.py should work as normal and browse.py should print "No parks found" with no crashes.

# Syntax hint: `from <module> import <comma-separated list of function names>`

# Expected output:
# $ python search.py canyon
# 3 park(s) found:
# Bryce Canyon - Utah ($35)
# Canyonlands - Utah ($30)
# Grand Canyon - Arizona ($35)
#
# $ python browse.py utah
# No parks found.

import sys
from parkfinder import format_detail, show_results, load_parks

def filter_by_state(parks, state):
    ...

if len(sys.argv) < 2:
    print("Usage: python browse.py <state>")
    sys.exit()

state = sys.argv[1]

parks = load_parks()
matches = filter_by_state(parks, state)
show_results(matches, False)