
from django.db import models

class Employees(models.Model):
    emp_name = models.CharField(max_length=100)
    emp_email = models.EmailField()
    emp_pass = models.CharField(max_length=100)

    def __str__(self):
        return self.emp_name
   

