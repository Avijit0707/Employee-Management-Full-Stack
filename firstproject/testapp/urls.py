from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('view-employees/', views.viewEmployees, name='view-employees'),
    path('new-employee/', views.newEmployee, name='new-employee'),
    path('insert-employee/', views.insertEmployee, name='insert-employee'),

    # add int:id here
    path('update-employee-from/<int:id>/', views.updateEmployeeFrom, name='update-employee-from'),
     path('update-employee/', views.updateEmployee, name='update-employee'),
       path('delete-employee/<int:id>/', views.deleteEmployee, name='delete-employee'),
    path('signup/',views.signup,name="signup"),
    path('saveuser/',views.saveuser,name="saveuser"),
    path('login/',views.login,name="login"),
    path('login-validate/',views.login_validate,name="login-validate"),
    path('logout/',views.logout,name="logout"),

]
