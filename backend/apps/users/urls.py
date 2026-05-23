from django.urls import path
from .views_auth import RegisterView, LoginView,ProfileView,InvestorDashboardView
 

urlpatterns = [
    path("register/", RegisterView.as_view()),
    path("login/", LoginView.as_view()),
    path("profile/", ProfileView.as_view()),
    path("investor/dashboard/", InvestorDashboardView.as_view()),
]