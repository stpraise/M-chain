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

    def validate(self, data):
        share_id = data.get("share_id")
        quantity = data.get("quantity")

        try:
            share = Share.objects.get(id=share_id)
        except Share.DoesNotExist:
            raise serializers.ValidationError(
                "Share does not exist."
            )

        if quantity > share.available_shares:
            raise serializers.ValidationError(
                "Insufficient shares available."
            )

        data["share"] = share

        return data