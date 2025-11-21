from django.shortcuts import render, redirect
from django.http import HttpResponseBadRequest
from .models import Employee
from .models import User
from django.contrib import messages

def authenticate(fun):
    def authentication(request, *args, **kwargs):
        try:
            if request.session['is_logged_in']:
                return fun(request, *args, **kwargs)
        except:
            return redirect('/login/')
    return authentication


# Create your views here.
@authenticate
def home(request):
    # Get statistics for the dashboard
    total_employees = Employee.objects.count()
    context = {
        'total_employees': total_employees,
        'active_today': total_employees,  # Placeholder - can be enhanced later
        'new_this_month': total_employees,  # Placeholder - can be enhanced later
    }
    return render(request, 'home.html', context)

@authenticate
def viewEmployees(request):
    employees = Employee.objects.all()
    # Calculate statistics
    total_salary = sum(emp.salary for emp in employees)
    average_salary = total_salary / len(employees) if employees else 0
    
    context = {
        'employees': employees,
        'total_salary': total_salary,
        'average_salary': average_salary,
    }
    return render(request, 'view_employees.html', context)

@authenticate
def newEmployee(request):
    return render(request,'new_employee.html')

@authenticate
def insertEmployee(request):
    if request.method != 'POST':
        return HttpResponseBadRequest('Invalid method')
    e=Employee()
    e.first_name=request.POST.get('first_name','')
    e.last_name=request.POST.get('last_name','')
    e.email=request.POST.get('email','')
    e.salary=request.POST.get('salary', 0)  # Add salary handling with default 0
    e.hire_date=request.POST.get('hire_date') or None
    e.save()
    return redirect('/view-employees/')

@authenticate
def updateEmployeeFrom(request, id):
    emp = Employee.objects.get(id=id)
    return render(request,'update_employee_from.html',{'emp':emp})

@authenticate
def updateEmployee(request):
    emp_id = request.POST.get('emp_id','')
    emp = Employee.objects.get(id=emp_id)
    emp.first_name=request.POST.get('first_name','')
    emp.last_name=request.POST.get('last_name','')
    emp.email=request.POST.get('email','')
    emp.salary=request.POST.get('salary', 0)  # Add salary handling with default 0
    emp.hire_date=request.POST.get('hire_date',) or None
    emp.save()
    return redirect('/view-employees/')

@authenticate
def deleteEmployee(request, id):
    emp = Employee.objects.get(id=id)
    emp.delete()
    return redirect('/view-employees/')


def signup(request):
          return render(request, "signup.html")

def saveuser(request):
    username=request.POST.get('username')
    if User.objects.filter(username=username).exists():
        messages.error(request, "user alredy exsits")
        return render(request,'signup.html')
    
    user=User()
    user.username = username
    user.password = request.POST.get('password','')
    user.realname = request.POST.get('realname','')
    user.save()
    # Save the user information to the database or perform any other logic
    return render(request,'login.html')

def login(request):
    return render(request,'login.html')

def login_validate(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    print(username,password)
    if not User.objects.filter(username=username, password=password).exists():
        messages.error(request, "Invalid username or password")
        return render(request, 'login.html')
    else :
      request.session['username'] = username
      request.session['is_logged_in'] = True
      request.session['realname']= User.objects.get(username=username).realname
      return render(request,'home.html')

def logout (request):
    request.session.clear()
    return redirect('/login/')
