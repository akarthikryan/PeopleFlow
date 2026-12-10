
import pytest

from rest_framework.test import APIRequestFactory

from modules.accounts.models import User
from modules.employees.permissions import EmployeePermission
from modules.employees.models import Employee
from modules.departments.models import Department, Designation


pytestmark = pytest.mark.django_db


@pytest.fixture
def employee_record():

    department = Department.objects.create(
        name="IT",
        code="IT001"
    )

    designation = Designation.objects.create(
        department=department,
        title="Developer"
    )

    user = User.objects.create_user(
        username="john",
        email="john@example.com",
        password="Test@123",
        role=User.Role.EMPLOYEE
    )

    return Employee.objects.create(
        employee_id="EMP001",
        user=user,
        department=department,
        designation=designation,
        date_of_joining="2026-01-01"
    )


def test_admin_has_full_access(employee_record):

    admin = User.objects.create_user(
        username="admin",
        email="admin@example.com",
        password="Test@123",
        role=User.Role.ADMIN
    )

    request = APIRequestFactory().patch("/")
    request.user = admin

    permission = EmployeePermission()

    assert permission.has_permission(request, None)

    assert permission.has_object_permission(
        request, None, employee_record
    )


def test_hr_can_update_employee(employee_record):

    hr = User.objects.create_user(
        username="hr",
        email="hr@example.com",
        password="Test@123",
        role=User.Role.HR
    )

    request = APIRequestFactory().patch("/")
    request.user = hr

    permission = EmployeePermission()

    assert permission.has_permission(request, None)

    assert permission.has_object_permission(
        request, None, employee_record
    )


def test_employee_cannot_update_employee(employee_record):

    request = APIRequestFactory().patch("/")
    request.user = employee_record.user

    permission = EmployeePermission()

    assert not permission.has_permission(request, None)


def test_employee_can_view_own_profile(employee_record):

    request = APIRequestFactory().get("/")
    request.user = employee_record.user

    permission = EmployeePermission()

    assert permission.has_permission(request, None)

    assert permission.has_object_permission(
        request, None, employee_record
    )


def test_employee_cannot_view_another_profile(employee_record):

    another_user = User.objects.create_user(
        username="david",
        email="david@example.com",
        password="Test@123",
        role=User.Role.EMPLOYEE
    )

    request = APIRequestFactory().get("/")
    request.user = another_user

    permission = EmployeePermission()

    assert not permission.has_object_permission(
        request, None, employee_record
    )
