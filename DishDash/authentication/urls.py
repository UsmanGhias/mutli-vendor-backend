from django.urls import path
from .views import RegisterView, LoginView, ProfileView, ProfileUpdateView, AuthRootView

urlpatterns = [
    path('', AuthRootView.as_view(), name='auth_root'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('profile/', ProfileView.as_view(), name='view_profile'),
    path('profile/update/', ProfileUpdateView.as_view(), name='update_profile'),
]
