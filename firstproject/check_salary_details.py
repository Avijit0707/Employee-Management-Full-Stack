import sqlite3

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

try:
    # Check current data in the table
    cursor.execute("SELECT COUNT(*) FROM testapp_employee")
    total_records = cursor.fetchone()[0]
    print(f"Total employee records: {total_records}")
    
    # Check for NULL salary values
    cursor.execute("SELECT COUNT(*) FROM testapp_employee WHERE salary IS NULL")
    null_salaries = cursor.fetchone()[0]
    print(f"Records with NULL salary: {null_salaries}")
    
    # Update NULL salary values to 0
    if null_salaries > 0:
        cursor.execute("UPDATE testapp_employee SET salary = 0 WHERE salary IS NULL")
        print(f"Updated {null_salaries} records with NULL salary to 0")
    
    # Check the table info to see if default is set
    cursor.execute("PRAGMA table_info(testapp_employee)")
    columns = cursor.fetchall()
    for column in columns:
        if column[1] == 'salary':
            print(f"Salary column info: {column}")
            print(f"  - Name: {column[1]}")
            print(f"  - Type: {column[2]}")
            print(f"  - Not NULL: {column[3]}")
            print(f"  - Default: {column[4]}")
    
    # Show sample data
    cursor.execute("SELECT * FROM testapp_employee LIMIT 5")
    records = cursor.fetchall()
    if records:
        print("\nSample records:")
        for record in records:
            print(f"  {record}")
    else:
        print("\nNo records found in the table")
        
except Exception as e:
    print(f"Error: {e}")
    
conn.commit()
conn.close()