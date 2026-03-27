from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Note
from .forms import RegisterForm, NoteForm


# 📌 Yeh function logged-in user ki apni notes show karta hai
@login_required
def notes_list(request):
    # sirf us user ke notes fetch ho rahe hain jo login hai
    notes = Note.objects.filter(user=request.user)
    return render(request, 'notes/notes_list.html', {'notes': notes})


# 📌 Yeh function nayi note add karne ke liye hai
@login_required
def add_note(request):
    if request.method == 'POST':
        # form se data le rahe hain
        form = NoteForm(request.POST)

        if form.is_valid():
            # note save karne se pehle user assign karna zaroori hai
            note = form.save(commit=False)
            note.user = request.user
            note.save()

            return redirect('notes_list')

    else:
        form = NoteForm()

    return render(request, 'notes/add_note.html', {'form': form})


# 📌 Yeh function existing note ko edit karta hai
@login_required
def edit_note(request, id):
    # sirf current user ki note edit ho sakti hai
    note = get_object_or_404(Note, id=id, user=request.user)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect('notes_list')

    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/edit_note.html', {'form': form})


# 📌 Yeh function note delete karne ke liye hai
@login_required
def delete_note(request, id):
    # sirf apni note delete kar sakte hain
    note = get_object_or_404(Note, id=id, user=request.user)

    if request.method == 'POST':
        note.delete()
        return redirect('notes_list')

    return render(request, 'notes/delete_note.html', {'note': note})


# 📌 Yeh function user registration handle karta hai
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()   # user database me save
            login(request, user) # automatically login bhi kar diya
            return redirect('notes_list')

    else:
        form = RegisterForm()

    return render(request, 'notes/register.html', {'form': form})


# 📌 Yeh function user login ke liye hai
def user_login(request):
    if request.method == 'POST':
        # Django ka built-in authentication form use ho raha hai
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()  # valid user mil gaya
            login(request, user)   # user login ho gaya
            return redirect('notes_list')

    else:
        form = AuthenticationForm()

    return render(request, 'notes/login.html', {'form': form})


# 📌 Yeh function user ko logout karta hai
def user_logout(request):
    logout(request)  # session end
    return redirect('login')  # login page par redirect