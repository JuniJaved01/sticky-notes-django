from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Note

# 📌 Yeh form user registration ke liye use hota hai
class RegisterForm(UserCreationForm):
    # email field manually add kiya gaya hai
    email = forms.EmailField()

    class Meta:
        # yeh form User model ke sath linked hai
        model = User

        # form me yeh fields dikhai jayengi
        fields = ['username', 'email', 'password1', 'password2']


# 📌 Yeh form note create aur edit karne ke liye hai
class NoteForm(forms.ModelForm):
    class Meta:
        # Note model use ho raha hai
        model = Note

        # sirf yeh fields user ko dikhani hain
        fields = ['title', 'content']