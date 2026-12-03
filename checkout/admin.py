from django.contrib import admin
from .models import Order, OrderLineItem


# INLINE = mostra os itens do pedido DENTRO da página do pedido no admin,
# em formato de tabela (TabularInline)
class OrderLineItemAdminInline(admin.TabularInline):
    model = OrderLineItem
    # Só leitura: o total da linha é calculado, não se digita
    readonly_fields = ('lineitem_total',)


# Como o pedido (Order) aparece no admin
class OrderAdmin(admin.ModelAdmin):
    # Coloca a tabela de itens dentro do pedido
    inlines = (OrderLineItemAdminInline,)

    # Campos que só podem ser LIDOS (são gerados/calculados automaticamente)
    readonly_fields = ('order_number', 'date',
                       'delivery_cost', 'order_total',
                       'grand_total',)

    # Ordem em que os campos aparecem no formulário do admin
    fields = ('order_number', 'date', 'full_name',
              'email', 'phone_number', 'country',
              'postcode', 'town_or_city', 'street_address1',
              'street_address2', 'county', 'delivery_cost',
              'order_total', 'grand_total',)

    # Colunas na LISTA de pedidos
    list_display = ('order_number', 'date', 'full_name',
                    'order_total', 'delivery_cost',
                    'grand_total',)

    # Mais recentes primeiro ("-" = decrescente)
    ordering = ('-date',)


admin.site.register(Order, OrderAdmin)
