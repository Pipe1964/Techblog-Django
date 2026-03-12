"""
VISTAS (V en MVT) - TechBlog con CRUD completo desde el navegador
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Avg, Count, Q
from django.utils import timezone
from django.utils.text import slugify
from .models import Producto, Categoria, Marca, Review, Noticia
from .forms import ReviewForm, BusquedaForm, ProductoForm, CategoriaForm, MarcaForm, NoticiaForm


def es_staff(user):
    return user.is_authenticated and user.is_staff


# ─── VISTAS PÚBLICAS ───────────────────────────────────────────────────────────

def inicio(request):
    productos_destacados = Producto.objects.filter(destacado=True, estado='disponible').select_related('categoria','marca')[:6]
    ultimos_productos = Producto.objects.filter(estado='disponible').select_related('categoria','marca').order_by('-fecha_creacion')[:8]
    categorias = Categoria.objects.annotate(total_productos=Count('productos')).filter(total_productos__gt=0)
    noticias = Noticia.objects.filter(publicada=True).order_by('-fecha_pub')[:3]
    return render(request, 'productos/inicio.html', {
        'productos_destacados': productos_destacados,
        'ultimos_productos': ultimos_productos,
        'categorias': categorias,
        'noticias': noticias,
    })


def lista_productos(request):
    productos = Producto.objects.select_related('categoria','marca').all()
    categoria_slug = request.GET.get('categoria')
    marca_id       = request.GET.get('marca')
    estado         = request.GET.get('estado')
    query          = request.GET.get('q')
    if categoria_slug: productos = productos.filter(categoria__slug=categoria_slug)
    if marca_id:       productos = productos.filter(marca_id=marca_id)
    if estado:         productos = productos.filter(estado=estado)
    if query:
        productos = productos.filter(
            Q(nombre__icontains=query)|Q(descripcion__icontains=query)|Q(marca__nombre__icontains=query)
        )
    return render(request, 'productos/lista_productos.html', {
        'productos': productos,
        'categorias': Categoria.objects.all(),
        'marcas': Marca.objects.all(),
        'total': productos.count(),
    })


def detalle_producto(request, slug):
    producto = get_object_or_404(Producto, slug=slug)
    reviews = Review.objects.filter(producto=producto, aprobada=True).select_related('usuario')
    promedio = reviews.aggregate(Avg('puntuacion'))['puntuacion__avg']
    ya_reseno = False
    form = None
    if request.user.is_authenticated:
        ya_reseno = Review.objects.filter(producto=producto, usuario=request.user).exists()
        if not ya_reseno:
            if request.method == 'POST':
                form = ReviewForm(request.POST)
                if form.is_valid():
                    r = form.save(commit=False)
                    r.producto = producto
                    r.usuario = request.user
                    r.save()
                    messages.success(request, '✅ Reseña enviada, pendiente de aprobación.')
                    return redirect('detalle_producto', slug=slug)
            else:
                form = ReviewForm()
    return render(request, 'productos/detalle_producto.html', {
        'producto': producto,
        'reviews': reviews,
        'promedio': promedio,
        'ya_reseno': ya_reseno,
        'form': form,
        'productos_relacionados': Producto.objects.filter(categoria=producto.categoria).exclude(id=producto.id).select_related('marca')[:4],
        'especificaciones': producto.get_especificaciones_list(),
    })


def categoria_productos(request, slug):
    categoria = get_object_or_404(Categoria, slug=slug)
    productos = Producto.objects.filter(categoria=categoria).select_related('marca')
    return render(request, 'productos/categoria_productos.html', {'categoria': categoria, 'productos': productos})


def lista_noticias(request):
    noticias = Noticia.objects.filter(publicada=True).select_related('autor')
    return render(request, 'productos/lista_noticias.html', {'noticias': noticias})


def detalle_noticia(request, slug):
    noticia = get_object_or_404(Noticia, slug=slug, publicada=True)
    return render(request, 'productos/detalle_noticia.html', {'noticia': noticia})


@login_required
def mi_perfil(request):
    mis_reviews = Review.objects.filter(usuario=request.user).select_related('producto')
    return render(request, 'productos/perfil.html', {'mis_reviews': mis_reviews})


# ─── CRUD PRODUCTOS ────────────────────────────────────────────────────────────

@login_required
@user_passes_test(es_staff)
def panel_crud(request):
    """Panel principal de gestión CRUD"""
    return render(request, 'crud/panel.html', {
        'total_productos':  Producto.objects.count(),
        'total_categorias': Categoria.objects.count(),
        'total_marcas':     Marca.objects.count(),
        'total_noticias':   Noticia.objects.count(),
        'ultimos':          Producto.objects.select_related('categoria','marca').order_by('-fecha_creacion')[:5],
    })


# ── Producto CRUD ──
@login_required
@user_passes_test(es_staff)
def crud_lista_productos(request):
    productos = Producto.objects.select_related('categoria','marca').all()
    return render(request, 'crud/lista_productos.html', {'productos': productos})


@login_required
@user_passes_test(es_staff)
def crud_crear_producto(request):
    form = ProductoForm(request.POST or None)
    if form.is_valid():
        producto = form.save(commit=False)
        if not producto.slug:
            producto.slug = slugify(producto.nombre)
        producto.creado_por = request.user
        producto.save()
        messages.success(request, f'✅ Producto "{producto.nombre}" creado exitosamente.')
        return redirect('crud_lista_productos')
    return render(request, 'crud/form_producto.html', {'form': form, 'accion': 'Crear', 'titulo': 'Nuevo Producto'})


@login_required
@user_passes_test(es_staff)
def crud_editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    form = ProductoForm(request.POST or None, instance=producto)
    if form.is_valid():
        form.save()
        messages.success(request, f'✅ Producto "{producto.nombre}" actualizado.')
        return redirect('crud_lista_productos')
    return render(request, 'crud/form_producto.html', {'form': form, 'accion': 'Editar', 'titulo': f'Editar: {producto.nombre}', 'objeto': producto})


@login_required
@user_passes_test(es_staff)
def crud_eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f'🗑️ Producto "{nombre}" eliminado.')
        return redirect('crud_lista_productos')
    return render(request, 'crud/confirmar_eliminar.html', {'objeto': producto, 'tipo': 'Producto', 'cancelar_url': 'crud_lista_productos'})


# ── Categoría CRUD ──
@login_required
@user_passes_test(es_staff)
def crud_lista_categorias(request):
    categorias = Categoria.objects.annotate(total=Count('productos')).all()
    return render(request, 'crud/lista_categorias.html', {'categorias': categorias})


@login_required
@user_passes_test(es_staff)
def crud_crear_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        cat = form.save()
        messages.success(request, f'✅ Categoría "{cat.nombre}" creada.')
        return redirect('crud_lista_categorias')
    return render(request, 'crud/form_categoria.html', {'form': form, 'accion': 'Crear', 'titulo': 'Nueva Categoría'})


@login_required
@user_passes_test(es_staff)
def crud_editar_categoria(request, pk):
    cat = get_object_or_404(Categoria, pk=pk)
    form = CategoriaForm(request.POST or None, instance=cat)
    if form.is_valid():
        form.save()
        messages.success(request, f'✅ Categoría "{cat.nombre}" actualizada.')
        return redirect('crud_lista_categorias')
    return render(request, 'crud/form_categoria.html', {'form': form, 'accion': 'Editar', 'titulo': f'Editar: {cat.nombre}', 'objeto': cat})


@login_required
@user_passes_test(es_staff)
def crud_eliminar_categoria(request, pk):
    cat = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        nombre = cat.nombre
        cat.delete()
        messages.success(request, f'🗑️ Categoría "{nombre}" eliminada.')
        return redirect('crud_lista_categorias')
    return render(request, 'crud/confirmar_eliminar.html', {'objeto': cat, 'tipo': 'Categoría', 'cancelar_url': 'crud_lista_categorias'})


# ── Marca CRUD ──
@login_required
@user_passes_test(es_staff)
def crud_lista_marcas(request):
    marcas = Marca.objects.annotate(total=Count('productos')).all()
    return render(request, 'crud/lista_marcas.html', {'marcas': marcas})


@login_required
@user_passes_test(es_staff)
def crud_crear_marca(request):
    form = MarcaForm(request.POST or None)
    if form.is_valid():
        marca = form.save()
        messages.success(request, f'✅ Marca "{marca.nombre}" creada.')
        return redirect('crud_lista_marcas')
    return render(request, 'crud/form_marca.html', {'form': form, 'accion': 'Crear', 'titulo': 'Nueva Marca'})


@login_required
@user_passes_test(es_staff)
def crud_editar_marca(request, pk):
    marca = get_object_or_404(Marca, pk=pk)
    form = MarcaForm(request.POST or None, instance=marca)
    if form.is_valid():
        form.save()
        messages.success(request, f'✅ Marca "{marca.nombre}" actualizada.')
        return redirect('crud_lista_marcas')
    return render(request, 'crud/form_marca.html', {'form': form, 'accion': 'Editar', 'titulo': f'Editar: {marca.nombre}', 'objeto': marca})


@login_required
@user_passes_test(es_staff)
def crud_eliminar_marca(request, pk):
    marca = get_object_or_404(Marca, pk=pk)
    if request.method == 'POST':
        nombre = marca.nombre
        marca.delete()
        messages.success(request, f'🗑️ Marca "{nombre}" eliminada.')
        return redirect('crud_lista_marcas')
    return render(request, 'crud/confirmar_eliminar.html', {'objeto': marca, 'tipo': 'Marca', 'cancelar_url': 'crud_lista_marcas'})


# ── Noticia CRUD ──
@login_required
@user_passes_test(es_staff)
def crud_lista_noticias(request):
    noticias = Noticia.objects.select_related('autor').all()
    return render(request, 'crud/lista_noticias.html', {'noticias': noticias})


@login_required
@user_passes_test(es_staff)
def crud_crear_noticia(request):
    form = NoticiaForm(request.POST or None)
    if form.is_valid():
        noticia = form.save(commit=False)
        noticia.autor = request.user
        if not noticia.slug:
            noticia.slug = slugify(noticia.titulo)
        if noticia.publicada and not noticia.fecha_pub:
            noticia.fecha_pub = timezone.now()
        noticia.save()
        messages.success(request, f'✅ Noticia "{noticia.titulo}" creada.')
        return redirect('crud_lista_noticias')
    return render(request, 'crud/form_noticia.html', {'form': form, 'accion': 'Crear', 'titulo': 'Nueva Noticia'})


@login_required
@user_passes_test(es_staff)
def crud_editar_noticia(request, pk):
    noticia = get_object_or_404(Noticia, pk=pk)
    form = NoticiaForm(request.POST or None, instance=noticia)
    if form.is_valid():
        n = form.save(commit=False)
        if n.publicada and not n.fecha_pub:
            n.fecha_pub = timezone.now()
        n.save()
        messages.success(request, f'✅ Noticia actualizada.')
        return redirect('crud_lista_noticias')
    return render(request, 'crud/form_noticia.html', {'form': form, 'accion': 'Editar', 'titulo': f'Editar: {noticia.titulo}', 'objeto': noticia})


@login_required
@user_passes_test(es_staff)
def crud_eliminar_noticia(request, pk):
    noticia = get_object_or_404(Noticia, pk=pk)
    if request.method == 'POST':
        titulo = noticia.titulo
        noticia.delete()
        messages.success(request, f'🗑️ Noticia "{titulo}" eliminada.')
        return redirect('crud_lista_noticias')
    return render(request, 'crud/confirmar_eliminar.html', {'objeto': noticia, 'tipo': 'Noticia', 'cancelar_url': 'crud_lista_noticias'})