from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactUsForm
from apps.authentication.models import User

# Create your views here.
def homePage(request):
    return render(request,'home.html')

def servicesPage(request):
    doctors = User.objects.filter(role="Doctor", availability="available")
    return render(request,'Services.html', context={'doctors': doctors})

def contactUsPage(request):
    if request.method == "POST":
        form = ContactUsForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent successfully!")
            return redirect('/contact')
    else:
        form = ContactUsForm()

    return render(request, "ContactUs.html", {"form": form})
