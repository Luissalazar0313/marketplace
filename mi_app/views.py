from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Product
from .serializers import ProductSerializer

# Create your views here.

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    authentication_classes = []
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Product.objects.all()
        if not queryset.exists():
            # Autopopular con productos iniciales premium si la base de datos está vacía
            products = [
                {
                    "name": "Auriculares Inalámbricos Premium",
                    "description": "Auriculares con cancelación de ruido activa de última generación, sonido de alta resolución y 30 horas de batería continua. Almohadillas ergonómicas ultra suaves para máxima comodidad.",
                    "price": 199.99,
                    "category": "Tecnología",
                    "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&auto=format&fit=crop&q=80",
                    "stock": 15
                },
                {
                    "name": "Reloj Inteligente Fit Pro X",
                    "description": "Monitorea tu salud y tus entrenamientos en tiempo real. Pantalla AMOLED de alta definición, GPS integrado, sensor de ritmo cardíaco, medición de oxígeno en sangre y resistencia al agua 5ATM.",
                    "price": 129.50,
                    "category": "Tecnología",
                    "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&auto=format&fit=crop&q=80",
                    "stock": 8
                },
                {
                    "name": "Teclado Mecánico RGB Pro",
                    "description": "Teclado mecánico ultra silencioso con switches táctiles, retroiluminación RGB totalmente personalizable, cuerpo de aluminio cepillado y distribución de teclas en español. Conexión inalámbrica dual.",
                    "price": 89.99,
                    "category": "Tecnología",
                    "image_url": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=800&auto=format&fit=crop&q=80",
                    "stock": 12
                },
                {
                    "name": "Mochila Impermeable Urbana",
                    "description": "Diseño ergonómico y compartimentos inteligentes ideales para tu laptop, tablet y accesorios diarios. Material impermeable de alta resistencia y puerto USB de carga externa integrado.",
                    "price": 59.99,
                    "category": "Accesorios",
                    "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=800&auto=format&fit=crop&q=80",
                    "stock": 20
                },
                {
                    "name": "Zapatillas de Running UltraGrip",
                    "description": "Zapatillas de running de alto rendimiento con suela amortiguadora de impacto reactivo. Diseñadas con malla transpirable que se adapta a tu pie como un calcetín para mayor flexibilidad.",
                    "price": 145.00,
                    "category": "Moda",
                    "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&auto=format&fit=crop&q=80",
                    "stock": 5
                }
            ]
            for p in products:
                Product.objects.create(**p)
            queryset = Product.objects.all()
        return queryset.order_by('-id')

def home_view(request):
    """
    Vista principal que sirve el frontend Single Page Application (SPA).
    """
    return render(request, 'mi_app/index.html')
