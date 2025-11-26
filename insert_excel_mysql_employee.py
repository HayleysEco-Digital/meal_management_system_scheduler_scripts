import pandas as pd
import mysql.connector
from datetime import datetime
import sys

csv_path = r"C:\Users\Sanjey.Asirvatham\OneDrive - Hayleys Group (1)\MealManagementSystemKatana\EmployeeList.csv"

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
    cursor.execute("TRUNCATE TABLE tbl_employees")
    conn.commit()

    inserted_count = 0

    # ---------------------------------------------------------
    # INSERT ALL RECORDS AGAIN
    # ---------------------------------------------------------
    insert_query = """
        INSERT INTO tbl_employees 
        (employee_name, employee_id, status, created_at, category_employment)
        VALUES (%s, %s, %s, %s, %s)
    """

    for _, row in df.iterrows():
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        values = (
            row['EmployeeName'],
            row['EmployeeID'],
            row['Status'],
            created_at,
            row['EmploymentCategory']
        )
        cursor.execute(insert_query, values)
        inserted_count += 1

    conn.commit()
    cursor.close()
    conn.close()

    message = f"SUCCESS: Truncated and inserted {inserted_count} employees at {datetime.now()}"
    print(message)
    sys.exit(0)

except Exception as e:
    message = f"ERROR: {str(e)} at {datetime.now()}"
    print(message)
    sys.exit(1)
