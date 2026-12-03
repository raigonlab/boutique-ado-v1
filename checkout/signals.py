# SIGNALS = "avisos" que o Django dispara quando algo acontece no banco
# post_save = DEPOIS de salvar / post_delete = DEPOIS de apagar
from django.db.models.signals import post_save, post_delete
# receiver = decorador que liga uma função a um aviso
from django.dispatch import receiver

from .models import OrderLineItem


# Toda vez que um ITEM DO PEDIDO for salvo (criado ou alterado)...
@receiver(post_save, sender=OrderLineItem)
def update_on_save(sender, instance, created, **kwargs):
    """
    Update order total on lineitem update/create
    """
    # ...recalcula os totais do pedido dele
    # instance = o item que acabou de ser salvo
    instance.order.update_total()


# Toda vez que um ITEM DO PEDIDO for apagado...
# (No vídeo, esta função tem o nome errado "update_on_save"; o instrutor
#  corrige depois. Aqui já está com o nome certo: update_on_delete)
@receiver(post_delete, sender=OrderLineItem)
def update_on_delete(sender, instance, **kwargs):
    """
    Update order total on lineitem delete
    """
    # ...recalcula os totais do pedido também
    instance.order.update_total()
