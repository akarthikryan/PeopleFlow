
from rest_framework import serializers

from modules.accounts.models import User
from modules.employees.models import Employee


class EmployeeSerializer(serializers.ModelSerializer):

    # Read-only display fields
    user_email = serializers.EmailField(
        source="user.email",
        read_only=True
    )

    department_name = serializers.CharField(
        source="department.name",
        read_only=True
    )

    designation_name = serializers.CharField(
        source="designation.title",
        read_only=True
    )

    manager_name = serializers.SerializerMethodField()

    class Meta:
        model = Employee

        fields = [
            "id",
            "employee_id",
            "user",
            "user_email",
            "department",
            "department_name",
            "designation",
            "designation_name",
            "reporting_manager",
            "manager_name",
            "date_of_joining",
            "employment_type",
            "employment_status",
            "phone_number",
            "address",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    # Manager display name
    def get_manager_name(self, obj):
        if obj.reporting_manager:
            manager_user = obj.reporting_manager.user

            return (
                manager_user.get_full_name()
                or manager_user.username
            )

        return None

    # User account validation
    def validate_user(self, value):

        if not value.is_active:
            raise serializers.ValidationError(
                "Cannot assign an inactive user account."
            )

        if value.role not in [
            User.Role.EMPLOYEE,
            User.Role.HR
        ]:
            raise serializers.ValidationError(
                "Only HR or Employee accounts can be assigned."
            )

        queryset = Employee.objects.filter(user=value)

        if self.instance:
            queryset = queryset.exclude(
                pk=self.instance.pk
            )

        if queryset.exists():
            raise serializers.ValidationError(
                "This user already has an employee profile."
            )

        return value

    # Employee ID validation
    def validate_employee_id(self, value):

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Employee ID cannot be empty."
            )

        queryset = Employee.objects.filter(
            employee_id=value
        )

        if self.instance:
            queryset = queryset.exclude(
                pk=self.instance.pk
            )

        if queryset.exists():
            raise serializers.ValidationError(
                "Employee ID already exists."
            )

        return value

    # Department validation
    def validate_department(self, value):

        if not value.is_active:
            raise serializers.ValidationError(
                "Cannot assign an inactive department."
            )

        return value

    # Designation validation
    def validate_designation(self, value):

        if not value.is_active:
            raise serializers.ValidationError(
                "Cannot assign an inactive designation."
            )

        return value

    # Reporting manager validation
    def validate_reporting_manager(self, value):

        if value is None:
            return value

        if value.employment_status != Employee.EmploymentStatus.ACTIVE:
            raise serializers.ValidationError(
                "Reporting manager must be active."
            )

        if not value.user.is_active:
            raise serializers.ValidationError(
                "Reporting manager's user account is inactive."
            )

        if self.instance:

            if value.pk == self.instance.pk:
                raise serializers.ValidationError(
                    "An employee cannot be their own manager."
                )

            current = value
            visited = set()

            while current:

                if current.pk == self.instance.pk:
                    raise serializers.ValidationError(
                        "Circular reporting relationship is not allowed."
                    )

                if current.pk in visited:
                    raise serializers.ValidationError(
                        "Existing reporting hierarchy contains a cycle."
                    )

                visited.add(current.pk)

                current = current.reporting_manager

        return value

    # Combined business validation
    def validate(self, attrs):

        department = attrs.get(
            "department",
            getattr(self.instance, "department", None)
        )

        designation = attrs.get(
            "designation",
            getattr(self.instance, "designation", None)
        )

        if department and designation:

            if designation.department_id != department.id:
                raise serializers.ValidationError({
                    "designation": (
                        "Selected designation does not belong "
                        "to the selected department."
                    )
                })

        return attrs
