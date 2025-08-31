from django.db import models

class Role(models.Model):
    """
    Representa um cargo ou função no sistema, ao qual um usuário pode ser associado.
    Ex: 'Administrador', 'Usuário Comum'.
    """
    name = models.CharField(max_length=100, unique=True, verbose_name="Nome do Cargo")
    description = models.TextField(blank=True, null=True, verbose_name="Descrição")

    class Meta:
        verbose_name = "Cargo"
        verbose_name_plural = "Cargos"
        ordering = ['name']

    def __str__(self):
        return self.name