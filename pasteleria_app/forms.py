from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Usuario, Producto, Pastelero, Orden

class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    nombre = forms.CharField(max_length=100)
    apellidos = forms.CharField(max_length=100)
    fecha_nacimiento = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    numero_telefonico = forms.CharField(max_length=15)
    direccion = forms.CharField(widget=forms.Textarea)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'nombre', 'apellidos', 
                 'fecha_nacimiento', 'numero_telefonico', 'direccion']

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'precio', 'stock', 'foto', 'descripcion', 'unidad_medida']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }

class PasteleroForm(forms.ModelForm):
    class Meta:
        model = Pastelero
        fields = ['nombre', 'telefono', 'puesto', 'email', 'salario', 'activo', 'foto']

class OrdenForm(forms.ModelForm):
    class Meta:
        model = Orden
        fields = ['id_usuario', 'fecha_entrega', 'forma_pago', 'total', 'direccion']