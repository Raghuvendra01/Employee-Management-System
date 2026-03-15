from django.shortcuts import render, get_object_or_404
from .models import Employee
# from django.http import Http404, HttpResponse 

# Create your views here.
def employee_detail(request,pk):
    employe = get_object_or_404(Employee,pk=pk)
    context={
        'employee': employe,
    }
    return render(request, 'employee_details.html', context)

