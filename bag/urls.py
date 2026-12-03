# "path" liga um endereço (URL) a uma view
from django.urls import path
# Traz o views.py desta pasta (app bag)
from . import views

urlpatterns = [
    # '' = raiz do app. Como o projeto liga este app em 'bag/', vira /bag/
    # name='view_bag' = apelido, usado no HTML com {% url 'view_bag' %}
    path('', views.view_bag, name='view_bag'),
    # (NOVO) /bag/add/5/ -> adiciona o produto 5 à sacola
    path('add/<item_id>/', views.add_to_bag, name='add_to_bag'),
]
