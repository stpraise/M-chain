from rest_framework import serializers

from .models import Share, Investment


class ShareSerializer(serializers.ModelSerializer):
    class Meta:
        model = Share
        fields = "__all__"


class InvestmentSerializer(serializers.ModelSerializer):
    investor = serializers.StringRelatedField()
    share = serializers.StringRelatedField()

    class Meta:
        model = Investment
        fields = "__all__"

class PurchaseSerializer(serializers.Serializer):
    share_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)