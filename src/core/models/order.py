from django.db import models

class Order(models.Model):
    """
    Representa um pedido no sistema.
    As permissões customizadas são definidas no Meta.
    """
    STATUS_CHOICES = [
        ('draft', 'Rascunho'),
        ('confirmed', 'Confirmado'),
        ('shipped', 'Enviado'),
    ]

    title = models.CharField(max_length=200, help_text="Um título breve para o pedido.")
    description = models.TextField(blank=True, help_text="Descrição detalhada do pedido.")
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Pedido #{self.id} - {self.title}"

    class Meta:
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'
        ordering = ['-created_at']
        permissions = (
            ('order_list', 'Pode listar pedidos'),
            ('order_detail', 'Pode ver detalhes do pedido'),
            ('order_create', 'Pode criar pedidos'),
            ('order_update', 'Pode atualizar pedidos'),
            ('order_delete', 'Pode deletar pedidos'),
        )