
from rest_framework.permissions import BasePermission, SAFE_METHODS

from modules.accounts.models import User


class EmployeePermission(BasePermission):
    """
    Role-based permissions:

    ADMIN:
        Full access to employee records.

    HR:
        Can create, view and update employee records.

    EMPLOYEE:
        Can only view their own employee profile.
        Cannot create, update or delete employee records.
    """

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated or not user.is_active:
            return False

        if user.role == User.Role.ADMIN:
            return True

        if user.role == User.Role.HR:
            return True

        if user.role == User.Role.EMPLOYEE:
            return request.method in SAFE_METHODS

        return False

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role == User.Role.ADMIN:
            return True

        if user.role == User.Role.HR:
            return True

        if user.role == User.Role.EMPLOYEE:
            return obj.user_id == user.id

        return False
