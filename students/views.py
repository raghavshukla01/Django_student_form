from django.shortcuts import render, redirect
from .forms import StudentForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.views.decorators.cache import cache_page


# LOGIN VIEW
@cache_page(300)
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('form')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


# FORM VIEW
def student_form(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('display')
    else:
        form = StudentForm()
    return render(request, 'form.html', {'form': form})


# DISPLAY VIEW
from .models import Student

def display(request):
    data = Student.objects.all()
    return render(request, 'display.html', {'data': data})