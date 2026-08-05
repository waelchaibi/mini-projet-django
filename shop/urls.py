from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('catalogue/', views.catalogue, name='catalogue'),
    path('produit/<int:pk>/', views.product_detail, name='product_detail'),
]
