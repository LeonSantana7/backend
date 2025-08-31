from django.urls import path
from .views import auth # Importamos o módulo todo

urlpatterns = [
    path('login/', auth.LoginView.as_view(), name='api_login'),
    path('logout/', auth.LogoutView.as_view(), name='api_logout'),
    path('session-check/', auth.SessionCheckView.as_view(), name='api_session_check'),
    path('csrf-token/', auth.CsrfTokenView.as_view(), name='api_csrf_token'),
]