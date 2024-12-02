from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated

from .models import CustomUser
from .serializers import RegisterSerializer, UserSerializer, ProfileSerializer, ProfileUpdateSerializer

#Welcome
class AuthRootView(APIView):
    def get(self, request):
        return Response({"message": "Welcome to the Authentication API. Available endpoints: /register/, /login/, /profile/"})


#User Authentication View
class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializer

class LoginView(generics.GenericAPIView):
    serializer_class = UserSerializer

    def post(self, request, *args, **kwargs):
        user = CustomUser.objects.get(username=request.data['username'])
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })

#User Profile Management View
class ProfileView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ProfileSerializer

    def get_object(self):
        return self.request.user

class ProfileUpdateView(generics.UpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ProfileUpdateSerializer

    def get_object(self):
        return self.request.user

#Reset Credentials
class ResetCredentialsView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user

        # Revoke tokens (logout effect)
        refresh = RefreshToken.for_user(user)
        refresh.blacklist()  # Ensure token blacklist is enabled in SIMPLE_JWT

        # Optionally, reset user's password or clear sensitive data
        user.set_password('new_default_password')  # Or generate randomly
        user.save()

        return Response({
            "message": "Credentials reset successfully. Please log in again with new credentials."
        })