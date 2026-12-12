# Challenge: Staff Schedule

# A store manager wants this week's shifts in a text file they can print and
# post in the break room. Write the program that writes and saves the text file.

# 1. Open schedule.txt for writing and write the heading "This Week's Shifts".
# 2. Loop over shifts and write one line for each shift, with the day, the
#    employee's name, and their start and end times.
# 3. After the file is written, print how many shifts were saved.

# Expected output:
# Wrote 4 shifts to schedule.txt

# Expected contents of schedule.txt:
# This Week's Shifts
# Monday: Maya, 9am-5pm
# Tuesday: Sam, 12pm-8pm
# Wednesday: Leo, 9am-5pm
# Thursday: Ava, 12pm-8pm

shifts = [
    {"day": "Monday", "name": "Maya", "start": "9am", "end": "5pm"},
    {"day": "Tuesday", "name": "Sam", "start": "12pm", "end": "8pm"},
    {"day": "Wednesday", "name": "Leo", "start": "9am", "end": "5pm"},
    {"day": "Thursday", "name": "Ava", "start": "12pm", "end": "8pm"},
]

with open("schedule.txt", "w") as file:
    file.write("This Week's Shifts\n")
    
    for shift in shifts:
        file.write(f"{shift["day"]}: {shift["name"]}, {shift["start"]}-{shift["end"]}\n")
        
print(f"Wrote {len(shifts)} shifts to schedule.txt")