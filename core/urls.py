from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, LeaveListCreateView, LeaveDetailView

urlpatterns = [
    # Auth
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Leave Requests
    path('leave/', LeaveListCreateView.as_view(), name='leave_list_create'),
    path('leave/<int:pk>/', LeaveDetailView.as_view(), name='leave_detail'),
]
