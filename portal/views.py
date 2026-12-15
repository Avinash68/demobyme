from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm, LoginForm, ResumeForm
from .news import get_feed, FEEDS

def home(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return render(request, "portal/home.html")

def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account has been created.")
        return redirect("dashboard")
    return render(request, "portal/register.html", {"form": form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = authenticate(request, username=form.cleaned_data["username"], password=form.cleaned_data["password"])
        if user:
            login(request, user)
            return redirect(request.GET.get("next") or "dashboard")
        form.add_error(None, "Invalid username or password.")
    return render(request, "portal/login.html", {"form": form})

def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.info(request, "You have been logged out.")
    return redirect("home")

@login_required
def dashboard(request):
    news = get_feed(FEEDS["news"])
    trends = get_feed(FEEDS["trends"])
    return render(request, "portal/dashboard.html", {"news": news, "trends": trends})

@login_required
def resume_builder(request):
    form = ResumeForm(request.POST or None, initial={"template": "modern"})
    data = None
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        data["skills_list"] = [s.strip() for s in data["skills"].split(",") if s.strip()]
        messages.success(request, "Your resume preview is ready. Use Print / Save as PDF to export it.")
    return render(request, "portal/resume_builder.html", {"form": form, "resume": data})
