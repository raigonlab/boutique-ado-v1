from django.apps import AppConfig


class CheckoutConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'checkout'

    # (NOVO) ready() roda quando o Django liga o app.
    # Importamos os signals aqui para eles começarem a "escutar"
    def ready(self):
        import checkout.signals
