from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework import status
from core.services.user import permission_required

class OrderViewSet(ViewSet):
    """
    ViewSet para recursos protegidos por permissões.
    """

    @permission_required("list")
    def list(self, request):
        # Sua lógica de listagem aqui
        return Response({"message": "Lista de recursos"}, status=status.HTTP_200_OK)

    @permission_required("detail")
    def retrieve(self, request, pk=None):
        return Response({"message": f"Detalhe do recurso {pk}"}, status=status.HTTP_200_OK)

    @permission_required("create")
    def create(self, request):
        return Response({"message": "Recurso criado"}, status=status.HTTP_201_CREATED)

    @permission_required("update")
    def update(self, request, pk=None):
        return Response({"message": f"Recurso {pk} atualizado"}, status=status.HTTP_200_OK)

    @permission_required("delete")
    def destroy(self, request, pk=None):
        return Response({"message": f"Recurso {pk} deletado"}, status=status.HTTP_200_OK)
    