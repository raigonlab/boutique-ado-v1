from django.shortcuts import render

# Create your views here.


# View da sacola: só mostra a página bag.html.
# Os itens da sacola NÃO vêm daqui: vêm do "context processor" bag_contents
# (bag/contexts.py), que roda em TODAS as páginas automaticamente
def view_bag(request):
    """ A view that renders the bag contents page """

    return render(request, 'bag/bag.html')
