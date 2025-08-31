from django.contrib.auth import authenticate, login, logout
from django.middleware.csrf import get_token
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated

from ..serializers.auth import UserSerializer

# Explicação das Permissões:
# - AllowAny: Qualquer um (autenticado ou não) pode acessar esta view.
# - IsAuthenticated: Apenas usuários autenticados podem acessar.

class LoginView(APIView):
    permission_classes = [AllowAny] # Qualquer um pode tentar fazer login.

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user) # O Django cria a sessão aqui!
            serializer = UserSerializer(user)
            return Response(serializer.data)
        else:
            return Response(
                {'error': 'Credenciais inválidas'},
                status=status.HTTP_401_UNAUTHORIZED
            )

class LogoutView(APIView):
    # Não precisa de permission_classes pois o padrão do projeto é IsAuthenticated.
    def post(self, request):
        logout(request) # O Django encerra a sessão aqui.
        return Response({'success': 'Logout realizado com sucesso'}, status=status.HTTP_200_OK)

class SessionCheckView(APIView):
    # Verifica se o usuário tem uma sessão ativa e retorna seus dados.
    def get(self, request):
        if request.user.is_authenticated:
            serializer = UserSerializer(request.user)
            return Response({'isAuthenticated': True, 'user': serializer.data})
        else:
            return Response({'isAuthenticated': False})

class CsrfTokenView(APIView):
    # View para o frontend obter o token CSRF inicial.
    permission_classes = [AllowAny]
    def get(self, request):
        # get_token() força a criação de um cookie CSRF que o frontend pode ler.
        return Response({'csrfToken': get_token(request)})