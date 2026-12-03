# render = monta a página / redirect = manda o visitante para outro endereço
from django.shortcuts import render, redirect

# Create your views here.


# View da sacola: só mostra a página bag.html.
# Os itens da sacola NÃO vêm daqui: vêm do "context processor" bag_contents
# (bag/contexts.py), que roda em TODAS as páginas automaticamente
def view_bag(request):
    """ A view that renders the bag contents page """

    return render(request, 'bag/bag.html')


# Adiciona um produto à sacola.
# item_id = número do produto, que vem no endereço (/bag/add/5/)
def add_to_bag(request, item_id):
    """ Add a quantity of the specified product to the shopping bag """

    # request.POST = dados enviados pelo formulário (method="POST")
    # Quantidade escolhida. int() transforma o texto "2" no número 2
    quantity = int(request.POST.get('quantity'))
    # Para onde voltar depois (a própria página do produto)
    redirect_url = request.POST.get('redirect_url')

    # (NOVO) Tamanho escolhido. Começa vazio (None);
    # só existe se o produto tem tamanhos (a caixa "Size" estava no formulário)
    size = None
    if 'product_size' in request.POST:
        size = request.POST['product_size']

    # SESSÃO = uma "memória" que o Django guarda para cada visitante
    # entre uma página e outra. Pegue a sacola da sessão;
    # se ainda não existir, comece com um dicionário vazio {}
    bag = request.session.get('bag', {})

    # (NOVO) PRODUTO COM TAMANHO
    # Formato: {'5': {'items_by_size': {'m': 1, 'l': 2}}}
    if size:
        # O produto já está na sacola?
        if item_id in list(bag.keys()):
            # E esse TAMANHO já está? Soma a quantidade
            if size in bag[item_id]['items_by_size'].keys():
                bag[item_id]['items_by_size'][size] += quantity
            # Tamanho novo para esse produto? Adiciona o tamanho
            else:
                bag[item_id]['items_by_size'][size] = quantity
        # Produto novo na sacola: cria o "pacote" com o tamanho
        else:
            bag[item_id] = {'items_by_size': {size: quantity}}

    # PRODUTO SEM TAMANHO (como antes)
    # Formato: {'12': 2}
    else:
        # Se o produto JÁ está na sacola, soma a quantidade...
        if item_id in list(bag.keys()):
            bag[item_id] += quantity
        # ...senão, coloca ele com a quantidade escolhida
        else:
            bag[item_id] = quantity

    # Guarde a sacola atualizada de volta na sessão
    request.session['bag'] = bag
    # Volte para a página de onde veio
    return redirect(redirect_url)
