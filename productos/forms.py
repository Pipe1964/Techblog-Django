"""
FORMULARIOS - TechBlog (con CRUD completo)
"""

from django import forms
from .models import Producto, Categoria, Marca, Review, Noticia


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre','slug','categoria','marca','descripcion','especificaciones','precio','estado','destacado','fecha_lanzamiento']
        widgets = {
            'nombre': forms.TextInput(attrs={'class':'form-control','placeholder':'Ej: MacBook Pro M3 14"'}),
            'slug': forms.TextInput(attrs={'class':'form-control','placeholder':'macbook-pro-m3-14'}),
            'categoria': forms.Select(attrs={'class':'form-select'}),
            'marca': forms.Select(attrs={'class':'form-select'}),
            'descripcion': forms.Textarea(attrs={'class':'form-control','rows':4}),
            'especificaciones': forms.Textarea(attrs={'class':'form-control','rows':6,'placeholder':'Una especificación por línea:\nChip M3\n16GB RAM'}),
            'precio': forms.NumberInput(attrs={'class':'form-control','step':'0.01','min':'0'}),
            'estado': forms.Select(attrs={'class':'form-select'}),
            'destacado': forms.CheckboxInput(attrs={'class':'form-check-input'}),
            'fecha_lanzamiento': forms.DateInput(attrs={'class':'form-control','type':'date'}),
        }
        help_texts = {
            'slug': 'Solo letras minúsculas, números y guiones. Ej: iphone-15-pro',
            'especificaciones': 'Escribe una especificación por línea',
        }


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre','slug','descripcion','icono']
        widgets = {
            'nombre': forms.TextInput(attrs={'class':'form-control'}),
            'slug': forms.TextInput(attrs={'class':'form-control'}),
            'descripcion': forms.Textarea(attrs={'class':'form-control','rows':3}),
            'icono': forms.TextInput(attrs={'class':'form-control','placeholder':'💻'}),
        }


class MarcaForm(forms.ModelForm):
    class Meta:
        model = Marca
        fields = ['nombre','pais_origen','sitio_web','descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={'class':'form-control'}),
            'pais_origen': forms.TextInput(attrs={'class':'form-control'}),
            'sitio_web': forms.URLInput(attrs={'class':'form-control'}),
            'descripcion': forms.Textarea(attrs={'class':'form-control','rows':3}),
        }


class NoticiaForm(forms.ModelForm):
    class Meta:
        model = Noticia
        fields = ['titulo','slug','resumen','contenido','publicada','fecha_pub']
        widgets = {
            'titulo': forms.TextInput(attrs={'class':'form-control'}),
            'slug': forms.TextInput(attrs={'class':'form-control'}),
            'resumen': forms.Textarea(attrs={'class':'form-control','rows':3,'maxlength':500}),
            'contenido': forms.Textarea(attrs={'class':'form-control','rows':10}),
            'publicada': forms.CheckboxInput(attrs={'class':'form-check-input'}),
            'fecha_pub': forms.DateTimeInput(attrs={'class':'form-control','type':'datetime-local'}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['puntuacion','titulo','comentario']
        widgets = {
            'puntuacion': forms.Select(attrs={'class':'form-select'}),
            'titulo': forms.TextInput(attrs={'class':'form-control','placeholder':'Título de tu reseña'}),
            'comentario': forms.Textarea(attrs={'class':'form-control','rows':4}),
        }


class BusquedaForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.TextInput(attrs={'class':'form-control','placeholder':'🔍 Buscar productos...'}))
