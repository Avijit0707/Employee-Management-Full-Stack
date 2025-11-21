from django.contrib import admin

from .models import Employee
admin.site.register(Employee)

from .models import User
admin.site.register(User)