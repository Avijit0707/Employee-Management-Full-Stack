import sqlite3

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

# Check if the table exists
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE '%employee%'")
tables = cursor.fetchall()
print("Tables containing 'employee':", tables)

# Check the structure of the employee table
try:
    cursor.execute("PRAGMA table_info(testapp_employee)")
    columns = cursor.fetchall()
    print("\nColumns in testapp_employee:")
    for column in columns:
        print(f"  {column[1]} ({column[2]})")
except Exception as e:
    print(f"Error: {e}")

conn.close()