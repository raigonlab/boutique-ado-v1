# forms = ferramentas do Django para criar formulários
from django import forms
from .models import Order


# MODELFORM = um formulário criado AUTOMATICAMENTE a partir de um modelo (Order)
class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        # Só estes campos aparecem para o cliente preencher
        # (número, data e totais são gerados sozinhos)
        fields = ('full_name', 'email', 'phone_number',
                  'street_address1', 'street_address2',
                  'town_or_city', 'postcode', 'country',
                  'county',)

    # __init__ = roda quando o formulário é CRIADO. Aqui personalizamos a aparência
    def __init__(self, *args, **kwargs):
        """
        Add placeholders and classes, remove auto-generated
        labels and set autofocus on first field
        """
        # Primeiro, cria o formulário do jeito padrão do Django
        super().__init__(*args, **kwargs)

        # Textos de exemplo (placeholder) que aparecem dentro de cada campo
        placeholders = {
            'full_name': 'Full Name',
            'email': 'Email Address',
            'phone_number': 'Phone Number',
            'country': 'Country',
            'postcode': 'Postal Code',
            'town_or_city': 'Town or City',
            'street_address1': 'Street Address 1',
            'street_address2': 'Street Address 2',
            'county': 'County',
        }

        # autofocus = o cursor já começa piscando no campo "Full Name"
        self.fields['full_name'].widget.attrs['autofocus'] = True

        # Para cada campo do formulário...
        for field in self.fields:
            # Campo obrigatório ganha um " *" no placeholder
            if self.fields[field].required:
                placeholder = f'{placeholders[field]} *'
            else:
                placeholder = placeholders[field]
            self.fields[field].widget.attrs['placeholder'] = placeholder
            # Classe CSS para deixar os campos com o visual do Stripe
            self.fields[field].widget.attrs['class'] = 'stripe-style-input'
            # Tira o rótulo (label) de cima do campo: o placeholder já explica
            self.fields[field].label = False
