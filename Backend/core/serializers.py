from rest_framework import serializers
from .models import Farmer, CaneDelivery, SmartContractRecord

class FarmerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Farmer
        fields = '__all__'

class CaneDeliverySerializer(serializers.ModelSerializer):
    farmer_name = serializers.CharField(source='farmer.name', read_only=True)

    class Meta:
        model = CaneDelivery
        fields = '__all__'

class SmartContractRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = SmartContractRecord
        fields = '__all__'

from rest_framework import serializers
from .models import Shareholder, ShareTransaction

class ShareholderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shareholder
        fields = '__all__'

class ShareTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShareTransaction
        fields = '__all__'