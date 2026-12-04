from django.db import models

# Create your models here.
class Employees(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    department=models.CharField(max_length=100)
    salary=models.DecimalField(max_digits=10,decimal_places=2)
    joining_date=models.DateField()
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name