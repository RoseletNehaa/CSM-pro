# CMS Pro Backend (Django REST + JWT + Swagger + MySQL)

## Setup

### 1. Create Virtual Environment
```bash
python -m venv env
env\Scripts\activate
```

### 2. Install Requirements
```bash
pip install -r requirements.txt
```

### 3. Create MySQL Database
```sql
CREATE DATABASE cms_db;
```

### 4. Update DB Credentials
Edit: `cms_project/settings.py`

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Admin
```bash
python manage.py createsuperuser
```

### 7. Run Server
```bash
python manage.py runserver
```

Swagger docs:
http://127.0.0.1:8000/swagger/
