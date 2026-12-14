from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.CreateModel(
            name='Employee',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('employee_id', models.CharField(max_length=50, unique=True, verbose_name='Employee ID')),
                ('employee_name', models.CharField(max_length=200, verbose_name='Employee Name')),
                ('email', models.EmailField(max_length=254, unique=True, verbose_name='Email Address')),
                ('address', models.CharField(max_length=500, verbose_name='Address')),
                ('contact_no', models.BigIntegerField(verbose_name='Contact Number')),
                ('group', models.CharField(
                    choices=[
                        ('Engineering', 'Engineering'), ('Marketing', 'Marketing'),
                        ('Sales', 'Sales'), ('HR', 'HR'), ('Finance', 'Finance'),
                        ('Operations', 'Operations'), ('Management', 'Management'),
                        ('IT', 'IT'), ('Design', 'Design'), ('Legal', 'Legal'),
                    ],
                    max_length=100, verbose_name='Department/Group'
                )),
                ('joined_on', models.DateField(verbose_name='Joined On')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('user', models.OneToOneField(
                    blank=True, null=True,
                    on_delete=django.db.models.deletion.CASCADE,
                    related_name='employee_profile',
                    to='auth.user'
                )),
            ],
            options={
                'verbose_name': 'Employee',
                'verbose_name_plural': 'Employees',
                'db_table': 'employees',
                'ordering': ['employee_id'],
            },
        ),
    ]
