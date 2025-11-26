import pandas as pd
import mysql.connector
import os
from datetime import datetime, timedelta

# Function to get last week's Monday and Sunday
def get_last_week_dates():
    today = datetime.today()
    # Find last Sunday
    last_sunday = today - timedelta(days=today.weekday() + 1)  # Sunday of previous week
    last_monday = last_sunday - timedelta(days=6)  # Monday of previous week
    # Format dates
    start_date_str = last_monday.strftime('%Y-%m-%d')
    end_date_str = last_sunday.strftime('%Y-%m-%d')
    # Abbreviated format for filename
    start_date_abbr = last_monday.strftime('%d%b')
    end_date_abbr = last_sunday.strftime('%d%b')
    return start_date_str, end_date_str, start_date_abbr, end_date_abbr

# Get date ranges
start_date, end_date, start_abbr, end_abbr = get_last_week_dates()

# CSV path
csv_path = rf"C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\Backup\backup_{start_abbr}_to_{end_abbr}.csv"

# Delete existing file if it exists
if os.path.exists(csv_path):
    os.remove(csv_path)

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="testdb"
)
cursor = conn.cursor()

# Query records from tbl_meal_allocations for the previous week
query = f"""
SELECT employee_id, employee_name, date, meal_type, pay_category, status, created_at, created_by
FROM tbl_meal_allocations
WHERE STR_TO_DATE(date, '%Y-%m-%d') BETWEEN '{start_date}' AND '{end_date}';
"""
cursor.execute(query)

# Fetch data and columns
rows = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]

# Convert to DataFrame
df = pd.DataFrame(rows, columns=columns)

# Save CSV
df.to_csv(csv_path, index=False)

# Close connection
cursor.close()
conn.close()

print(f"CSV file created successfully at: {csv_path}")
