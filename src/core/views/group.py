from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from ..serializers.group import GroupSerializer, PermissionSerializer  # Importar corretamente
from ..models.order import Order

class GroupListView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get(self, request):
        groups = Group.objects.all()
        serializer = GroupSerializer(groups, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.has_perm('auth.add_group'):
            return Response({'detail': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        serializer = GroupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class GroupDetailView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get(self, request, pk):
        try:
            group = Group.objects.get(pk=pk)
        except Group.DoesNotExist:
            return Response({'detail': 'Group not found.'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = GroupSerializer(group)
        return Response(serializer.data)

    def put(self, request, pk):
        if not request.user.has_perm('auth.change_group'):
            return Response({'detail': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        try:
            group = Group.objects.get(pk=pk)
        except Group.DoesNotExist:
            return Response({'detail': 'Group not found.'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = GroupSerializer(group, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        if not request.user.has_perm('auth.delete_group'):
            return Response({'detail': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        try:
            group = Group.objects.get(pk=pk)
        except Group.DoesNotExist:
            return Response({'detail': 'Group not found.'}, status=status.HTTP_404_NOT_FOUND)
        
        group.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class PermissionListView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get(self, request):
        permissions = Permission.objects.all()
        # Filtrar para mostrar apenas permissões relevantes se desejar
        serializer = PermissionSerializer(permissions, many=True)  # Corrigido aqui
        return Response(serializer.data)

class SetupDefaultGroupsView(APIView):
    permission_classes = [IsAuthenticated, IsAdminUser]

    def post(self, request):
        # Criar grupo Viewers
        viewers_group, created = Group.objects.get_or_create(name='Viewers')
        
        # Obter permissões de visualização
        content_type = ContentType.objects.get_for_model(Order)
        view_permission = Permission.objects.get(
            content_type=content_type,
            codename='view_order'  # Usando permissão padrão do Django
        )
        viewers_group.permissions.add(view_permission)

        # Criar grupo Editors
        editors_group, created = Group.objects.get_or_create(name='Editors')
        
        # Obter todas as permissões do Order (padrão do Django)
        order_permissions = Permission.objects.filter(content_type=content_type)
        editors_group.permissions.set(order_permissions)

        return Response({
            'message': 'Default groups created successfully',
            'viewers_group': GroupSerializer(viewers_group).data,
            'editors_group': GroupSerializer(editors_group).data
        }, status=status.HTTP_201_CREATED)