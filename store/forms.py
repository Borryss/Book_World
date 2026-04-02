from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class UserRegistrationForm(UserCreationForm):
    """Simple username/password registration form (no custom fields)."""

    class Meta:
        model = User
        fields = ("username", "password1", "password2")

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        # Keep the form styling minimal and browser-friendly.
        for field in self.fields.values():
            field.widget.attrs.setdefault("autocomplete", "off")

