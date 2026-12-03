# uuid = gera códigos aleatórios únicos (usado para o número do pedido)
import uuid

from django.db import models
# Sum = soma valores de vários registros direto no banco
from django.db.models import Sum
# settings = para ler o valor do frete grátis e a % do frete (settings.py)
from django.conf import settings

# Produto, para ligar cada item do pedido a um produto
from products.models import Product


# PEDIDO: os dados de quem comprou + os totais
class Order(models.Model):
    # Número do pedido. editable=False = não aparece para edição no admin (é gerado sozinho)
    order_number = models.CharField(max_length=32, null=False, editable=False)
    # Dados do cliente. null=False, blank=False = OBRIGATÓRIO
    full_name = models.CharField(max_length=50, null=False, blank=False)
    email = models.EmailField(max_length=254, null=False, blank=False)
    phone_number = models.CharField(max_length=20, null=False, blank=False)
    # Endereço. null=True, blank=True = OPCIONAL
    country = models.CharField(max_length=40, null=False, blank=False)
    postcode = models.CharField(max_length=20, null=True, blank=True)
    town_or_city = models.CharField(max_length=40, null=False, blank=False)
    street_address1 = models.CharField(max_length=80, null=False, blank=False)
    street_address2 = models.CharField(max_length=80, null=True, blank=True)
    county = models.CharField(max_length=80, null=True, blank=True)
    # auto_now_add=True = grava a data/hora sozinho quando o pedido é criado
    date = models.DateTimeField(auto_now_add=True)
    # Valores em dinheiro (calculados automaticamente)
    delivery_cost = models.DecimalField(max_digits=6, decimal_places=2, null=False, default=0)
    order_total = models.DecimalField(max_digits=10, decimal_places=2, null=False, default=0)
    grand_total = models.DecimalField(max_digits=10, decimal_places=2, null=False, default=0)

    # (NOVO) O "_" no começo do nome = método "privado", só usado aqui dentro da classe
    def _generate_order_number(self):
        """
        Generate a random, unique order number using UUID
        """
        # uuid4().hex = código aleatório de 32 letras/números. .upper() = MAIÚSCULAS
        return uuid.uuid4().hex.upper()

    # (NOVO) Recalcula os totais do pedido toda vez que um item é adicionado
    def update_total(self):
        """
        Update grand total each time a line item is added,
        accounting for delivery costs.
        """
        # Soma o lineitem_total de TODOS os itens deste pedido
        self.order_total = self.lineitems.aggregate(Sum('lineitem_total'))['lineitem_total__sum']
        # Abaixo do valor do frete grátis: frete = % do total. Senão: frete 0
        if self.order_total < settings.FREE_DELIVERY_THRESHOLD:
            self.delivery_cost = self.order_total * settings.STANDARD_DELIVERY_PERCENTAGE / 100
        else:
            self.delivery_cost = 0
        self.grand_total = self.order_total + self.delivery_cost
        self.save()

    # (NOVO) Substitui o "save" padrão do Django
    def save(self, *args, **kwargs):
        """
        Override the original save method to set the order number
        if it hasn't been set already.
        """
        # Se o pedido ainda não tem número, gera um
        if not self.order_number:
            self.order_number = self._generate_order_number()
        # super().save = depois, chama o save ORIGINAL do Django para gravar no banco
        super().save(*args, **kwargs)

    # Como o pedido aparece no admin: pelo número
    def __str__(self):
        return self.order_number


# ITEM DO PEDIDO: cada linha do pedido (produto + tamanho + quantidade)
class OrderLineItem(models.Model):
    # A qual pedido este item pertence.
    # CASCADE = se apagar o pedido, apaga os itens dele também
    # related_name='lineitems' = do pedido, acessamos os itens com order.lineitems
    order = models.ForeignKey(Order, null=False, blank=False, on_delete=models.CASCADE, related_name='lineitems')
    product = models.ForeignKey(Product, null=False, blank=False, on_delete=models.CASCADE)
    product_size = models.CharField(max_length=2, null=True, blank=True)  # XS, S, M, L, XL
    quantity = models.IntegerField(null=False, blank=False, default=0)
    # Total da linha (preço x quantidade), calculado sozinho
    lineitem_total = models.DecimalField(max_digits=6, decimal_places=2, null=False, blank=False, editable=False)

    # (NOVO) Antes de gravar, calcula o total da linha
    def save(self, *args, **kwargs):
        """
        Override the original save method to set the lineitem total
        and update the order total.
        """
        self.lineitem_total = self.product.price * self.quantity
        super().save(*args, **kwargs)

    # Como o item aparece no admin. Ex: "SKU pp5001340155 on order 3F2A..."
    def __str__(self):
        return f'SKU {self.product.sku} on order {self.order.order_number}'
