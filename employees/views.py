from django.http import Http404, HttpResponse
from django.shortcuts import render
from .models import Employee
# Create your views here.
def employee_detail(request,pk):
    try:
        employee = Employee.objects.get(pk = pk)
        context = {
            'employee' : employee,
         }
    except:
        raise Http404
    return render(request,'employee_detail.html',context)