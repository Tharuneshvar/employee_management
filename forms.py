from django import forms
from django.contrib.auth.models import User
from .models import Employee


class EmployeeForm(forms.ModelForm):
    """Form for creating/editing an Employee record."""

    # Extra fields to create a Django User account for the employee
    username = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Login username'
        }),
        help_text='Username for employee login'
    )
    password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Leave blank to keep existing password'
        }),
        help_text='Set password for employee login (leave blank when editing to keep current)'
    )

    class Meta:
        model = Employee
        fields = [
            'employee_id', 'employee_name', 'email',
            'address', 'contact_no', 'group', 'joined_on'
        ]
        widgets = {
            'employee_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. EMP001'
            }),
            'employee_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@company.com'
            }),
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Full address'
            }),
            'contact_no': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 9876543210'
            }),
            'group': forms.Select(attrs={
                'class': 'form-select'
            }),
            'joined_on': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }

    def __init__(self, *args, **kwargs):
        self.instance_user = kwargs.pop('instance_user', None)
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk and self.instance.user:
            self.fields['username'].initial = self.instance.user.username
            self.fields['password'].required = False

    def clean_username(self):
        username = self.cleaned_data.get('username')
        # If editing, allow same username
        qs = User.objects.filter(username=username)
        if self.instance and self.instance.pk and self.instance.user:
            qs = qs.exclude(pk=self.instance.user.pk)
        if qs.exists():
            raise forms.ValidationError('This username is already taken.')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        qs = Employee.objects.filter(email=email)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError('An employee with this email already exists.')
        return email

    def clean_employee_id(self):
        eid = self.cleaned_data.get('employee_id')
        qs = Employee.objects.filter(employee_id=eid)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError('This Employee ID is already in use.')
        return eid

    def save(self, commit=True):
        employee = super().save(commit=False)
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if employee.pk and employee.user:
            # Update existing user
            user = employee.user
            user.username = username
            user.email = employee.email
            user.first_name = employee.employee_name.split()[0] if employee.employee_name else ''
            user.last_name = ' '.join(employee.employee_name.split()[1:]) if len(employee.employee_name.split()) > 1 else ''
            if password:
                user.set_password(password)
            if commit:
                user.save()
        else:
            # Create new user
            user = User.objects.create_user(
                username=username,
                email=employee.email,
                password=password or 'ChangeMe@123',
                first_name=employee.employee_name.split()[0] if employee.employee_name else '',
                last_name=' '.join(employee.employee_name.split()[1:]) if len(employee.employee_name.split()) > 1 else '',
            )
            employee.user = user

        if commit:
            employee.save()
        return employee


class EmployeeSelfEditForm(forms.ModelForm):
    """Restricted form for employees editing their own profile (no ID change)."""

    class Meta:
        model = Employee
        fields = ['employee_name', 'email', 'address', 'contact_no']
        widgets = {
            'employee_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'contact_no': forms.NumberInput(attrs={'class': 'form-control'}),
        }
