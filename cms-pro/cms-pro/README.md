# CMS Pro (Full Stack Project)

A resume-ready **Full Stack Complaint Management System** using:

- Django REST Framework (Backend)
- JWT Authentication
- Swagger API Docs
- React Frontend
- MySQL Database

## Run Backend
```bash
cd backend
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Swagger:
http://127.0.0.1:8000/swagger/

## Run Frontend
```bash
cd frontend
npm install
npm start
```

Frontend:
http://localhost:3000/
