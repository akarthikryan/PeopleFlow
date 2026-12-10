
from rest_framework.permissions import BasePermission, SAFE_METHODS

from modules.accounts.models import User


class EmployeePermission(BasePermission):

    """
    Admin:
        Full employee management access.

    HR:
        Can create, view and update employees.

    Employee:
        Can only view their own employee profile.
    """

    def has_permission(self, request, view):

        user = request.user

        if not user or not user.is_authenticated:
            return False

        # Admin: Full access
        if user.role == User.Role.ADMIN:
            return True

        # HR: Read and write access
        if user.role == User.Role.HR:
            return True

        # Employee: Read-only access
        if user.role == User.Role.EMPLOYEE:
            return request.method in SAFE_METHODS

        return False

    def has_object_permission(self, request, view, obj):

        user = request.user

        # Admin can access every employee
        if user.role == User.Role.ADMIN:
            return True

        # HR can access every employee
        if user.role == User.Role.HR:
            return True

        # Employee can access only their own profile
        if user.role == User.Role.EMPLOYEE:
            return obj.user_id == user.id

        return False
