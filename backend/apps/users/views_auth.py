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
    
#access token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzc5NjExODM0LCJpYXQiOjE3Nzk2MDgyMzQsImp0aSI6IjI5MGJhNDc0Mjc3MzRlNDViNDA2NWMwOWU2ZDVmZmQyIiwidXNlcl9pZCI6IjEifQ.q84fcF9RlOO8uZANRwodZfsxQmAO_PjwovHNWTMTD_A"
#refresh = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc3OTk0Njk3MSwiaWF0IjoxNzc5MzQyMTcxLCJqdGkiOiIwZWFlYzlhZTY1MzQ0ZGMxYTgyZTFmZWNjMThiYzlkNSIsInVzZXJfaWQiOiIxIn0.UEqLB04KBXHCLdHXgZ0xg0cixXScQs1_D-T3P5MUvEw"

#admin
#   "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzc5NjEyODM2LCJpYXQiOjE3Nzk2MDkyMzYsImp0aSI6ImY2OTQyOGEzMWQwNTQ2ZGM4MmZhYzk3MzI2NTI3OTE1IiwidXNlcl9pZCI6IjMifQ.aVNLJN5PJPwcnSRxsf1Jk2KsdYcA4wVFfLAPeKXzRu8"
#  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoicmVmcmVzaCIsImV4cCI6MTc4MDE0NTA2MiwiaWF0IjoxNzc5NTQwMjYyLCJqdGkiOiJmMjNmYTZmMTBmYmI0MjU3OTZhNmM4MmNkOWRjNGFjOCIsInVzZXJfaWQiOiIzIn0.K_KXTUcWBNyye-WxsaqLK5ToPJWh7zdc75osXyHYAhk"