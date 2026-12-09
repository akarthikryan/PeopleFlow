
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from modules.departments.models import Department, Designation

User = get_user_model()

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def admin_user(db):
    return User.objects.create_user(
        username="admin_test",
        email="admin_test@example.com",
        password="Test@12345",
        role="ADMIN",
    )

@pytest.fixture
def hr_user(db):
    return User.objects.create_user(
        username="hr_test",
        email="hr_test@example.com",
        password="Test@12345",
        role="HR",
    )

@pytest.fixture
def employee_user(db):
    return User.objects.create_user(
        username="employee_test",
        email="employee_test@example.com",
        password="Test@12345",
        role="EMPLOYEE",
    )

@pytest.fixture
def department(db):
    return Department.objects.create(
        name="Engineering",
        code="ENG",
        description="Software development department",
        is_active=True,
    )

@pytest.fixture
def designation(db, department):
    return Designation.objects.create(
        department=department,
        title="Python Developer",
        description="Django backend development",
        is_active=True,
    )