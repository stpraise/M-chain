from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Share
from .serializers import ShareSerializer

from apps.users.permissions import IsAdmin
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum

from .models import Share, Investment

from .serializers import (
    ShareSerializer,
    PurchaseSerializer,
    InvestmentSerializer,
)

from apps.users.permissions import (
    IsAdmin,
    IsInvestor,
)


class ShareCreateView(generics.CreateAPIView):
    queryset = Share.objects.all()
    serializer_class = ShareSerializer

    permission_classes = [IsAuthenticated, IsAdmin]

class ShareListView(generics.ListAPIView):
    queryset = Share.objects.all()
    serializer_class = ShareSerializer

    permission_classes = [IsAuthenticated]

class PurchaseShareView(APIView):
    permission_classes = [IsAuthenticated, IsInvestor]

    def post(self, request):
        serializer = PurchaseSerializer(data=request.data)

        if serializer.is_valid():
            share_id = serializer.validated_data["share_id"]
            quantity = serializer.validated_data["quantity"]

            try:
                share = Share.objects.get(id=share_id)
            except Share.DoesNotExist:
                return Response(
                    {"error": "Share not found"},
                    status=status.HTTP_404_NOT_FOUND
                )

            if quantity > share.available_shares:
                return Response(
                    {"error": "Insufficient shares available"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            total_amount = quantity * share.price_per_share

            investment = Investment.objects.create(
                investor=request.user,
                share=share,
                quantity=quantity,
                total_amount=total_amount
            )

            share.available_shares -= quantity
            share.save()

            return Response({
                "message": "Shares purchased successfully",
                "investment": InvestmentSerializer(investment).data
            })

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class PortfolioView(APIView):
    permission_classes = [IsAuthenticated, IsInvestor]

    def get(self, request):
        investments = Investment.objects.filter(
            investor=request.user
        )

        serializer = InvestmentSerializer(
            investments,
            many=True
        )

        total_investment = investments.aggregate(
            total=Sum("total_amount")
        )["total"] or 0

        total_shares_owned = investments.aggregate(
            total=Sum("quantity")
        )["total"] or 0

        return Response({
            "investor": request.user.username,
            "total_investment": total_investment,
            "total_shares_owned": total_shares_owned,
            "portfolio": serializer.data
        })