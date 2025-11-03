from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView, UpdateView, DeleteView, ListView
from .models import Employee
from .forms import EmployeeForm  

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'employees/signup.html', {'form': form})


def home(request):
    return render(request, 'employees/home.html')

# We'll add CRUD views next



@login_required
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            employee = form.save(commit=False)
            employee.user = request.user
            employee.save()
            return redirect('view_employees')
    else:
        form = EmployeeForm()
    return render(request, 'employees/add_employee.html', {'form': form})

class EmployeeListView(ListView):
    model = Employee
    template_name = 'employees/view_employees.html'
    context_object_name = 'employees'
    def get_queryset(self):
        return Employee.objects.filter(user=self.request.user)  # Sirf logged-in user ka data

@login_required
def update_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk, user=request.user)  # User filter add
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('view_employees')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employees/update_employee.html', {'form': form, 'employee': employee})

@login_required
def remove_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk, user=request.user)  # User filter add
    if request.method == 'POST':
        employee.delete()
        return redirect('view_employees')
    return render(request, 'employees/remove_employee.html', {'employee': employee})

