# Challenge: Command Line Calculator
# Build a command-line application that takes two numbers as arguments and prints their sum.

# 1. Check that the correct number of arguments have been passed. If not, print
#    a usage message and exit the program.
# 2. Store the second and third arguments to variables.
#    sys.argv values are always strings, so you'll need to convert to integers. 
# 3. Print the sum. 

# Expected output:
# No numbers passed in:
# $ python add.py
# Usage: python add.py <number> <number>
#
# Only one number passed in:
# $ python add.py 5
# Usage: python add.py <number> <number>
#
# Both numbers passed in:
# $ python add.py 5 12
# 5 + 12 = 17

import sys

if len(sys.argv) < 2:
    print("Usage: python add.py <number> <number>")
    sys.exit()
elif len(sys.argv) < 3:
    print("Usage: python add.py <number> <number>")
    sys.exit()
else:
    first_number = int(sys.argv[1])
    second_number = int(sys.argv[2])
    print(f"{first_number} + {second_number} = {first_number + second_number}")