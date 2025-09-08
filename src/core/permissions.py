# src/core/permissions.py
from rest_framework import permissions, exceptions

class ResourcePermission(permissions.BasePermission):
    """
    Classe de permissão customizada do DRF.

    Ela verifica se o usuário autenticado tem a permissão necessária
    para a ação que está tentando executar no ViewSet.

    Como usar em um ViewSet:
        permission_classes = [ResourcePermission]
        permission_resource = 'order' # O nome base da permissão
    """
    # Mapeia a 'action' do ViewSet para o sufixo da permissão
    action_map = {
        'list': 'list',          # GET /orders/
        'retrieve': 'detail',    # GET /orders/{id}/
        'create': 'create',        # POST /orders/
        'update': 'update',        # PUT /orders/{id}/
        'partial_update': 'update',# PATCH /orders/{id}/
        'destroy': 'delete',       # DELETE /orders/{id}/
    }

    def has_permission(self, request, view):
        # Se o ViewSet não definir 'permission_resource', permite o acesso.
        resource = getattr(view, 'permission_resource', None)
        if not resource:
            return True

        # Obtém a ação atual (ex: 'list', 'create')
        action = getattr(view, 'action', None)
        if not action:
            return True

        # Converte a ação para o sufixo da permissão (ex: 'retrieve' -> 'detail')
        permission_suffix = self.action_map.get(action)
        if not permission_suffix:
            return True # Ação não mapeada, permite por padrão

        # Monta o nome completo da permissão (ex: 'core.order_list')
        app_label = getattr(view, 'permission_app_label', 'core')
        perm_codename = f"{app_label}.{resource}_{permission_suffix}"

        # 1. Verifica se o usuário está autenticado
        if not request.user or not request.user.is_authenticated:
            # Retorna 401 para usuário não autenticado
            raise exceptions.NotAuthenticated(detail='Autenticação necessária.')

        # 2. Verifica se o usuário autenticado tem a permissão
        if not request.user.has_perm(perm_codename):
            # Retorna 403 para usuário sem permissão (padrão HTTP correto)
            raise exceptions.PermissionDenied(detail='Você não tem permissão para executar esta ação.')

        # Se passou em ambas as checagens, permite o acesso.
        return True