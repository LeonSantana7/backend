# src/core/serializers/auth.py
from rest_framework import serializers
from ..models import CustomUser, Role

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ('name',) # Apenas o nome do cargo nos interessa

class UserSerializer(serializers.ModelSerializer):
    # Usamos o RoleSerializer aninhado para mostrar os detalhes do cargo.
    # read_only=True porque o cargo é gerenciado separadamente.
    role = RoleSerializer(read_only=True)

    class Meta:
        model = CustomUser
        # Expondo os campos do nosso CustomUser.
        fields = ('id', 'username', 'email', 'role', 'is_staff')