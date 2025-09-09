from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import viewsets
from .models import Farmer, CaneDelivery, SmartContractRecord
from .serializers import FarmerSerializer, CaneDeliverySerializer, SmartContractRecordSerializer

# Create your views here.
@api_view(['GET'])
def api_overview(request):
    return Response({"message": "M-SugarChain API is running!"})

class FarmerViewSet(viewsets.ModelViewSet):
    queryset = Farmer.objects.all()
    serializer_class = FarmerSerializer

class CaneDeliveryViewSet(viewsets.ModelViewSet):
    queryset = CaneDelivery.objects.all()
    serializer_class = CaneDeliverySerializer

class SmartContractRecordViewSet(viewsets.ModelViewSet):
    queryset = SmartContractRecord.objects.all()
    serializer_class = SmartContractRecordSerializer
