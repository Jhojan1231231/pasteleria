from django import forms
from django.utils import timezone
from .models import Encargo
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class EncargoForm(forms.ModelForm):

    class Meta:
        model = Encargo

        fields = [
            'fecha_retiro',
            'cantidad'
        ]

        widgets = {
            'fecha_retiro': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'cantidad': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 3
            }),
        }

    def __init__(self, *args, producto=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.producto = producto

    def clean_fecha_retiro(self):
        fecha = self.cleaned_data['fecha_retiro']

        if fecha < timezone.localdate():
            raise forms.ValidationError(
                'La fecha de retiro no puede ser anterior a hoy.'
            )

        return fecha

    def clean_cantidad(self):
        cantidad = self.cleaned_data['cantidad']

        if cantidad < 1 or cantidad > 3:
            raise forms.ValidationError(
                'La cantidad debe estar entre 1 y 3 unidades.'
            )

        if self.producto and cantidad > self.producto.stock:
            raise forms.ValidationError(
                f'Solo quedan {self.producto.stock} unidades disponibles.'
            )

        return cantidad

    def __init__(self, *args, producto=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.producto = producto

    def clean_fecha_retiro(self):
        fecha = self.cleaned_data['fecha_retiro']

        if fecha < timezone.localdate():
            raise forms.ValidationError(
                'La fecha de retiro no puede ser anterior a hoy.'
            )

        return fecha

    def clean_cantidad(self):
        cantidad = self.cleaned_data['cantidad']

        if cantidad < 1 or cantidad > 3:
            raise forms.ValidationError(
                'La cantidad debe estar entre 1 y 3 unidades.'
            )

        if self.producto and cantidad > self.producto.stock:
            raise forms.ValidationError(
                f'Solo quedan {self.producto.stock} unidades disponibles.'
            )

        return cantidad
    


class RegistroForm(UserCreationForm):

    class Meta:
        model = User
        fields = ['username', 'first_name', 'email']

        labels = {
            'username': 'Nombre de usuario',
            'first_name': 'Nombre completo',
            'email': 'Correo electrónico',
        }

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Crea tu usuario'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingresa tu nombre'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'ejemplo@correo.com'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['email'].required = True
        self.fields['first_name'].required = True

        self.fields['password1'].label = 'Contraseña'
        self.fields['password2'].label = 'Confirmar contraseña'

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'Este correo electrónico ya está registrado.'
            )

        return email
    
