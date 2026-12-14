from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Employee
from .forms import EmployeeForm, EmployeeSelfEditForm


def superadmin_required(view_func):
    """Decorator: only superadmin (is_superuser) can access this view."""
    from functools import wraps

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Please log in to continue.')
            return redirect('login')
        if not request.user.is_superuser:
            messages.error(request, '⛔ Access denied. Only superadmin can perform this action.')
            return redirect('employee_list')
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required
def employee_list(request):
    """
    Superadmin → sees ALL employees with search & pagination.
    Regular employee → redirected to their own profile.
    """
    if request.user.is_superuser:
        # Superadmin: full list with search
        search_query = request.GET.get('q', '')
        employees = Employee.objects.all()

        if search_query:
            employees = employees.filter(
                Q(employee_id__icontains=search_query) |
                Q(employee_name__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(group__icontains=search_query)
            )

        paginator = Paginator(employees, 10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request, 'employees/employee_list.html', {
            'page_obj': page_obj,
            'search_query': search_query,
            'total_count': employees.count(),
        })
    else:
        # Regular employee: redirect to their own profile
        try:
            employee = Employee.objects.get(user=request.user)
            return redirect('employee_detail', pk=employee.pk)
        except Employee.DoesNotExist:
            messages.warning(request, 'No employee profile found for your account. Contact the administrator.')
            return render(request, 'employees/no_profile.html')


@login_required
def employee_detail(request, pk):
    """
    View a single employee's details.
    Superadmin → can view any employee.
    Regular employee → can only view their own profile.
    """
    employee = get_object_or_404(Employee, pk=pk)

    if not request.user.is_superuser:
        # Ensure regular employee can only see their own data
        try:
            own_employee = Employee.objects.get(user=request.user)
            if own_employee.pk != employee.pk:
                messages.error(request, '⛔ You can only view your own profile.')
                return redirect('employee_detail', pk=own_employee.pk)
        except Employee.DoesNotExist:
            messages.error(request, '⛔ Access denied.')
            return redirect('employee_list')

    return render(request, 'employees/employee_detail.html', {'employee': employee})


@superadmin_required
def employee_create(request):
    """Create a new employee. Superadmin only."""
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            employee = form.save()
            messages.success(request, f'✅ Employee "{employee.employee_name}" created successfully!')
            return redirect('employee_list')
        else:
            messages.error(request, '❌ Please correct the errors below.')
    else:
        form = EmployeeForm()

    return render(request, 'employees/employee_form.html', {
        'form': form,
        'action': 'Create',
        'title': 'Add New Employee'
    })


@login_required
def employee_update(request, pk):
    """
    Update employee.
    Superadmin → can edit any employee (all fields).
    Regular employee → can only edit their own profile (limited fields).
    """
    employee = get_object_or_404(Employee, pk=pk)

    if not request.user.is_superuser:
        # Regular employee can only edit their own profile
        try:
            own_employee = Employee.objects.get(user=request.user)
            if own_employee.pk != employee.pk:
                messages.error(request, '⛔ You can only edit your own profile.')
                return redirect('employee_detail', pk=own_employee.pk)
        except Employee.DoesNotExist:
            messages.error(request, '⛔ Access denied.')
            return redirect('employee_list')

        # Use restricted form for regular employees
        FormClass = EmployeeSelfEditForm
    else:
        FormClass = EmployeeForm

    if request.method == 'POST':
        form = FormClass(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ Employee "{employee.employee_name}" updated successfully!')
            if request.user.is_superuser:
                return redirect('employee_list')
            else:
                return redirect('employee_detail', pk=employee.pk)
        else:
            messages.error(request, '❌ Please correct the errors below.')
    else:
        form = FormClass(instance=employee)

    return render(request, 'employees/employee_form.html', {
        'form': form,
        'employee': employee,
        'action': 'Update',
        'title': f'Edit Employee - {employee.employee_name}'
    })


@superadmin_required
def employee_delete(request, pk):
    """Delete an employee. Superadmin only."""
    employee = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        name = employee.employee_name
        # Also delete the linked User account
        if employee.user:
            employee.user.delete()  # This cascades to delete employee too
        else:
            employee.delete()
        messages.success(request, f'🗑️ Employee "{name}" deleted successfully.')
        return redirect('employee_list')

    return render(request, 'employees/employee_confirm_delete.html', {
        'employee': employee
    })