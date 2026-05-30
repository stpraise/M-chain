from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from django.db import transaction
from django.db.models import Sum

from apps.investments.models import Investment
from apps.users.permissions import IsAdmin, IsInvestor

from .models import Share
from .serializers import (
    ShareSerializer,
    PurchaseSerializer,
    InvestmentSerializer,
)


class ShareCreateView(generics.CreateAPIView):
    queryset = Share.objects.all()
    serializer_class = ShareSerializer
    permission_classes = [IsAuthenticated, IsAdmin]


class ShareListView(generics.ListAPIView):
    queryset = Share.objects.all()
    serializer_class = ShareSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["name"]
    search_fields = ["name"]
    ordering_fields = ["price_per_share"]


class PurchaseShareView(APIView):
    permission_classes = [IsAuthenticated, IsInvestor]

    @transaction.atomic
    def post(self, request):
        serializer = PurchaseSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        share_id = serializer.validated_data["share_id"]
        quantity = serializer.validated_data["quantity"]

        try:
            share = Share.objects.select_for_update().get(id=share_id)
        except Share.DoesNotExist:
            return Response(
                {"error": "Share not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        if share.available_shares < quantity:
            return Response(
                {"error": "Not enough shares available"},
                status=status.HTTP_400_BAD_REQUEST
            )

        share.available_shares -= quantity
        share.save()

        investment = Investment.objects.create(
            user=request.user,
            share=share,
            quantity=quantity,
        )

        return Response(
            {
                "message": "Shares purchased successfully",
                "investment_id": investment.id,
                "share": share.name,
                "quantity": quantity,
                "total_cost": float(
                    share.price_per_share * quantity
                ),
            },
            status=status.HTTP_201_CREATED,
        )


class PortfolioView(APIView):
    permission_classes = [IsAuthenticated, IsInvestor]

    def get(self, request):
        investments = Investment.objects.filter(
            user=request.user
        )

        serializer = InvestmentSerializer(
            investments,
            many=True
        )

        total_investment = sum(
            investment.share.price_per_share * investment.quantity
            for investment in investments
        )

        total_shares_owned = investments.aggregate(
            total=Sum("quantity")
        )["total"] or 0

        return Response({
            "user": request.user.username,
            "total_investment": total_investment,
            "total_shares_owned": total_shares_owned,
            "portfolio": serializer.data
        })