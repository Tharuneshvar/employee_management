# Employee Management System - Django + PostgreSQL

## 📋 Prerequisites
- Python 3.10+
- PostgreSQL installed and running
- pip

---

## 🚀 Step-by-Step Setup

### 1. Create & Activate Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup PostgreSQL Database
Open psql or pgAdmin and run:
```sql
CREATE DATABASE employee_db;
CREATE USER employee_user WITH PASSWORD 'yourpassword';
GRANT ALL PRIVILEGES ON DATABASE employee_db TO employee_user;
```

### 4. Configure Environment
Edit `.env` file with your DB credentials:
```
DB_NAME=employee_db
DB_USER=employee_user
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
SECRET_KEY=your-secret-key-here
```

### 5. Run Migrations
```bash
cd employee_mgmt
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser
```bash
python manage.py createsuperuser
```
> This superuser account can see ALL employees. Regular users only see their own profile.

### 7. Run the Server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

---

## 🔐 Access Control
| Role | Permissions |
|------|------------|
| Superadmin | View, Create, Update, Delete ALL employees |
| Regular Employee | View & Edit their OWN profile only |

## 📁 Project Structure
```
employee_mgmt/
├── manage.py
├── employee_mgmt/          # Project settings
│   ├── settings.py
│   ├── urls.py
├── employees/              # Main app
│   ├── models.py           # Employee model
│   ├── views.py            # CRUD views
│   ├── forms.py            # Django forms
│   ├── urls.py
│   └── templates/
│       └── employees/
│           ├── base.html
│           ├── login.html
│           ├── employee_list.html
│           ├── employee_detail.html
│           ├── employee_form.html
│           └── employee_confirm_delete.html
```
