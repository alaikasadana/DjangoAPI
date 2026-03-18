from django.db import models

# Create your models here.
role = (('admin','admin'),('staff','staff'),('user','user'))

class Employee(models.Model):
    emp_name = models.CharField(max_length=100)
    emp_email = models.EmailField(unique=True)
    emp_dep = models.CharField(max_length=100)
    emp_role = models.CharField(max_length=100 , choices=role)

    def __str__(self):
        return self.emp_name
    

    
