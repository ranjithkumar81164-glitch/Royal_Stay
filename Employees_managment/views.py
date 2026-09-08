from django.shortcuts import render,redirect,get_list_or_404
from django.http import HttpResponse
from . models import Employees_list,Department
from django.contrib import messages
from .forms import EmployeeForm
from django.contrib.auth import  authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.


def employees_list(request):

    employee=Employees_list.objects.all()

    return render(request,'Employees_managment/employees.html',{'employees':employee})

def employees_details(request,id):
    employee_detail =get_list_or_404(Employees_list,id=id)
    return render(request,'Employees_list/detali.html/',{'employee_details':employee_detail})
def employee_create(request):

    if request.method == 'POST':
        form =EmployeeForm(request.POST)
        if form.is_valid():
            employee=form.save()

            return HttpResponse('we go data form form employee project app')
        messages.error(request,"Employees not created")

    
