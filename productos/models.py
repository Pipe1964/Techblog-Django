from django.db import models

from django.contrib.auth.models import User
from django.utils import timezone


class Categoria(models.Model):
    """Categorías de productos tecnológicos"""
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    slug = models.SlugField(unique=True, verbose_name="Slug URL")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    icono = models.CharField(
        max_length=50, default="💻",
        verbose_name="Ícono (emoji)"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['nombre']

    def __str__(self):
        return f"{self.icono} {self.nombre}"


class Marca(models.Model):
    """Marcas de tecnología"""
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    pais_origen = models.CharField(max_length=80, verbose_name="País de origen")
    sitio_web = models.URLField(blank=True, verbose_name="Sitio web")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")

    class Meta:
        verbose_name = "Marca"
        verbose_name_plural = "Marcas"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    """Productos tecnológicos"""

    ESTADO_CHOICES = [
        ('disponible',  '✅ Disponible'),
        ('agotado',     '❌ Agotado'),
        ('proximamente','🔜 Próximamente'),
        ('descontinuado','⛔ Descontinuado'),
    ]

    nombre       = models.CharField(max_length=200, verbose_name="Nombre del producto")
    slug         = models.SlugField(unique=True, verbose_name="Slug URL")
    categoria    = models.ForeignKey(
        Categoria, on_delete=models.CASCADE,
        related_name='productos', verbose_name="Categoría"
    )
    marca        = models.ForeignKey(
        Marca, on_delete=models.SET_NULL, null=True,
        related_name='productos', verbose_name="Marca"
    )
    descripcion  = models.TextField(verbose_name="Descripción")
    especificaciones = models.TextField(
        blank=True, verbose_name="Especificaciones técnicas",
        help_text="Una especificación por línea"
    )
    precio       = models.DecimalField(
        max_digits=10, decimal_places=2,
        verbose_name="Precio (USD)"
    )
    estado       = models.CharField(
        max_length=20, choices=ESTADO_CHOICES,
        default='disponible', verbose_name="Estado"
    )
    destacado    = models.BooleanField(default=False, verbose_name="Producto destacado")
    fecha_lanzamiento = models.DateField(null=True, blank=True, verbose_name="Fecha de lanzamiento")
    fecha_creacion    = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    creado_por   = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name="Creado por"
    )

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['-destacado', '-fecha_creacion']

    def __str__(self):
        return f"{self.nombre} — {self.marca}"

    def get_especificaciones_list(self):
        """Retorna las especificaciones como lista"""
        if self.especificaciones:
            return [e.strip() for e in self.especificaciones.split('\n') if e.strip()]
        return []


class Review(models.Model):
    """Reseñas de productos por usuarios"""

    PUNTUACION_CHOICES = [(i, '⭐' * i) for i in range(1, 6)]

    producto   = models.ForeignKey(
        Producto, on_delete=models.CASCADE,
        related_name='reviews', verbose_name="Producto"
    )
    usuario    = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name="Usuario"
    )
    puntuacion = models.IntegerField(
        choices=PUNTUACION_CHOICES, verbose_name="Puntuación"
    )
    titulo     = models.CharField(max_length=150, verbose_name="Título de la reseña")
    comentario = models.TextField(verbose_name="Comentario")
    fecha      = models.DateTimeField(default=timezone.now, verbose_name="Fecha")
    aprobada   = models.BooleanField(default=False, verbose_name="Aprobada")

    class Meta:
        verbose_name = "Reseña"
        verbose_name_plural = "Reseñas"
        ordering = ['-fecha']
        unique_together = ['producto', 'usuario']

    def __str__(self):
        return f"{self.usuario.username} → {self.producto.nombre} ({self.puntuacion}⭐)"


class Noticia(models.Model):
    """Noticias tecnológicas"""

    titulo    = models.CharField(max_length=250, verbose_name="Título")
    slug      = models.SlugField(unique=True, verbose_name="Slug URL")
    resumen   = models.TextField(max_length=500, verbose_name="Resumen")
    contenido = models.TextField(verbose_name="Contenido")
    autor     = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True,
        verbose_name="Autor"
    )
    publicada = models.BooleanField(default=False, verbose_name="Publicada")
    fecha_pub = models.DateTimeField(null=True, blank=True, verbose_name="Fecha de publicación")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Noticia"
        verbose_name_plural = "Noticias"
        ordering = ['-fecha_pub']

    def __str__(self):
        return self.titulo
