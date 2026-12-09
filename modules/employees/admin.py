from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "employee_id",
        "user",
        "department",
        "designation",
        "reporting_manager",
        "employment_type",
        "employment_status",
        "date_of_joining",
    )

    list_filter = (
        "department",
        "designation",
        "employment_type",
        "employment_status",
    )

    search_fields = (
        "employee_id",
        "user__username",
        "user__email",
        "user__first_name",
        "user__last_name",
    )

    readonly_fields = ("created_at", "updated_at")