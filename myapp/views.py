from django.shortcuts import render, redirect
from .forms import SignUpForm, LoginForm
from django.contrib.auth import authenticate, login


def index(request):
    return render(request, 'index.html')


# ---------------- STUDENT REGISTER ----------------
def register_student(request):
    form = SignUpForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'STUDENT'
            user.save()
            return redirect('login_view')

    return render(request, 'register.html', {'form': form})


# ---------------- STAFF REGISTER ----------------
def register_staff(request):
    form = SignUpForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'STAFF'
            user.save()
            print("USER CREATED SUCCESSFULLY")
            return redirect('login_view')
        else:
            print("FORM ERRORS:", form.errors)   

    return render(request, 'register.html', {'form': form})

# ---------------- ADMIN REGISTER ----------------
def register_admin(request):
    form = SignUpForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'ADMIN'
            user.save()
            return redirect('login_view')

    return render(request, 'register.html', {'form': form})


# ---------------- LOGIN ----------------
def login_view(request):
    form = LoginForm(request.POST or None)
    msg = None

    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)

                if user.role == 'ADMIN':
                    return redirect('admin')

                elif user.role == 'STUDENT':
                    return redirect('student')

                elif user.role == 'STAFF':
                    return redirect('staff')

                else:
                    return redirect('home')
            else:
                msg = 'Invalid credentials'
        else:
            msg = 'Error validating form'

    return render(request, 'login.html', {'form': form, 'msg': msg})


def home(request):
    return render(request, 'home.html')


def admin(request):
    return render(request, 'admin.html')


def student(request):
    return render(request, 'student.html')


def staff(request):
    return render(request, 'staff.html')