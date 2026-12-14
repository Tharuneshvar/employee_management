from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'employee_name', 'email', 'group', 'contact_no', 'joined_on']
    list_filter = ['group', 'joined_on']
    search_fields = ['employee_id', 'employee_name', 'email']
    ordering = ['employee_id']
    readonly_fields = ['created_at', 'updated_at']
