from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Employee
from .forms import EmployeeForm


# --------------------
# LOGIN
# --------------------

def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('employee_list')

        else:

            return render(
                request,
                'login.html',
                {'error': 'Invalid Username or Password'}
            )

    return render(request, 'employee_app/login.html')


# --------------------
# LOGOUT
# --------------------

def user_logout(request):

    logout(request)

    return redirect('login')


# --------------------
# READ (DISPLAY)
# --------------------

@login_required
def employee_list(request):

    employees = Employee.objects.all()

    return render(
        request,
        'employee_app/employee_list.html',
        {'employees': employees}
    )


# --------------------
# CREATE
# --------------------

@login_required
def employee_add(request):

    form = EmployeeForm(request.POST or None)

    if form.is_valid():

        form.save()

        return redirect('employee_list')

    return render(
        request,
        'employee_app/employee_form.html',
        {'form': form}
    )


# --------------------
# UPDATE
# --------------------

@login_required
def employee_edit(request, id):

    employee = get_object_or_404(
        Employee,
        id=id
    )

    form = EmployeeForm(
        request.POST or None,
        instance=employee
    )

    if form.is_valid():

        form.save()

        return redirect('employee_list')

    return render(
        request,
        'employee_app/employee_form.html',
        {'form': form}
    )


# --------------------
# DELETE
# --------------------

@login_required
def employee_delete(request, id):

    employee = get_object_or_404(
        Employee,
        id=id
    )

    employee.delete()

    return redirect('employee_list')