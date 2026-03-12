"""
Comando para crear datos de ejemplo
Uso: python manage.py crear_datos_demo
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from productos.models import Categoria, Marca, Producto, Noticia
import datetime


class Command(BaseCommand):
    help = 'Crea datos de demostración para TechBlog'

    def handle(self, *args, **options):
        self.stdout.write('🚀 Creando datos de demostración...\n')

        # SUPERUSUARIO
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@techblog.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('✅ Superusuario creado: admin / admin123'))

        # CATEGORÍAS
        categorias_data = [
            ('Laptops',      'laptops',      '💻', 'Computadores portátiles de alta gama'),
            ('Smartphones',  'smartphones',  '📱', 'Los últimos teléfonos inteligentes'),
            ('Tablets',      'tablets',      '🖥️', 'Tablets para trabajo y entretenimiento'),
            ('Audio',        'audio',        '🎧', 'Audífonos y sistemas de sonido'),
            ('Gaming',       'gaming',       '🎮', 'Equipos y accesorios para gamers'),
            ('Accesorios',   'accesorios',   '⌨️', 'Teclados, ratones y periféricos'),
        ]
        categorias = {}
        for nombre, slug, icono, desc in categorias_data:
            cat, _ = Categoria.objects.get_or_create(
                slug=slug, defaults={'nombre': nombre, 'icono': icono, 'descripcion': desc}
            )
            categorias[slug] = cat
        self.stdout.write(self.style.SUCCESS(f'✅ {len(categorias)} categorías creadas'))

        # MARCAS
        marcas_data = [
            ('Apple',   'Estados Unidos', 'https://apple.com'),
            ('Samsung', 'Corea del Sur',  'https://samsung.com'),
            ('Sony',    'Japón',          'https://sony.com'),
            ('Dell',    'Estados Unidos', 'https://dell.com'),
            ('Lenovo',  'China',          'https://lenovo.com'),
            ('LG',      'Corea del Sur',  'https://lg.com'),
        ]
        marcas = {}
        for nombre, pais, web in marcas_data:
            marca, _ = Marca.objects.get_or_create(
                nombre=nombre, defaults={'pais_origen': pais, 'sitio_web': web}
            )
            marcas[nombre] = marca
        self.stdout.write(self.style.SUCCESS(f'✅ {len(marcas)} marcas creadas'))

        # PRODUCTOS
        admin_user = User.objects.get(username='admin')
        productos_data = [
            {
                'nombre': 'MacBook Pro M3 14"',
                'slug': 'macbook-pro-m3-14',
                'categoria': 'laptops',
                'marca': 'Apple',
                'descripcion': 'La laptop más poderosa de Apple con chip M3, perfecta para profesionales creativos.',
                'especificaciones': 'Chip Apple M3 Pro\n18 GB RAM unificada\nSSD 512 GB\nPantalla Liquid Retina XDR 14.2"\nBatería hasta 18 horas\nmacOS Sonoma',
                'precio': 1999.99,
                'estado': 'disponible',
                'destacado': True,
                'fecha_lanzamiento': datetime.date(2023, 11, 7),
            },
            {
                'nombre': 'Samsung Galaxy S24 Ultra',
                'slug': 'samsung-galaxy-s24-ultra',
                'categoria': 'smartphones',
                'marca': 'Samsung',
                'descripcion': 'El buque insignia de Samsung con IA integrada y cámara de 200 MP.',
                'especificaciones': 'Snapdragon 8 Gen 3\n12 GB RAM\n256 GB almacenamiento\nCámara 200 MP\nPantalla 6.8" Dynamic AMOLED 2X\nBatería 5000 mAh',
                'precio': 1299.99,
                'estado': 'disponible',
                'destacado': True,
                'fecha_lanzamiento': datetime.date(2024, 1, 17),
            },
            {
                'nombre': 'Sony WH-1000XM5',
                'slug': 'sony-wh-1000xm5',
                'categoria': 'audio',
                'marca': 'Sony',
                'descripcion': 'Los mejores audífonos con cancelación de ruido del mercado.',
                'especificaciones': 'Cancelación de ruido líder\nBatería 30 horas\nBluetooth 5.2\nCarga rápida (3 min = 3 horas)\nCompatible con Sony Headphones Connect',
                'precio': 349.99,
                'estado': 'disponible',
                'destacado': True,
                'fecha_lanzamiento': datetime.date(2022, 5, 12),
            },
            {
                'nombre': 'Dell XPS 15',
                'slug': 'dell-xps-15',
                'categoria': 'laptops',
                'marca': 'Dell',
                'descripcion': 'Laptop premium con pantalla OLED 4K ideal para diseñadores y desarrolladores.',
                'especificaciones': 'Intel Core i9-13900H\n32 GB DDR5\n1 TB NVMe SSD\nNVIDIA RTX 4060 8GB\nPantalla 15.6" OLED 3.5K\nWindows 11 Pro',
                'precio': 2299.99,
                'estado': 'disponible',
                'destacado': False,
                'fecha_lanzamiento': datetime.date(2023, 9, 1),
            },
            {
                'nombre': 'iPad Pro M2 12.9"',
                'slug': 'ipad-pro-m2-129',
                'categoria': 'tablets',
                'marca': 'Apple',
                'descripcion': 'La tablet más avanzada del mundo con chip M2 y pantalla Liquid Retina XDR.',
                'especificaciones': 'Chip Apple M2\n8 GB RAM\n256 GB almacenamiento\nPantalla 12.9" Liquid Retina XDR\nCompatible con Apple Pencil 2\niPadOS 17',
                'precio': 1099.99,
                'estado': 'disponible',
                'destacado': False,
            },
            {
                'nombre': 'Lenovo ThinkPad X1 Carbon Gen 11',
                'slug': 'lenovo-thinkpad-x1-carbon-gen11',
                'categoria': 'laptops',
                'marca': 'Lenovo',
                'descripcion': 'La laptop empresarial más liviana con seguridad ThinkShield.',
                'especificaciones': 'Intel Core i7-1365U\n16 GB LPDDR5\n512 GB SSD\nPantalla 14" IPS 2.8K\nPeso: 1.12 kg\nWindows 11 Pro',
                'precio': 1799.99,
                'estado': 'disponible',
                'destacado': False,
            },
            {
                'nombre': 'Samsung 49" Odyssey G9 Gaming',
                'slug': 'samsung-odyssey-g9-49',
                'categoria': 'gaming',
                'marca': 'Samsung',
                'descripcion': 'Monitor curvo ultrawide para gaming con resolución 5120x1440.',
                'especificaciones': 'Resolución Dual QHD 5120x1440\nTasa de refresco 240Hz\nTiempo de respuesta 1ms\nCurva 1000R\nHDR 2000\nCompatible con G-Sync y FreeSync Premium Pro',
                'precio': 1499.99,
                'estado': 'disponible',
                'destacado': True,
            },
            {
                'nombre': 'Apple iPhone 15 Pro Max',
                'slug': 'iphone-15-pro-max',
                'categoria': 'smartphones',
                'marca': 'Apple',
                'descripcion': 'iPhone con titanio, chip A17 Pro y sistema de cámara profesional.',
                'especificaciones': 'Chip A17 Pro\n8 GB RAM\n256 GB almacenamiento\nCámara 48 MP + 12 MP + 12 MP\nTitanio grado 5\niOS 17',
                'precio': 1199.99,
                'estado': 'disponible',
                'destacado': True,
            },
        ]

        count = 0
        for pd in productos_data:
            if not Producto.objects.filter(slug=pd['slug']).exists():
                Producto.objects.create(
                    nombre=pd['nombre'],
                    slug=pd['slug'],
                    categoria=categorias[pd['categoria']],
                    marca=marcas[pd['marca']],
                    descripcion=pd['descripcion'],
                    especificaciones=pd.get('especificaciones', ''),
                    precio=pd['precio'],
                    estado=pd['estado'],
                    destacado=pd['destacado'],
                    fecha_lanzamiento=pd.get('fecha_lanzamiento'),
                    creado_por=admin_user,
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f'✅ {count} productos creados'))

        # NOTICIAS
        noticias_data = [
            {
                'titulo': 'Apple lanza el chip M4: revolución en silicio',
                'slug': 'apple-lanza-chip-m4',
                'resumen': 'El nuevo chip M4 de Apple promete un 50% más de rendimiento con el doble de eficiencia energética.',
                'contenido': '''Apple ha presentado oficialmente su chip M4, la nueva generación de procesadores ARM diseñados para sus computadores Mac y iPad.

El M4 introduce un CPU de 10 núcleos (4 de rendimiento y 6 de eficiencia) y una GPU de 10 núcleos mejorada, además de un Neural Engine de 16 núcleos capaz de procesar 38 billones de operaciones por segundo.

Esta nueva arquitectura permite ejecutar modelos de inteligencia artificial directamente en el dispositivo, sin necesidad de conexión a la nube, garantizando privacidad total para el usuario.

Los primeros dispositivos con M4 serán el nuevo iPad Pro y la línea de MacBook Pro actualizada, esperados para finales de este año.''',
            },
            {
                'titulo': 'Samsung Galaxy AI: el futuro de los smartphones con IA',
                'slug': 'samsung-galaxy-ai-futuro',
                'resumen': 'Samsung integra inteligencia artificial generativa en toda su línea Galaxy para transformar la experiencia móvil.',
                'contenido': '''Samsung ha presentado Galaxy AI, su plataforma de inteligencia artificial diseñada para transformar la forma en que interactuamos con nuestros teléfonos.

Entre las funciones destacadas se encuentran Circle to Search, que permite buscar cualquier cosa en pantalla con solo rodearlo con el dedo, y Live Translate, que traduce llamadas en tiempo real sin necesidad de conexión a internet.

La función Generative Edit permite editar fotografías utilizando IA generativa, rellenando fondos y recomponiendo imágenes de forma automática.

Samsung ha confirmado que estas funciones estarán disponibles para los Galaxy S24, S23 y Note 20 mediante actualización de software.''',
            },
            {
                'titulo': 'CES 2025: Los gadgets más impresionantes del año',
                'slug': 'ces-2025-gadgets-impresionantes',
                'resumen': 'El Consumer Electronics Show 2025 nos dejó con la boca abierta. Aquí los productos más innovadores presentados.',
                'contenido': '''El CES 2025 celebrado en Las Vegas fue un escaparate de innovaciones tecnológicas sin precedentes.

Entre los productos más destacados estuvo el nuevo procesador AMD Ryzen AI 300, diseñado específicamente para PCs con inteligencia artificial integrada que pueden ejecutar modelos de lenguaje grande localmente.

LG presentó su nueva línea de televisores transparentes OLED que pueden convertirse en espejos cuando están apagados, una solución elegante para espacios modernos.

Sony mostró su visión del entretenimiento del futuro con gafas XR que combinan realidad aumentada y virtual en un dispositivo ultraligero de apenas 80 gramos.

Además, varios fabricantes presentaron robots domésticos con IA capaces de reconocer objetos, entender lenguaje natural y realizar tareas del hogar básicas.''',
            },
        ]

        count = 0
        for nd in noticias_data:
            if not Noticia.objects.filter(slug=nd['slug']).exists():
                Noticia.objects.create(
                    titulo=nd['titulo'],
                    slug=nd['slug'],
                    resumen=nd['resumen'],
                    contenido=nd['contenido'],
                    autor=admin_user,
                    publicada=True,
                    fecha_pub=timezone.now(),
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f'✅ {count} noticias creadas'))

        self.stdout.write('\n' + self.style.SUCCESS('🎉 ¡Datos de demostración creados exitosamente!'))
        self.stdout.write(self.style.WARNING('\n📌 Acceso al admin:'))
        self.stdout.write('   URL: http://localhost:8000/admin/')
        self.stdout.write('   Usuario: admin')
        self.stdout.write('   Contraseña: admin123\n')