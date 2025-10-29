import calendar

def get_month_number(month_input):
    """Convert month name or number to integer (1–12)."""
    months = {month.lower(): index for index, month in enumerate(calendar.month_name) if month}
    
    # Check if the input is a number
    if month_input.isdigit():
        month_num = int(month_input)
        if 1 <= month_num <= 12:
            return month_num
        else:
            raise ValueError("Month number must be between 1 and 12.")
    
    # Check if it's a valid month name
    month_input = month_input.strip().lower()
    if month_input in months:
        return months[month_input]
    
    raise ValueError("Invalid month input. Please enter a valid month name or number.")


def print_calendar_range(year, start_month, end_month):
    """Print calendar from start_month to end_month for a given year."""
    if start_month > end_month:
        raise ValueError("Start month cannot be after end month.")
    
    cal = calendar.TextCalendar()
    for month in range(start_month, end_month + 1):
        print(cal.formatmonth(year, month))
        print("-" * 40)


# --- Main Program ---
try:
    year = int(input("Enter year (e.g., 2025): "))
    start_input = input("Enter start month (name or number): ")
    end_input = input("Enter end month (name or number): ")

    start_month = get_month_number(start_input)
    end_month = get_month_number(end_input)

    print(f"\n📅 Calendar for {year} from month {start_month} to {end_month}:\n")
    print_calendar_range(year, start_month, end_month)

except ValueError as e:
    print(f"Error: {e}")
