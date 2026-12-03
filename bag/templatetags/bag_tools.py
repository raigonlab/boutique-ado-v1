# template = ferramentas do Django para criar coisas novas para os templates
from django import template

# "Cartório" onde registramos nossos filtros personalizados
register = template.Library()


# FILTRO PERSONALIZADO: no HTML usamos assim:  {{ preco | calc_subtotal:quantidade }}
# O valor antes do "|" vira "price" e o valor depois do ":" vira "quantity"
@register.filter(name='calc_subtotal')
def calc_subtotal(price, quantity):
    # Subtotal = preço x quantidade
    return price * quantity
