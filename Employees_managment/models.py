from django.db import models

# Create your models here.


class Department(models.Model):
    name =models.CharField(max_length=100,unique=True)
    location =models.CharField(max_length=100)


    def __str__(self):
        return self.name
class Employees_list(models.Model):
    name = models.CharField(max_length=100)

    email =models.EmailField(unique=True)
    phone =models.CharField(max_length=15)

    salary = models.DecimalField(max_digits=15,decimal_places=2)

    age=models.PositiveIntegerField()

    joining_date = models.DateField()

    department =models.ForeignKey(Department,on_delete=models.CASCADE,related_name='Employees_list')

    created =models.DateTimeField(auto_now_add=True)

    updated =models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.name

    