from django.urls import path,include
from .views import api_overview
from rest_framework.routers import DefaultRouter
from .views import FarmerViewSet, CaneDeliveryViewSet, SmartContractRecordViewSet

router = DefaultRouter()
router.register(r'farmers', FarmerViewSet)
router.register(r'deliveries', CaneDeliveryViewSet)
router.register(r'contracts', SmartContractRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]