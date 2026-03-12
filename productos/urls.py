from django.urls import path
from . import views

urlpatterns = [
    # Públicas
    path('',                                views.inicio,               name='inicio'),
    path('productos/',                      views.lista_productos,      name='lista_productos'),
    path('productos/<slug:slug>/',          views.detalle_producto,     name='detalle_producto'),
    path('categoria/<slug:slug>/',          views.categoria_productos,  name='categoria_productos'),
    path('noticias/',                       views.lista_noticias,       name='lista_noticias'),
    path('noticias/<slug:slug>/',           views.detalle_noticia,      name='detalle_noticia'),
    path('perfil/',                         views.mi_perfil,            name='mi_perfil'),

    # CRUD Panel
    path('gestion/',                        views.panel_crud,           name='panel_crud'),

    # CRUD Productos
    path('gestion/productos/',              views.crud_lista_productos,  name='crud_lista_productos'),
    path('gestion/productos/nuevo/',        views.crud_crear_producto,   name='crud_crear_producto'),
    path('gestion/productos/<int:pk>/editar/',   views.crud_editar_producto,  name='crud_editar_producto'),
    path('gestion/productos/<int:pk>/eliminar/', views.crud_eliminar_producto, name='crud_eliminar_producto'),

    # CRUD Categorías
    path('gestion/categorias/',             views.crud_lista_categorias, name='crud_lista_categorias'),
    path('gestion/categorias/nueva/',       views.crud_crear_categoria,  name='crud_crear_categoria'),
    path('gestion/categorias/<int:pk>/editar/',   views.crud_editar_categoria,  name='crud_editar_categoria'),
    path('gestion/categorias/<int:pk>/eliminar/', views.crud_eliminar_categoria, name='crud_eliminar_categoria'),

    # CRUD Marcas
    path('gestion/marcas/',                 views.crud_lista_marcas,     name='crud_lista_marcas'),
    path('gestion/marcas/nueva/',           views.crud_crear_marca,      name='crud_crear_marca'),
    path('gestion/marcas/<int:pk>/editar/',   views.crud_editar_marca,   name='crud_editar_marca'),
    path('gestion/marcas/<int:pk>/eliminar/', views.crud_eliminar_marca, name='crud_eliminar_marca'),

    # CRUD Noticias
    path('gestion/noticias/',               views.crud_lista_noticias,   name='crud_lista_noticias'),
    path('gestion/noticias/nueva/',         views.crud_crear_noticia,    name='crud_crear_noticia'),
    path('gestion/noticias/<int:pk>/editar/',   views.crud_editar_noticia,   name='crud_editar_noticia'),
    path('gestion/noticias/<int:pk>/eliminar/', views.crud_eliminar_noticia, name='crud_eliminar_noticia'),
]
