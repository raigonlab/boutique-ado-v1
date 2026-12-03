# render = monta a página / redirect = manda para outro endereço
# reverse = transforma o apelido da URL no endereço real
from django.shortcuts import render, redirect, reverse
# messages = toasts
from django.contrib import messages
# O formulário do pedido que criamos em forms.py
from .forms import OrderForm


# Página de checkout (finalizar compra)
def checkout(request):
    # Pega a sacola da sessão
    bag = request.session.get('bag', {})
    # Sacola vazia? Não tem o que comprar: avisa e volta para os produtos
    if not bag:
        messages.error(request, "There's nothing in your bag at the moment")
        return redirect(reverse('products'))

    # Cria um formulário de pedido vazio para o cliente preencher
    order_form = OrderForm()
    template = 'checkout/checkout.html'
    context = {
        'order_form': order_form,
    }

    return render(request, template, context)
