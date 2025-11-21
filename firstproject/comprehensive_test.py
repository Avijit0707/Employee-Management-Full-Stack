import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'firstproject.settings')
django.setup()

from testapp.models import Employee

def test_employee_functions():
    print("🧪 Testing Employee Management System Functions")
    print("=" * 50)
    
    # Test 1: Create new employee (simulating insertEmployee function)
    print("\n1️⃣ Testing insertEmployee function:")
    try:
        emp1 = Employee(
            first_name="Test",
            last_name="Employee1",
            email="test1@company.com",
            salary=45000,
            hire_date="2025-01-15"
        )
        emp1.save()
        print(f"✅ Created: {emp1.first_name} {emp1.last_name}, Salary: ${emp1.salary}")
    except Exception as e:
        print(f"❌ Error creating employee: {e}")
    
    # Test 2: Create employee with default salary (simulating form with empty salary)
    print("\n2️⃣ Testing insertEmployee with default salary:")
    try:
        emp2 = Employee(
            first_name="Test",
            last_name="Employee2", 
            email="test2@company.com",
            salary=0,  # Default value
            hire_date="2025-01-16"
        )
        emp2.save()
        print(f"✅ Created: {emp2.first_name} {emp2.last_name}, Salary: ${emp2.salary}")
    except Exception as e:
        print(f"❌ Error creating employee with default salary: {e}")
    
    # Test 3: Update employee salary (simulating updateEmployee function)
    print("\n3️⃣ Testing updateEmployee function:")
    try:
        emp_to_update = Employee.objects.get(email="test1@company.com")
        original_salary = emp_to_update.salary
        emp_to_update.salary = 55000
        emp_to_update.first_name = "Updated"
        emp_to_update.save()
        print(f"✅ Updated: {emp_to_update.first_name} {emp_to_update.last_name}")
        print(f"   Salary changed from ${original_salary} to ${emp_to_update.salary}")
    except Exception as e:
        print(f"❌ Error updating employee: {e}")
    
    # Test 4: View all employees (simulating viewEmployees function)
    print("\n4️⃣ Testing viewEmployees function:")
    try:
        all_employees = Employee.objects.all()
        print(f"✅ Found {all_employees.count()} employees:")
        for emp in all_employees:
            print(f"   - {emp.first_name} {emp.last_name}: ${emp.salary} (hired: {emp.hire_date})")
    except Exception as e:
        print(f"❌ Error viewing employees: {e}")
    
    # Test 5: Test salary field validation
    print("\n5️⃣ Testing salary field validation:")
    try:
        # Test negative salary
        emp3 = Employee(
            first_name="Test",
            last_name="Employee3",
            email="test3@company.com",
            salary=-1000,
            hire_date="2025-01-17"
        )
        emp3.save()
        print(f"✅ Saved employee with negative salary: ${emp3.salary}")
    except Exception as e:
        print(f"❌ Error with negative salary: {e}")
    
    # Test 6: Delete employee (simulating deleteEmployee function)
    print("\n6️⃣ Testing deleteEmployee function:")
    try:
        employees_to_delete = Employee.objects.filter(email__startswith="test")
        count = employees_to_delete.count()
        employees_to_delete.delete()
        print(f"✅ Deleted {count} test employees")
    except Exception as e:
        print(f"❌ Error deleting employees: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 Employee Management System Test Complete!")

if __name__ == "__main__":
    test_employee_functions()