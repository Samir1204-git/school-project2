from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminTreasurerReadOnly(BasePermission):
    """
    ADMIN  -> full access
    TREASURER -> write only within same society
    OTHERS -> read-only
    """

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        # Admin full access
        if user.role == "ADMIN":
            return True

        # Read-only for authenticated users
        if request.method in SAFE_METHODS:
            return True

        # Treasurer can write (object-level check later)
        if user.role == "TREASURER":
            return True

        return False

    def has_object_permission(self, request, view, obj):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        # Admin can do anything
        if user.role == "ADMIN":
            return True

        # Read-only allowed
        if request.method in SAFE_METHODS:
            return True

        # Treasurer → same society only (SAFE CHECK)
        if user.role == "TREASURER":
            obj_society = getattr(obj, "society", None)

            if obj_society is None:
                return False

            return obj_society == getattr(user, "society", None)

        return False