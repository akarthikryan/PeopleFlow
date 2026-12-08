
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdmin(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == 'ADMIN'
        )


class IsAdminOrHR(BasePermission):

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and request.user.role in ['ADMIN', 'HR']
        )


class DepartmentAccessPermission(BasePermission):

    def has_permission(self, request, view):

        user = request.user

        if not user or not user.is_authenticated:
            return False

        # All authenticated roles can read.
        if request.method in SAFE_METHODS:
            return True

        # Only Admin and HR can create or update.
        if request.method in ['POST', 'PUT', 'PATCH']:
            return user.role in ['ADMIN', 'HR']

        # Only Admin can delete.
        if request.method == 'DELETE':
            return user.role == 'ADMIN'

        return False
