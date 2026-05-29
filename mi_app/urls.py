from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, home_view

# Configurar el router de DRF para endpoints de productos
router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')

urlpatterns = [
    # API endpoints
    path('api/', include(router.urls)),
    
    # Frontend SPA
    path('', home_view, name='home'),
]
