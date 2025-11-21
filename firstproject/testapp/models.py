from django.db import models

class Employee(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    salary = models.IntegerField(default=0)
    email = models.EmailField(unique=True)
    hire_date = models.DateField()
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class User(models.Model):
    username=models.CharField(max_length=20, primary_key=True)
    password=models.CharField(max_length=20,default='1234')
    realname=models.CharField(max_length=20)

    def __str__(self):
        return self.username

