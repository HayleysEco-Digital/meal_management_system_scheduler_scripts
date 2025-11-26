import pandas as pd
import mysql.connector
from datetime import datetime
import sys

csv_path = r"C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\EmployeeCategory.csv"

try:
    # Read CSV
    df = pd.read_csv(csv_path)

    # Database connection
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="testdb"
    )
    cursor = conn.cursor()

    # ---------------------------------------------------------
    # TRUNCATE TABLE BEFORE INSERTING
    # ---------------------------------------------------------
    cursor.execute("TRUNCATE TABLE tbl_master_employee_category")
    conn.commit()

    inserted_count = 0

    # ---------------------------------------------------------
    # INSERT ALL RECORDS FROM CSV
    # ---------------------------------------------------------
    insert_query = """
        INSERT INTO tbl_master_employee_category 
        (category_name, configuration_detail, created_at)
        VALUES (%s, %s, %s)
    """

    for _, row in df.iterrows():
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        values = (
            row['Category_Name'],
            row['Configuration_Detail'],
            created_at
        )
        cursor.execute(insert_query, values)
        inserted_count += 1

    conn.commit()
    cursor.close()
    conn.close()

    message = f"SUCCESS: Truncated and inserted {inserted_count} employee categories at {datetime.now()}"
    print(message)
    sys.exit(0)

except Exception as e:
    message = f"ERROR: {str(e)} at {datetime.now()}"
    print(message)
    sys.exit(1)
