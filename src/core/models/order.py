from django.db import models

class Order(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    value = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    # REMOVA a classe Meta com permissões customizadas
    # O Django já cria automaticamente: add_order, change_order, delete_order, view_order