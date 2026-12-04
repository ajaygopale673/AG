from django.shortcuts import render,redirect
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.http import HttpResponse
from django.views import employee

def __str__(self):
        pass

def about(request):
    employees=employees.objects.all().order_by('-id')
    total_employees=employees.objects.count()
    context={'employees':employees,'total_employees':total_employees}
    return render(request,'Employees/employees_list.html',context)