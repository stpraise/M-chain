from django.urls import path

from .views import (
    ShareCreateView,
    ShareListView,
    PurchaseShareView,
)

urlpatterns = [
    path("create/", ShareCreateView.as_view()),
    path("", ShareListView.as_view()),
    path("purchase/", PurchaseShareView.as_view()),
]