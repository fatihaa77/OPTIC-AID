from django.shortcuts import render, redirect
from django.contrib import messages
from apps.authentication.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def loginPage(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, 'Invalid email or password')
            return redirect('authentication:login')

        user = authenticate(request, username=user.username, password=password)

        if user is not None:
            login(request, user)
            if user.role == 'Doctor':
                return redirect('doctor_portal:doctor_dashboard')
            else:
                return redirect('customer_portal:customer_dashboard')
        else:
            messages.error(request, 'Invalid email or password')
            return redirect('authentication:login')

    return render(request, 'login.html')


def signUpPage(request):
    if request.method == "POST":
        name = request.POST.get("name").strip().title()
        email = request.POST.get("email").strip().lower()
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email is already registered.")
            return redirect("authentication:register")

        user = User.objects.create(
            username=email,
            email=email,
            first_name=name,
            role="Customer"
        )
        user.set_password(password)
        user.save()

        messages.success(request, "Registration successful! You can now log in.")
        return redirect("authentication:login")  # Redirect to login page

    return render(request, "SignUp.html")

@login_required()
def logoutView(request):
    logout(request)
    return redirect('website:home')