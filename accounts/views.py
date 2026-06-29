from django.contrib.auth import authenticate, login, logout
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from . import serializers
from rest_framework.response import Response
from rest_framework import status


class UserRegistrationView(generics.CreateAPIView):
    serializer_class = serializers.UserRegistrationSerializer
    
    def create(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return Response(
                {"message": "You are already logged in. Cannot register new account while logged in."},
                status=status.HTTP_403_FORBIDDEN)
        return super().create(request, *args, **kwargs)

class UserLoginView(APIView):
    serializer_class = serializers.UserLoginSerializer
    
    def post(self, request):
        if not request.user.is_authenticated:
            email = request.data.get("email")
            password = request.data.get("password")
    
            user = authenticate(email=email , password=password)
            
            if user is not None:
                login(request, user)
                return Response({"message": "Login successful"}, status=status.HTTP_200_OK)
    
            return Response({"message": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)        

        return Response({"message": "You are already logged in..."}, status=status.HTTP_403_FORBIDDEN)        


class UserLogoutView(APIView):
    def get(self, request):
        if request.user.is_authenticated:
            logout(request)
            return Response({"message":"You logged out successfully."}, status=status.HTTP_200_OK)
        return Response({"message":"Login to your account first..."}, status=status.HTTP_401_UNAUTHORIZED)