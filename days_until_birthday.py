# filename: days_lived.py
from datetime import date, datetime

# Step 1: Ask user for their date of birth
dob_str = input("Enter your date of birth (YYYY-MM-DD): ")

# Step 2: Convert string to date object
dob = datetime.strptime(dob_str, "%Y-%m-%d").date()

# Step 3: Get today's date
today = date.today()

# Step 4: Calculate difference
days_lived = (today - dob).days

print(f"You have lived {days_lived} days till today ({today}).")
