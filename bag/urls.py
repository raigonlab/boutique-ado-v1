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
    # (NOVO) /bag/adjust/5/ -> muda a quantidade do produto 5
    path('adjust/<item_id>/', views.adjust_bag, name='adjust_bag'),
    # (NOVO) /bag/remove/5/ -> tira o produto 5 da sacola
    path('remove/<item_id>/', views.remove_from_bag, name='remove_from_bag'),
]
