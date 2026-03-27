# Django Sticky Notes App

## Description

This is a Django-based Sticky Notes web application. It allows users to register, log in, and manage their own personal notes. Each user can create, view, edit, and delete their notes, and no user can access another user’s data.

---

## Features

* User Registration
* User Login and Logout
* Create Notes
* View Notes
* Edit Notes
* Delete Notes
* Notes are user-specific (each user sees only their own notes)
* Protected routes using authentication (`login_required`)

---

## Technologies Used

* Python
* Django
* HTML

---

## How to Run the Project

1. Open the project folder
2. Open terminal or command prompt
3. Run the following commands:

```
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

4. Open the browser and go to:

```
http://127.0.0.1:8000/
```

---

## Authentication

* Users must register before accessing the system
* After registration, users can log in
* Only authenticated users can access notes
* If a user is not logged in, they are redirected to the login page
* Each note is linked to a specific user

---

## Project Structure

```
sticky_project/
│
├── manage.py
├── db.sqlite3
│
├── sticky_project/
│   ├── settings.py
│   ├── urls.py
│
└── notes/
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    ├── templates/
```

---

## Learning Outcomes

Through this project, the following concepts were learned:

* Setting up a Django project and app
* Creating and managing database models
* Running migrations
* Implementing user authentication
* Connecting views, templates, and URLs
* Using `@login_required` for access control
* Handling forms using Django

---

## Author

Name: Junaid Javed
Roll No: 22P-9163
