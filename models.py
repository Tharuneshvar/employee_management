from django.db import models
from django.contrib.auth.models import User


class Employee(models.Model):
    """
    Employee model linked to Django's built-in User for authentication.
    Each employee has a corresponding User account for login.
    """

    GROUP_CHOICES = [
        ('Engineering', 'Engineering'),
        ('Marketing', 'Marketing'),
        ('Sales', 'Sales'),
        ('HR', 'HR'),
        ('Finance', 'Finance'),
        ('Operations', 'Operations'),
        ('Management', 'Management'),
        ('IT', 'IT'),
        ('Design', 'Design'),
        ('Legal', 'Legal'),
    ]

    # Link to Django User (for authentication)
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='employee_profile'
    )

    # Employee fields
    employee_id = models.CharField(
        max_length=50,
        unique=True,
        verbose_name='Employee ID'
    )
    employee_name = models.CharField(
        max_length=200,
        verbose_name='Employee Name'
    )
    email = models.EmailField(
        unique=True,
        verbose_name='Email Address'
    )
    address = models.CharField(
        max_length=500,
        verbose_name='Address'
    )
    contact_no = models.BigIntegerField(
        verbose_name='Contact Number'
    )
    group = models.CharField(
        max_length=100,
        choices=GROUP_CHOICES,
        verbose_name='Department/Group'
    )
    joined_on = models.DateField(
        verbose_name='Joined On'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'employees'
        ordering = ['employee_id']
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'

    def __str__(self):
        return f"{self.employee_id} - {self.employee_name}"