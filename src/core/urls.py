# src/core/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views.orders import OrderViewSet
from .views.auth import LoginView, LogoutView, SessionView, CsrfTokenView

router = DefaultRouter()
router.register(r'orders', OrderViewSet, basename='order')

# URLs de autenticação
auth_patterns = [
    path('csrf/', CsrfTokenView.as_view(), name='auth-csrf'),
    path('login/', LoginView.as_view(), name='auth-login'),
    path('logout/', LogoutView.as_view(), name='auth-logout'),
    path('session/', SessionView.as_view(), name='auth-session'),
]

# URLs da API principal
urlpatterns = [
    path('auth/', include(auth_patterns)),
    path('', include(router.urls)), # Inclui /api/orders/
]