from django.urls import path, include
from .views.auth import CsrfTokenView, LoginView, LogoutView, VerifyView
from rest_framework.routers import DefaultRouter
from core.views.usuario_view import OrderViewSet

router = DefaultRouter()
router.register(r'orders', OrderViewSet, basename='order')

urlpatterns = [
    path('', include(router.urls)),
    path('csrf/', CsrfTokenView.as_view(), name='csrf'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('verify/', VerifyView.as_view(), name='verify'),
]
