import pandas as pd
import mysql.connector
import os
import time

# Folder containing new allocation CSV files
csv_folder = r"C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\NewAllocations"

# Ensure folder exists
if not os.path.exists(csv_folder):
    print("Folder does not exist:", csv_folder)
    exit()

# List all CSVs
csv_files = [f for f in os.listdir(csv_folder) if f.lower().endswith(".csv")]

if not csv_files:
    print("No CSV files found in NewAllocations folder.")
    exit()

print(f"Found {len(csv_files)} file(s). Processing...\n")

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="testdb"
)
cursor = conn.cursor()

for csv_file in csv_files:

    csv_path = os.path.join(csv_folder, csv_file)
    print(f"Processing file: {csv_path}")

    try:
        df = pd.read_csv(csv_path)

        required_cols = ["employee_id", "employee_name", "date", "meal_type", "pay_category"]
        if not all(col in df.columns for col in required_cols):
            print(f"ERROR: CSV {csv_file} missing required columns.")
            continue

        print(f"  Found {len(df)} allocation rows.")

        for index, row in df.iterrows():
            emp_id = str(row["employee_id"]).strip()
            emp_name = str(row["employee_name"]).strip()
            meal_date = str(row["date"]).strip()         # yyyy-mm-dd string
            meal_type = str(row["meal_type"]).strip()
            pay_category = str(row["pay_category"]).strip()

            # Check if allocation already exists
            check_query = """
                SELECT COUNT(*) FROM tbl_meal_allocations
                WHERE employee_id = %s AND date = %s AND meal_type = %s
            """
            cursor.execute(check_query, (emp_id, meal_date, meal_type))
            exists = cursor.fetchone()[0]

            if exists > 0:
                print(f"     - Allocation already exists for {emp_id} on {meal_date} ({meal_type})")
                continue

            # Insert new allocation
            insert_query = """
                INSERT INTO tbl_meal_allocations
                (employee_id, employee_name, date, meal_type, pay_category, status, created_at, created_by)
                VALUES (%s, %s, %s, %s, %s, 'Ordered', NOW(), 'System')
            """
            cursor.execute(insert_query, (emp_id, emp_name, meal_date, meal_type, pay_category))
            print(f"     + Created NEW allocation for {emp_id} on {meal_date} ({meal_type})")

        conn.commit()

        # Delete processed CSV
        print(f"  Deleting CSV file: {csv_path}")
        os.remove(csv_path)
        time.sleep(1)

    except Exception as e:
        print(f"ERROR processing file {csv_file}: {e}")

cursor.close()
conn.close()

print("\nAll CSV files processed, allocations created, and files deleted.")
