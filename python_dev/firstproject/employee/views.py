from django.shortcuts import render,redirect
from django.contrib import messages
from .models import Employees
from django.core.exceptions import ValidationError
# Create your views here.
def home(request):
    return render(request,'Employees/home.html')

def employees(request):
    employees=Employees.objects.all().order_by('-id')
    total_employees=Employees.objects.count()
    context={'employees':employees,'total_employees':total_employees}
    return render(request,'Employees/employees_list.html',context)

def createEmployee(request):
    if request.method != "POST":
        return render(request,'employees/add_employee.html')
    employee_data={}
    for field in Employees._meta.fields:
        if field.editable and not field.primary_key:
            key= field.attname if field.is_relation else field.name
            if key in request.POST:
                employee_data[key]=request.POST.get(key)
    try:
        if 'salary' in employee_data:
            employee_data['salary']= float(employee_data['salary'])
        employees=Employees(**employee_data)
        employees.full_clean()
        employees.save()
    except (ValueError,TypeError,ValidationError) as error:
        messages.error(request,f'unable to create employee:{error}')
        return redirect('add_employee')
    messages.success(request,'Employee created successfully.')
    return redirect('employee_list')

