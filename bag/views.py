# render = monta a página / redirect = manda o visitante para outro endereço
# reverse = transforma o apelido da URL ('view_bag') no endereço ('/bag/')
# HttpResponse = uma resposta "crua", só com um código de status (200 = ok, 500 = erro)
# (NOVO) get_object_or_404 = busca UM item no banco; se não existir, erro 404
from django.shortcuts import render, redirect, reverse, HttpResponse, get_object_or_404
# messages = as mensagens que viram toasts na tela
from django.contrib import messages

# O modelo Product, para mostrar o NOME do produto nas mensagens
from products.models import Product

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

    # Busca o produto no banco (para usar o nome dele nas mensagens).
    # (NOVO) get_object_or_404: se o produto não existir, mostra 404 em vez de quebrar
    product = get_object_or_404(Product, pk=item_id)

    # request.POST = dados enviados pelo formulário (method="POST")
    # Quantidade escolhida. int() transforma o texto "2" no número 2
    quantity = int(request.POST.get('quantity'))
    # Para onde voltar depois (a própria página do produto)
    redirect_url = request.POST.get('redirect_url')

    # Tamanho escolhido. Começa vazio (None);
    # só existe se o produto tem tamanhos (a caixa "Size" estava no formulário)
    size = None
    if 'product_size' in request.POST:
        size = request.POST['product_size']

    # SESSÃO = uma "memória" que o Django guarda para cada visitante
    # entre uma página e outra. Pegue a sacola da sessão;
    # se ainda não existir, comece com um dicionário vazio {}
    bag = request.session.get('bag', {})

    # PRODUTO COM TAMANHO
    # Formato: {'5': {'items_by_size': {'m': 1, 'l': 2}}}
    if size:
        # O produto já está na sacola?
        if item_id in list(bag.keys()):
            # E esse TAMANHO já está? Soma a quantidade
            if size in bag[item_id]['items_by_size'].keys():
                bag[item_id]['items_by_size'][size] += quantity
                # (NOVO) .upper() = deixa em MAIÚSCULAS (m -> M)
                messages.success(request, f'Updated size {size.upper()} {product.name} quantity to {bag[item_id]["items_by_size"][size]}')
            # Tamanho novo para esse produto? Adiciona o tamanho
            else:
                bag[item_id]['items_by_size'][size] = quantity
                messages.success(request, f'Added size {size.upper()} {product.name} to your bag')
        # Produto novo na sacola: cria o "pacote" com o tamanho
        else:
            bag[item_id] = {'items_by_size': {size: quantity}}
            messages.success(request, f'Added size {size.upper()} {product.name} to your bag')

    # PRODUTO SEM TAMANHO
    # Formato: {'12': 2}
    else:
        # Se o produto JÁ está na sacola, soma a quantidade...
        if item_id in list(bag.keys()):
            bag[item_id] += quantity
            messages.success(request, f'Updated {product.name} quantity to {bag[item_id]}')
        # ...senão, coloca ele com a quantidade escolhida
        else:
            bag[item_id] = quantity
            # Mensagem verde de sucesso. f'...' = texto com variáveis dentro de {}
            messages.success(request, f'Added {product.name} to your bag')

    # Guarde a sacola atualizada de volta na sessão
    request.session['bag'] = bag
    # Volte para a página de onde veio
    return redirect(redirect_url)


# Muda a quantidade de um item da sacola (botão "Update")
def adjust_bag(request, item_id):
    """ Adjust the quantity of the specified product to the specified amount """

    # (NOVO) Produto, para usar o nome nas mensagens
    product = get_object_or_404(Product, pk=item_id)

    # Nova quantidade digitada na sacola
    quantity = int(request.POST.get('quantity'))
    # Tamanho (se o produto tiver)
    size = None
    if 'product_size' in request.POST:
        size = request.POST['product_size']
    bag = request.session.get('bag', {})

    # PRODUTO COM TAMANHO
    if size:
        if quantity > 0:
            # Troca a quantidade daquele tamanho pela nova (não soma: SUBSTITUI)
            bag[item_id]['items_by_size'][size] = quantity
            messages.success(request, f'Updated size {size.upper()} {product.name} quantity to {bag[item_id]["items_by_size"][size]}')
        else:
            # Quantidade 0 = apaga aquele tamanho (del = apagar)
            del bag[item_id]['items_by_size'][size]
            # Se o produto ficou sem nenhum tamanho, tira o produto inteiro
            if not bag[item_id]['items_by_size']:
                bag.pop(item_id)
            messages.success(request, f'Removed size {size.upper()} {product.name} from your bag')
    # PRODUTO SEM TAMANHO
    else:
        if quantity > 0:
            bag[item_id] = quantity
            messages.success(request, f'Updated {product.name} quantity to {bag[item_id]}')
        else:
            # .pop = tira o item do dicionário
            bag.pop(item_id)
            messages.success(request, f'Removed {product.name} from your bag')

    request.session['bag'] = bag
    # Volta para a página da sacola
    return redirect(reverse('view_bag'))


# Tira um item da sacola (link "Remove").
# É chamada pelo JavaScript ($.post), por isso responde só com um código de status
def remove_from_bag(request, item_id):
    """ Remove the item from the shopping bag """

    # (NOVO) Produto, para usar o nome nas mensagens
    product = get_object_or_404(Product, pk=item_id)

    # try / except = "tente fazer isso; se der QUALQUER erro, faça aquilo"
    try:
        size = None
        if 'product_size' in request.POST:
            size = request.POST['product_size']
        bag = request.session.get('bag', {})

        if size:
            # Apaga só aquele tamanho...
            del bag[item_id]['items_by_size'][size]
            # ...e se não sobrou nenhum, tira o produto
            if not bag[item_id]['items_by_size']:
                bag.pop(item_id)
            messages.success(request, f'Removed size {size.upper()} {product.name} from your bag')
        else:
            bag.pop(item_id)
            messages.success(request, f'Removed {product.name} from your bag')

        request.session['bag'] = bag
        # 200 = "deu certo" -> o JavaScript recarrega a página
        return HttpResponse(status=200)

    # "e" = o erro que aconteceu
    except Exception as e:
        # (NOVO) Toast vermelho com o erro
        messages.error(request, f'Error removing item: {e}')
        # 500 = "deu erro no servidor"
        return HttpResponse(status=500)
