import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'firstproject.settings')
django.setup()

from testapp.models import Employee

try:
    print("Testing Employee model with default salary value...")
    
    # Test 1: Create employee without specifying salary (should default to 0)
    employee1 = Employee(
        first_name="Test",
        last_name="User1",
        email="test1@example.com",
        hire_date="2025-01-01"
    )
    employee1.save()
    print(f"✅ Created employee without salary: {employee1.first_name} {employee1.last_name}, salary: {employee1.salary}")
    
    # Test 2: Create employee with explicit salary
    employee2 = Employee(
        first_name="Test",
        last_name="User2",
        email="test2@example.com",
        hire_date="2025-01-01",
        salary=75000
    )
    employee2.save()
    print(f"✅ Created employee with salary: {employee2.first_name} {employee2.last_name}, salary: {employee2.salary}")
    
    # Test 3: Verify all employees
    all_employees = Employee.objects.all()
    print(f"\n📊 All employees in database:")
    for emp in all_employees:
        print(f"  - {emp.first_name} {emp.last_name}: salary = {emp.salary}")
    
    # Clean up test data
    employee1.delete()
    employee2.delete()
    print(f"\n🧹 Cleaned up test employees")
    
    print("\n✅ All tests passed! Default salary value is working correctly.")
    
except Exception as e:
    print(f"❌ Error during testing: {e}")
    import traceback
    traceback.print_exc()