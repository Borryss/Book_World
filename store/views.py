from django.conf import settings
from django.contrib.auth import login
from django.shortcuts import get_object_or_404, redirect, render

from .models import Book
from .forms import UserRegistrationForm


def book_list(request):
    books = Book.objects.select_related("category").all()
    return render(
        request,
        "store/book_list.html",
        {"books": books},
    )


def book_detail(request, pk):
    book = get_object_or_404(
        Book.objects.select_related("category"),
        pk=pk,
    )
    return render(
        request,
        "store/book_detail.html",
        {"book": book},
    )


def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect(settings.LOGIN_REDIRECT_URL)
    else:
        form = UserRegistrationForm()

    return render(request, "registration/register.html", {"form": form})
