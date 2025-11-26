import pandas as pd
import mysql.connector
import os
import time

# Directory containing deleted allocation CSV files
csv_folder = r"C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\DeletedAllocations"

# Ensure folder exists
if not os.path.exists(csv_folder):
    print("Folder does not exist:", csv_folder)
    exit()

# List all CSV files in the folder
csv_files = [f for f in os.listdir(csv_folder) if f.lower().endswith(".csv")]

if not csv_files:
    print("No CSV files found in DeletedAllocations folder.")
    exit()

print(f"Found {len(csv_files)} file(s). Processing...\n")

# Connect to MySQL once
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
        # Read the CSV
        df = pd.read_csv(csv_path)

        if "tbl_meal_allocations_id" not in df.columns:
            print(f"ERROR: CSV {csv_file} does not contain tbl_meal_allocations_id column.")
            continue

        # Extract IDs to delete
        ids_to_delete = df["tbl_meal_allocations_id"].dropna().astype(int).tolist()

        print(f"  Found {len(ids_to_delete)} IDs to delete.")

        # Delete matching records
        for record_id in ids_to_delete:
            delete_query = "DELETE FROM tbl_meal_allocations WHERE id = %s"
            cursor.execute(delete_query, (record_id,))
            print(f"     - Deleted ID: {record_id}")

        conn.commit()

        # Delete CSV file after processing
        print(f"  Deleting CSV file: {csv_path}")
        os.remove(csv_path)
        time.sleep(1)

    except Exception as e:
        print(f"ERROR processing file {csv_file}: {e}")

# Close connection
cursor.close()
conn.close()

print("\nAll CSV files processed and deleted successfully.")

