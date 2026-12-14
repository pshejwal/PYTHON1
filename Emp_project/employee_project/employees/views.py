from django.shortcuts import render
from .models import Employee
from django.shortcuts import render, redirect

def employee_list(request):
    employees = Employee.objects.all()

    return render(
        request,
        'allemployees.html',
        {'employees': employees}
    )


def employee_detail(request, id):
    employee = Employee.objects.get(id=id)

    return render(
        request,
        'employee_detail.html',
        {'employee': employee}
    )

from .forms import EmployeeForm

def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_list')

    else:
        form = EmployeeForm()

    return render(request, 'add_employee.html', {'form': form})