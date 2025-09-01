from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class EstilizadoLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "w-full p-3 rounded-lg bg-gray-900 text-white border border-purple-500 focus:ring-2 focus:ring-purple-400",
            "placeholder": "Usuario",
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "class": "w-full p-3 rounded-lg bg-gray-900 text-white border border-purple-500 focus:ring-2 focus:ring-purple-400",
            "placeholder": "Contraseña",
        })
    )


class EstilizadoRegistroForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        "class": "w-full p-3 rounded-lg bg-gray-900 text-white border border-green-500 focus:ring-2 focus:ring-green-400",
        "placeholder": "Email",
    }))

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update({
            "class": "w-full p-3 rounded-lg bg-gray-900 text-white border border-green-500 focus:ring-2 focus:ring-green-400",
            "placeholder": "Usuario",
        })
        self.fields["password1"].widget.attrs.update({
            "class": "w-full p-3 rounded-lg bg-gray-900 text-white border border-green-500 focus:ring-2 focus:ring-green-400",
            "placeholder": "Contraseña",
        })
        self.fields["password2"].widget.attrs.update({
            "class": "w-full p-3 rounded-lg bg-gray-900 text-white border border-green-500 focus:ring-2 focus:ring-green-400",
            "placeholder": "Confirmar contraseña",
        })

# turmalina/forms.py

class ContactoForm(forms.Form):
    nombre = forms.CharField(label="Tu nombre", max_length=100, widget=forms.TextInput(attrs={
        "class": "w-full p-2 rounded bg-gray-800 text-white"
    }))
    email = forms.EmailField(label="Tu email", widget=forms.EmailInput(attrs={
        "class": "w-full p-2 rounded bg-gray-800 text-white"
    }))
    mensaje = forms.CharField(label="Mensaje", widget=forms.Textarea(attrs={
        "class": "w-full p-2 rounded bg-gray-800 text-white",
        "rows": 5
    }))
