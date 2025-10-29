import calendar
from datetime import datetime

# Prompt user for input
year_input = input("Enter year (e.g., 2025): ")
month_input = input("Enter month (name or number, e.g., 'March' or '3'): ")

# Convert and validate year
try:
    year = int(year_input)
except ValueError:
    print("Invalid year. Please enter a valid number (e.g., 2025).")
    exit()

# Convert month input to month number
month_input = month_input.strip().capitalize()
month_number = None

# Try to interpret month input
if month_input.isdigit():
    month_number = int(month_input)
elif month_input in list(calendar.month_name):
    month_number = list(calendar.month_name).index(month_input)

# Validate month
if not month_number or month_number < 1 or month_number > 12:
    print("Invalid month. Please enter a valid month name or number (1–12).")
    exit()

# Get number of days in that month
_, num_days = calendar.monthrange(year, month_number)

# Print all days with their names
print(f"\nDays in {calendar.month_name[month_number]} {year}:")
for day in range(1, num_days + 1):
    date_obj = datetime(year, month_number, day)
    print(date_obj.strftime("%A, %d %B %Y"))
