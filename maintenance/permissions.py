from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminTreasurerOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.role == "ADMIN":
            return True

        if request.method in SAFE_METHODS:
            return True

        if user.role == "TREASURER":
            return request.method in ["POST", "PUT", "PATCH"]

        return False