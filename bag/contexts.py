# Decimal = número decimal "exato", ideal para dinheiro (evita erros de arredondamento)
from decimal import Decimal
# settings = acesso às configurações do projeto (settings.py)
from django.conf import settings
# get_object_or_404 = busca UM item no banco; se não existir, erro 404
from django.shortcuts import get_object_or_404
# O modelo Product, para buscar os dados de cada produto da sacola
from products.models import Product


# CONTEXT PROCESSOR: uma função que roda em TODAS as páginas.
# O que ela devolver fica disponível em QUALQUER template
# (por isso o header consegue mostrar o total da sacola em todo lugar).
# Ela é registrada em settings.py, em TEMPLATES > context_processors.
def bag_contents(request):

    bag_items = []      # lista dos itens da sacola
    total = 0           # soma dos preços dos itens
    product_count = 0   # quantos produtos tem na sacola

    # Pegue a sacola guardada na sessão.
    # (NOVO) A sacola agora tem DOIS formatos de item:
    #   produto SEM tamanho:  '12': 2                              (só a quantidade)
    #   produto COM tamanho:  '5': {'items_by_size': {'m': 1, 'l': 2}}
    bag = request.session.get('bag', {})

    # Para cada item da sacola (id do produto + dados dele)...
    for item_id, item_data in bag.items():

        # isinstance(x, int) = "x é um número inteiro?"
        # Se SIM, é um produto SEM tamanho (item_data é só a quantidade)
        if isinstance(item_data, int):
            product = get_object_or_404(Product, pk=item_id)
            total += item_data * product.price
            product_count += item_data
            bag_items.append({
                'item_id': item_id,
                'quantity': item_data,
                'product': product,
            })

        # Se NÃO, é um produto COM tamanho (item_data é um dicionário)
        else:
            product = get_object_or_404(Product, pk=item_id)
            # Para cada tamanho escolhido desse produto, vira uma linha na sacola
            for size, quantity in item_data['items_by_size'].items():
                total += quantity * product.price
                product_count += quantity
                bag_items.append({
                    'item_id': item_id,
                    'quantity': quantity,
                    'product': product,
                    'size': size,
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
