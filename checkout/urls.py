# "path" liga um endereço (URL) a uma view
from django.urls import path
from . import views

urlpatterns = [
    # /checkout/ -> página de finalizar compra
    path('', views.checkout, name='checkout'),
]
