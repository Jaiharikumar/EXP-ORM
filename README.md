# EX02 - ORM WEB APPLICATION

**Name:** Jaiharikumar S  
**Register Number:** 26013148  
**Department:** B.E. Computer Science and Engineering  
**College:** Saveetha Engineering College

## AIM

To develop a Django application to store and retrieve data from a Course Registration database using Object Relational Mapping (ORM).

## SOFTWARE REQUIRED

- Python
- Django
- Visual Studio Code
- SQLite
- Git and GitHub

## DESIGN STEPS

1. Create a Django project named courseproject.
2. Create a Django application named registration.
3. Define the CourseRegistration model.
4. Configure the application in settings.py.
5. Register the model in the Django admin panel.
6. Perform database migrations.
7. Insert ten course registration records using ORM.
8. Create a superuser and access the admin panel.
9. Retrieve database records using Django ORM.
10. Generate an HTML demonstration page and deploy it using GitHub Pages.

## DATABASE STRUCTURE

Table Name: course_registration

| Field | Data Type |
|---|---|
| registration_id | AutoField (Primary Key) |
| student_name | CharField |
| register_number | CharField |
| course_name | CharField |
| department | CharField |
| semester | IntegerField |
| email | EmailField |

## PROGRAM

- [Database Model](registration/models.py)
- [Admin Configuration](registration/admin.py)
- [Sample Records](seed_data.py)
- [Website Generator](generate_site.py)
- [HTML Website](index.html)

## EXECUTION

```bash
python -m pip install django
python manage.py migrate
python manage.py shell -c "exec(open('seed_data.py', encoding='utf-8-sig').read())"
python manage.py createsuperuser
python manage.py runserver
```

Local Admin Panel: http://127.0.0.1:8000/admin/

## OUTPUT

### Django Admin Panel

![Admin Output](admin-output.png)

### Course Registration Website

![Website Output](website-output.png)

## LIVE WEBSITE

https://jaiharikumar.github.io/EXP-ORM/

The GitHub Pages website displays a static export of the records retrieved using Django ORM. The Django backend runs locally.

## RESULT

Thus, a Django application was successfully developed to store and retrieve ten records from a Course Registration database using Object Relational Mapping (ORM).
