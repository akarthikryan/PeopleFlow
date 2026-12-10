
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from modules.employees.models import Employee
from modules.employees.serializers import EmployeeSerializer
from modules.accounts.models import User


class EmployeeViewSet(viewsets.ModelViewSet):

    serializer_class = EmployeeSerializer

    # Authentication required
    permission_classes = [IsAuthenticated]

    # Disable permanent deletion
    http_method_names = [
        "get",
        "post",
        "put",
        "patch",
        "head",
        "options"
    ]

    def get_queryset(self):

        user = self.request.user

        # Admin and HR can access all employees
        if user.role in [
            User.Role.ADMIN,
            User.Role.HR
        ]:
            return Employee.objects.select_related(
                "user",
                "department",
                "designation",
                "reporting_manager__user"
            ).all()

        # Employees can only access their own profile
        return Employee.objects.select_related(
            "user",
            "department",
            "designation",
            "reporting_manager__user"
        ).filter(user=user)
