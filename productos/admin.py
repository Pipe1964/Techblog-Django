from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Avg, Count
from .models import Categoria, Marca, Producto, Review, Noticia


# ─────────────────────────────────────────
#  ADMIN: CATEGORÍA
# ─────────────────────────────────────────
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display  = ('icono', 'nombre', 'slug', 'total_productos', 'fecha_creacion')
    list_display_links = ('nombre',)
    search_fields = ('nombre', 'descripcion')
    prepopulated_fields = {'slug': ('nombre',)}
    readonly_fields = ('fecha_creacion',)

    def total_productos(self, obj):
        count = obj.productos.count()
        return format_html('<b style="color:#0066cc">{}</b>', count)
    total_productos.short_description = '# Productos'


# ─────────────────────────────────────────
#  ADMIN: MARCA
# ─────────────────────────────────────────
@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display  = ('nombre', 'pais_origen', 'sitio_web_link', 'total_productos')
    search_fields = ('nombre', 'pais_origen')

    def sitio_web_link(self, obj):
        if obj.sitio_web:
            return format_html('<a href="{}" target="_blank">🔗 Visitar</a>', obj.sitio_web)
        return '—'
    sitio_web_link.short_description = 'Sitio web'

    def total_productos(self, obj):
        return obj.productos.count()
    total_productos.short_description = '# Productos'


# ─────────────────────────────────────────
#  ADMIN: PRODUCTO (con inline de reviews)
# ─────────────────────────────────────────
class ReviewInline(admin.TabularInline):
    model   = Review
    extra   = 0
    fields  = ('usuario', 'puntuacion', 'titulo', 'aprobada')
    readonly_fields = ('usuario', 'puntuacion', 'titulo')
    can_delete = True
    verbose_name_plural = '📝 Reseñas del producto'


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = (
        'nombre', 'marca', 'categoria',
        'precio_formateado', 'estado_badge',
        'destacado', 'promedio_reviews', 'fecha_creacion'
    )
    list_display_links = ('nombre',)
    list_filter   = ('estado', 'destacado', 'categoria', 'marca')
    search_fields = ('nombre', 'descripcion', 'marca__nombre')
    prepopulated_fields = {'slug': ('nombre',)}
    list_editable = ('destacado',)
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion', 'creado_por')
    date_hierarchy  = 'fecha_creacion'
    inlines  = [ReviewInline]
    ordering = ['-fecha_creacion']

    fieldsets = (
        ('📦 Información General', {
            'fields': ('nombre', 'slug', 'categoria', 'marca', 'estado', 'destacado')
        }),
        ('📝 Descripción', {
            'fields': ('descripcion', 'especificaciones'),
            'classes': ('wide',),
        }),
        ('💰 Precio y Fechas', {
            'fields': ('precio', 'fecha_lanzamiento'),
        }),
        ('📊 Auditoría', {
            'fields': ('creado_por', 'fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',),
        }),
    )

    def precio_formateado(self, obj):
        return format_html('<b>${:,.2f}</b>', obj.precio)
    precio_formateado.short_description = 'Precio'

    def estado_badge(self, obj):
        colores = {
            'disponible':   '#28a745',
            'agotado':      '#dc3545',
            'proximamente': '#fd7e14',
            'descontinuado':'#6c757d',
        }
        color = colores.get(obj.estado, '#333')
        return format_html(
            '<span style="background:{};color:#fff;padding:3px 8px;border-radius:4px;font-size:11px">{}</span>',
            color, obj.get_estado_display()
        )
    estado_badge.short_description = 'Estado'

    def promedio_reviews(self, obj):
        avg = obj.reviews.filter(aprobada=True).aggregate(Avg('puntuacion'))['puntuacion__avg']
        if avg:
            estrellas = '⭐' * round(avg)
            return format_html('{} <small>({:.1f})</small>', estrellas, avg)
        return '—'
    promedio_reviews.short_description = 'Valoración'

    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.creado_por = request.user
        super().save_model(request, obj, form, change)


# ─────────────────────────────────────────
#  ADMIN: REVIEW
# ─────────────────────────────────────────
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display  = ('usuario', 'producto', 'puntuacion_stars', 'titulo', 'aprobada', 'fecha')
    list_filter   = ('aprobada', 'puntuacion')
    search_fields = ('usuario__username', 'producto__nombre', 'titulo')
    list_editable = ('aprobada',)
    readonly_fields = ('fecha',)
    actions  = ['aprobar_reviews', 'rechazar_reviews']

    def puntuacion_stars(self, obj):
        return '⭐' * obj.puntuacion
    puntuacion_stars.short_description = 'Puntuación'

    @admin.action(description='✅ Aprobar reseñas seleccionadas')
    def aprobar_reviews(self, request, queryset):
        count = queryset.update(aprobada=True)
        self.message_user(request, f'{count} reseña(s) aprobada(s).')

    @admin.action(description='❌ Rechazar reseñas seleccionadas')
    def rechazar_reviews(self, request, queryset):
        count = queryset.update(aprobada=False)
        self.message_user(request, f'{count} reseña(s) rechazada(s).')


# ─────────────────────────────────────────
#  ADMIN: NOTICIA
# ─────────────────────────────────────────
@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    list_display  = ('titulo', 'autor', 'publicada', 'fecha_pub', 'fecha_creacion')
    list_filter   = ('publicada',)
    search_fields = ('titulo', 'contenido', 'autor__username')
    prepopulated_fields = {'slug': ('titulo',)}
    list_editable = ('publicada',)
    readonly_fields = ('fecha_creacion',)
    actions = ['publicar', 'despublicar']

    @admin.action(description='📢 Publicar noticias seleccionadas')
    def publicar(self, request, queryset):
        from django.utils import timezone
        count = queryset.update(publicada=True, fecha_pub=timezone.now())
        self.message_user(request, f'{count} noticia(s) publicada(s).')

    @admin.action(description='🔒 Despublicar noticias seleccionadas')
    def despublicar(self, request, queryset):
        count = queryset.update(publicada=False)
        self.message_user(request, f'{count} noticia(s) despublicada(s).')

    def save_model(self, request, obj, form, change):
        if not obj.autor_id:
            obj.autor = request.user
        super().save_model(request, obj, form, change)

