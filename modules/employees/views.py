
from rest_framework import viewsets

from modules.employees.models import Employee
from modules.employees.serializers import EmployeeSerializer
from modules.employees.permissions import EmployeePermission
from modules.accounts.models import User


class EmployeeViewSet(viewsets.ModelViewSet):

    serializer_class = EmployeeSerializer

    permission_classes = [EmployeePermission]

    http_method_names = [
        "get",
        "post",
        "put",
        "patch",
        "head",
        "options",
    ]

    def get_queryset(self):

        user = self.request.user

        queryset = Employee.objects.select_related(
            "user",
            "department",
            "designation",
            "reporting_manager__user",
        )

        if user.role in [User.Role.ADMIN, User.Role.HR]:
            return queryset.all()

        return queryset.filter(user=user)
