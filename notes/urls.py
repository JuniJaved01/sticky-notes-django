from django.urls import path
from . import views

# 📌 Yeh file URLs ko views ke sath connect karti hai
urlpatterns = [

    # 📌 home page / notes list
    path('', views.notes_list, name='notes_list'),

    # 📌 nayi note add karne ka page
    path('add/', views.add_note, name='add_note'),

    # 📌 note edit karne ka URL
    path('edit/<int:id>/', views.edit_note, name='edit_note'),

    # 📌 note delete karne ka URL
    path('delete/<int:id>/', views.delete_note, name='delete_note'),

    # 📌 user registration
    path('register/', views.register, name='register'),

    # 📌 user login
    path('login/', views.user_login, name='login'),

    # 📌 user logout
    path('logout/', views.user_logout, name='logout'),
]