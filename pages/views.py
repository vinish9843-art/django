from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def home(request):
    context = {"page_title": "Home", "welcome_message": "Welcome to our Django class site."}
    return render(request, "pages/home.html", context)


def about(request):
    context = {"page_title": "About", "course_name": "Django Foundations"}
    return render(request, "pages/about.html", context)


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("posts:list")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"page_title": "Sign Up", "form": form})
