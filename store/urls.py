from django.urls import path
from .views import (HomeView, ProductoDetailView, ProductoCreateView,
                    ProductoUpdateView, ProductoDeleteView, registro_view)
from .views import comprar_producto

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('producto/<int:pk>/', ProductoDetailView.as_view(), name='producto_detail'),
    path('producto/add/', ProductoCreateView.as_view(), name='producto_add'),
    path('producto/<int:pk>/edit/', ProductoUpdateView.as_view(), name='producto_edit'),
    path('producto/<int:pk>/delete/', ProductoDeleteView.as_view(), name='producto_delete'),

    path('register/', registro_view, name='register'),   
    # login/logout vienen de django.contrib.auth.urls con las rutas:
    # /accounts/login/  /accounts/logout/ /accounts/password_change/ ...
]

urlpatterns += [
    path('producto/<int:pk>/comprar/', comprar_producto, name='producto_comprar'),
]