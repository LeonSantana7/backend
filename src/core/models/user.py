# src/core/models/user.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from .role import Role

class CustomUser(AbstractUser):
    """
    Modelo de usuário customizado que estende o AbstractUser do Django.
    Isso nos permite usar todo o sistema de autenticação robusto do Django
    enquanto adicionamos nossos próprios campos, como o de 'role'.
    """
    # Removemos campos que não usaremos para simplificar
    first_name = None
    last_name = None

    # Nosso campo customizado para associar o usuário a um cargo.
    # on_delete=models.SET_NULL: Se um cargo for deletado, o usuário associado
    # não será deletado, apenas seu campo 'role' ficará nulo.
    role = models.ForeignKey(
        Role,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Cargo"
    )

    def __str__(self):
        return self.username