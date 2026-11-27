from django.urls import path

from . import views
from . import api_views

app_name = 'tienda'

urlpatterns = [
    path('', views.index, name='index'),
    path('producto/<int:producto_id>/', views.producto, name='producto'),
    path('categoria/<int:categoria_id>/', views.categoria, name='categoria'),

    # API REST (vistas genéricas)
    path('api/categorias/', api_views.CategoriaListCreateView.as_view(), name='api-categorias'),
    path('api/categorias/<int:pk>/', api_views.CategoriaDetailView.as_view(), name='api-categoria-detalle'),
    path('api/productos/', api_views.ProductoListCreateView.as_view(), name='api-productos'),
    path('api/productos/<int:pk>/', api_views.ProductoDetailView.as_view(), name='api-producto-detalle'),
]