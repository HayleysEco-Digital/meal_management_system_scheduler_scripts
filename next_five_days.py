import pandas as pd
import mysql.connector
import os
import time
from datetime import datetime, timedelta

# Function to get today's date and next 5 days => i am altering this to maintain clear sharepoint capacity and powerapps
# requirements
def get_next_5_days_dates():
    today = datetime.today()
    end_date = today + timedelta(days=0)
    # Format dates
    start_date_str = today.strftime('%Y-%m-%d')
    end_date_str = end_date.strftime('%Y-%m-%d')
    # Abbreviated format for filename
    start_date_abbr = today.strftime('%d%b')
    end_date_abbr = end_date.strftime('%d%b')
    return start_date_str, end_date_str, start_date_abbr, end_date_abbr

# Get date ranges
start_date, end_date, start_abbr, end_abbr = get_next_5_days_dates()

# CSV Output Path
csv_path = r"C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\MealAllocations\next_five_days.csv"

# Ensure directory exists
output_dir = os.path.dirname(csv_path)
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Delete file if it exists
if os.path.exists(csv_path):
    try:
        os.remove(csv_path)
        print("Old CSV file deleted successfully.")
    except PermissionError:
        print("Error: Could not delete the existing CSV file. It may be open in another program.")
        exit()

    # Wait 20 seconds before creating again
    print("Waiting 20 seconds before creating new file...")
    time.sleep(20)

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="testdb"
)
cursor = conn.cursor()

# Query records from tbl_meal_allocations for the next 5 days
query = f"""
SELECT id, employee_id, employee_name, date, meal_type, pay_category, status, created_at, created_by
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
