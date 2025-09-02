from core.models.user import OrderPermission
from functools import wraps
from rest_framework.response import Response
from rest_framework import status

def has_permission(user, action: str) -> bool:
    """
    Verifica se o usuário tem permissão para a ação especificada.
    Action pode ser: 'list', 'detail', 'create', 'update', 'delete'
    """
    try:
        perm = OrderPermission.objects.get(user=user)
    except OrderPermission.DoesNotExist:
        return False

    return getattr(perm, f"can_{action}", False)

def permission_required(action):
    """
    Decorator para views que exige permissão específica.
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(self, request, *args, **kwargs):
            if not request.user.is_authenticated:
                return Response({"detail": "Não autenticado"}, status=status.HTTP_401_UNAUTHORIZED)
            
            if not has_permission(request.user, action):
                return Response({"detail": "Não autorizado"}, status=status.HTTP_401_UNAUTHORIZED)
            
            return view_func(self, request, *args, **kwargs)
        return _wrapped_view
    return decorator