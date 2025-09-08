# src/core/views/orders.py
from rest_framework import viewsets, permissions
from core.models import Order
from core.serializers.order import OrderSerializer
from core.permissions import ResourcePermission # Importamos nossa classe

class OrderViewSet(viewsets.ModelViewSet):
    """
    API endpoint que permite que os pedidos sejam visualizados ou editados.
    """
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    # ⚙️ MÁGICA ACONTECENDO AQUI ⚙️
    # 1. Autenticação é necessária para qualquer acesso.
    permission_classes = [permissions.IsAuthenticated, ResourcePermission]

    # 2. Define o nome base para a nossa classe de permissão.
    # Ela vai procurar por 'core.order_list', 'core.order_create', etc.
    permission_resource = 'order'