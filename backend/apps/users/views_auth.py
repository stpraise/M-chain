from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated

from django.contrib.auth import authenticate
from django.contrib.auth import get_user_model

from rest_framework_simplejwt.tokens import RefreshToken
from .permissions import IsInvestor

from .serializers import UserSerializer

User = get_user_model()


class RegisterView(APIView):
    def post(self, request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")
        role = request.data.get("role", "investor")

        if not username or not password:
            return Response(
                {"error": "Username and password required"},
                status=400
            )

        if User.objects.filter(username=username).exists():
            return Response(
                {"error": "User already exists"},
                status=400
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role
        )

        refresh = RefreshToken.for_user(user)

        return Response({
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
            },
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user is None:
            return Response(
                {"error": "Invalid credentials"},
                status=401
            )

        refresh = RefreshToken.for_user(user)

        return Response({
            "user": {
                "id": user.id,
                "username": user.username,
                "role": user.role,
            },
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        })


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)

        return Response(serializer.data)

class InvestorDashboardView(APIView):
    permission_classes = [IsInvestor]

    def get(self, request):
        return Response({
            "message": "Welcome Investor",
            "user": request.user.username,
            "role": request.user.role,
        })
    
#access token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzc5NDYyOTk0LCJpYXQiOjE3Nzk0NTkzOTQsImp0aSI6IjViYTY5ZjQzMGE0MjQ5MzhiZTdkMTM0Y2M3MGE1NzdiIiwidXNlcl9pZCI6IjEifQ.i0QqG2DJR1NQYfPVEPvG74_HI2rX_IRneYScHgOh4SM"
#refresh = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3OTk0Njk3MSwiaWF0IjoxNzc5MzQyMTcxLCJqdGkiOiIwZWFlYzlhZTY1MzQ0ZGMxYTgyZTFmZWNjMThiYzlkNSIsInVzZXJfaWQiOiIxIn0.UEqLB04KBXHCLdHXgZ0xg0cixXScQs1_D-T3P5MUvEw"
