import sqlite3

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

try:
    # Add the salary column to the existing table
    cursor.execute("ALTER TABLE testapp_employee ADD COLUMN salary INTEGER")
    print("Successfully added salary column to testapp_employee table")
    
    # Verify the change
    cursor.execute("PRAGMA table_info(testapp_employee)")
    columns = cursor.fetchall()
    print("\nUpdated columns in testapp_employee:")
    for column in columns:
        print(f"  {column[1]} ({column[2]})")
        
except Exception as e:
    print(f"Error: {e}")
    
conn.commit()
conn.close()