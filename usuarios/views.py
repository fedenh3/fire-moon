# usuarios/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from django.contrib.auth.views import LoginView, PasswordResetView, PasswordResetConfirmView, PasswordResetDoneView, PasswordResetCompleteView
from .forms import CustomUserCreationForm, CustomAuthenticationForm, CustomPasswordResetForm
from django.contrib.auth.decorators import login_required

# Registro
def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)   # siempre el custom
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("inicio")
    else:
        form = CustomUserCreationForm()

    return render(request, "usuarios/register.html", {"form": form})

# Login
class CustomLoginView(LoginView):
    template_name = "usuarios/login.html"
    authentication_form = CustomAuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("inicio")

# Reset password views
class CustomPasswordResetView(PasswordResetView):
    template_name = "usuarios/password_reset.html"
    form_class = CustomPasswordResetForm   # 👈 ahora usa el custom
    email_template_name = "usuarios/password_reset_email.html"
    success_url = reverse_lazy("usuarios:password_reset_done")

class CustomPasswordResetDoneView(PasswordResetDoneView):
    template_name = "usuarios/password_reset_done.html"

class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    template_name = "usuarios/password_reset_confirm.html"
    success_url = reverse_lazy("usuarios:password_reset_complete")

class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    template_name = "usuarios/password_reset_complete.html"






@login_required
def panel(request):
    return render(request, "usuarios/panel.html")