# Decimal = número decimal "exato", ideal para dinheiro (evita erros de arredondamento)
from decimal import Decimal
# settings = acesso às configurações do projeto (settings.py)
from django.conf import settings
# (NOVO) get_object_or_404 = busca UM item no banco; se não existir, erro 404
from django.shortcuts import get_object_or_404
# (NOVO) O modelo Product, para buscar os dados de cada produto da sacola
from products.models import Product


# CONTEXT PROCESSOR: uma função que roda em TODAS as páginas.
# O que ela devolver fica disponível em QUALQUER template
# (por isso o header consegue mostrar o total da sacola em todo lugar).
# Ela é registrada em settings.py, em TEMPLATES > context_processors.
def bag_contents(request):

    bag_items = []      # lista dos itens da sacola (por enquanto vazia)
    total = 0           # soma dos preços dos itens
    product_count = 0   # quantos produtos tem na sacola

    # (NOVO) Pegue a sacola guardada na sessão. Ex: {'5': 2, '12': 1}
    bag = request.session.get('bag', {})

    # (NOVO) Para cada par (id do produto, quantidade) da sacola...
    for item_id, quantity in bag.items():
        # ...busque o produto no banco...
        product = get_object_or_404(Product, pk=item_id)
        # ...some ao total: quantidade x preço...
        total += quantity * product.price
        # ...conte os itens...
        product_count += quantity
        # ...e coloque na lista um "pacotinho" com tudo que o HTML precisa
        bag_items.append({
            'item_id': item_id,
            'quantity': quantity,
            'product': product,
        })

    # Se o total for MENOR que o valor para frete grátis (50)...
    if total < settings.FREE_DELIVERY_THRESHOLD:
        # ...frete = 10% do total
        delivery = total * Decimal(settings.STANDARD_DELIVERY_PERCENTAGE / 100)
        # ...e quanto falta para ganhar frete grátis
        free_delivery_delta = settings.FREE_DELIVERY_THRESHOLD - total
    else:
        # Senão, frete grátis e não falta nada
        delivery = 0
        free_delivery_delta = 0

    # Total final = frete + produtos
    grand_total = delivery + total

    # A "mochila" que vai para TODAS as páginas
    context = {
        'bag_items': bag_items,
        'total': total,
        'product_count': product_count,
        'delivery': delivery,
        'free_delivery_delta': free_delivery_delta,
        'free_delivery_threshold': settings.FREE_DELIVERY_THRESHOLD,
        'grand_total': grand_total,
    }

    return context
