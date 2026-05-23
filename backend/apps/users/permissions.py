from rest_framework.permissions import BasePermission


class IsInvestor(BasePermission):
    """
    Allows access only to investors.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "investor"


class IsFarmer(BasePermission):
    """
    Allows access only to farmers.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "farmer"


class IsAdmin(BasePermission):
    """
    Allows access only to admins.
    """

    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "admin"