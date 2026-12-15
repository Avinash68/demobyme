from django.shortcuts import render


# Create your views here.

def user_login(request):
    return None


def user_register(request):
    return None


def dashboard(request):
    return None


def landing(request):
    return render(request, "../templates/landing.html")


def Home(request):
    return render(request, "../templates/base.html")


def Gifter(request):
    return render(request, "Home/gifter_home.html")


def My_Challenge(request):
    return render(request, "Home/my_challenge.html")


def My_Profile(request):
    return render(request, "Home/my_profile.html")
