from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Investment


class PortfolioView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        investments = Investment.objects.filter(
            user=request.user
        )

        portfolio_data = []

        for investment in investments:
            investment_value = (
                investment.quantity *
                investment.share.price_per_share
            )

            portfolio_data.append({
                "share_name": investment.share.name,
                "quantity": investment.quantity,
                "investment_value": float(investment_value),
            })

        return Response(portfolio_data)