import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'firstproject.settings')
django.setup()

from testapp.models import Employee

# Test creating an Employee with salary
try:
    employee = Employee(
        first_name="John",
        last_name="Doe", 
        salary=50000,
        email="john.doe@example.com",
        hire_date="2025-01-01"
    )
    employee.save()
    print(f"Successfully created employee: {employee}")
    print(f"Employee salary: {employee.salary}")
    
    # Clean up - delete the test employee
    employee.delete()
    print("Test employee deleted successfully")
    
except Exception as e:
    print(f"Error: {e}")