from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .forms import LoginForm, StudentRegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_student:
                return redirect('student_dashboard')
            elif user.is_admin:
                return redirect('/admin/')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


def register_view(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_student = True
            user.is_admin = False
            user.save()
            login(request, user)
            # Redirect after registration
            return redirect('student_dashboard')  # This is the student dashboard page
    else:
        form = StudentRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})
