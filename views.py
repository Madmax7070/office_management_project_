from multiprocessing import context
from django.shortcuts import render, HttpResponse
from .models import Employee, Role, Department
from datetime import datetime
from django.db.models import Q

# Create your views here.
from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'index.html')


def all_emp(request):
    employees=Employee.objects.all()
    context={
        "employees":employees
    }
    return render(request, 'view_all_emp.html',context)


def add_emp(request):
    return render(request, 'add_emp.html')


def remove_emp(request):
    return render(request, 'remove_emp.html')


def filter_emp(request):
    return render(request, 'filter_emp.html')