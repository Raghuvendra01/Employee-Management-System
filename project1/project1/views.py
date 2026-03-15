from django.http import HttpResponse
from django.shortcuts import render
from employee.models import Employee

def home(request):
    employees=Employee.objects.all()
    # print(employees)
    context={
        'employes':employees,
    }

    return render(request,'home.html',context)