from django.urls import path
from .views.auth import CsrfTokenView, LoginView, LogoutView, VerifyView
from .views.order import OrderListView, OrderDetailView, OrderCreateView, OrderUpdateView, OrderDeleteView
from .views.group import GroupListView, GroupDetailView, PermissionListView, SetupDefaultGroupsView
from .views.user import UserListCreateView, UserDetailView

urlpatterns = [
    path('csrf/', CsrfTokenView.as_view(), name='csrf'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('verify/', VerifyView.as_view(), name='verify'),
    
    # Order routes
    path('orders/', OrderListView.as_view(), name='order_list'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order_detail'),
    path('orders/create/', OrderCreateView.as_view(), name='order_create'),
    path('orders/update/<int:pk>/', OrderUpdateView.as_view(), name='order_update'),
    path('orders/delete/<int:pk>/', OrderDeleteView.as_view(), name='order_delete'),
    
    # Group routes
    path('groups/', GroupListView.as_view(), name='group_list'),
    path('groups/<int:pk>/', GroupDetailView.as_view(), name='group_detail'),
    path('permissions/', PermissionListView.as_view(), name='permission_list'),
    path('setup-groups/', SetupDefaultGroupsView.as_view(), name='setup_groups'),

    # User routes
    path('users/', UserListCreateView.as_view(), name='user_list_create'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user_detail'),
]