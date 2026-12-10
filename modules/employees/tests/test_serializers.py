
import pytest

from datetime import date

from modules.accounts.models import User
from modules.departments.models import Department, Designation
from modules.employees.models import Employee
from modules.employees.serializers import EmployeeSerializer


pytestmark = pytest.mark.django_db


@pytest.fixture
def department():
    return Department.objects.create(
        name="IT",
        code="IT001",
        is_active=True
    )


@pytest.fixture
def designation(department):
    return Designation.objects.create(
        department=department,
        title="Python Developer",
        is_active=True
    )


@pytest.fixture
def employee_user():
    return User.objects.create_user(
        username="john",
        email="john@example.com",
        password="Test@123",
        role=User.Role.EMPLOYEE
    )


@pytest.fixture
def employee_data(employee_user, department, designation):
    return {
        "employee_id": "EMP001",
        "user": employee_user.id,
        "department": department.id,
        "designation": designation.id,
        "date_of_joining": "2026-01-01",
        "employment_type": "FULL_TIME",
        "employment_status": "ACTIVE",
        "phone_number": "9876543210",
        "address": "Chennai"
    }


# Test 1: Valid employee creation
def test_valid_employee_creation(employee_data):

    serializer = EmployeeSerializer(data=employee_data)

    assert serializer.is_valid(), serializer.errors

    employee = serializer.save()

    assert employee.employee_id == "EMP001"
    assert employee.employment_status == "ACTIVE"


# Test 2: Duplicate employee ID
def test_duplicate_employee_id(
    employee_data,
    employee_user,
    department,
    designation
):

    Employee.objects.create(
        employee_id="EMP001",
        user=employee_user,
        department=department,
        designation=designation,
        date_of_joining=date(2026, 1, 1)
    )

    new_user = User.objects.create_user(
        username="david",
        email="david@example.com",
        password="Test@123"
    )

    data = {
        **employee_data,
        "user": new_user.id
    }

    serializer = EmployeeSerializer(data=data)

    assert not serializer.is_valid()

    assert "employee_id" in serializer.errors


# Test 3: Duplicate user profile
def test_duplicate_user_profile(
    employee_data,
    employee_user,
    department,
    designation
):

    Employee.objects.create(
        employee_id="EMP001",
        user=employee_user,
        department=department,
        designation=designation,
        date_of_joining=date(2026, 1, 1)
    )

    data = {
        **employee_data,
        "employee_id": "EMP002"
    }

    serializer = EmployeeSerializer(data=data)

    assert not serializer.is_valid()

    assert "user" in serializer.errors


# Test 4: Department and designation mismatch
def test_department_designation_mismatch(
    employee_data
):

    hr_department = Department.objects.create(
        name="Human Resources",
        code="HR001"
    )

    employee_data = {
        **employee_data,
        "department": hr_department.id
    }

    serializer = EmployeeSerializer(data=employee_data)

    assert not serializer.is_valid()

    assert "designation" in serializer.errors


# Test 5: Inactive department
def test_inactive_department(
    employee_data,
    department
):

    department.is_active = False
    department.save()

    serializer = EmployeeSerializer(data=employee_data)

    assert not serializer.is_valid()

    assert "department" in serializer.errors


# Test 6: Admin account cannot be assigned
def test_admin_user_rejected(
    employee_data
):

    admin_user = User.objects.create_user(
        username="admin",
        email="admin@example.com",
        password="Test@123",
        role=User.Role.ADMIN
    )

    data = {
        **employee_data,
        "user": admin_user.id
    }

    serializer = EmployeeSerializer(data=data)

    assert not serializer.is_valid()

    assert "user" in serializer.errors
    

# Test 7: Inactive designation
def test_inactive_designation(
    employee_data,
    designation
):
    designation.is_active = False
    designation.save()

    serializer = EmployeeSerializer(data=employee_data)

    assert not serializer.is_valid()
    assert "designation" in serializer.errors


# Test 8: Inactive user account
def test_inactive_user(
    employee_data,
    employee_user
):
    employee_user.is_active = False
    employee_user.save()

    serializer = EmployeeSerializer(data=employee_data)

    assert not serializer.is_valid()
    assert "user" in serializer.errors


# Test 9: Invalid employment type
def test_invalid_employment_type(employee_data):

    employee_data["employment_type"] = "TEMPORARY"

    serializer = EmployeeSerializer(data=employee_data)

    assert not serializer.is_valid()
    assert "employment_type" in serializer.errors


# Test 10: Invalid employment status
def test_invalid_employment_status(employee_data):

    employee_data["employment_status"] = "RETIRED"

    serializer = EmployeeSerializer(data=employee_data)

    assert not serializer.is_valid()
    assert "employment_status" in serializer.errors


# Test 11: Employee cannot be own manager
def test_employee_cannot_be_own_manager(
    employee_user,
    department,
    designation
):

    employee = Employee.objects.create(
        employee_id="EMP001",
        user=employee_user,
        department=department,
        designation=designation,
        date_of_joining=date(2026, 1, 1)
    )

    data = {
        "reporting_manager": employee.id
    }

    serializer = EmployeeSerializer(
        employee,
        data=data,
        partial=True
    )

    assert not serializer.is_valid()
    assert "reporting_manager" in serializer.errors


# Test 12: Inactive reporting manager
def test_inactive_reporting_manager(
    employee_data,
    department,
    designation
):

    manager_user = User.objects.create_user(
        username="manager",
        email="manager@example.com",
        password="Test@123"
    )

    manager = Employee.objects.create(
        employee_id="EMP010",
        user=manager_user,
        department=department,
        designation=designation,
        date_of_joining=date(2025, 1, 1),
        employment_status=Employee.EmploymentStatus.INACTIVE
    )

    employee_data["reporting_manager"] = manager.id

    serializer = EmployeeSerializer(data=employee_data)

    assert not serializer.is_valid()
    assert "reporting_manager" in serializer.errors


# Test 13: Circular reporting hierarchy
def test_circular_reporting_hierarchy(
    department,
    designation
):

    user_a = User.objects.create_user(
        username="employee_a",
        email="a@example.com",
        password="Test@123"
    )

    user_b = User.objects.create_user(
        username="employee_b",
        email="b@example.com",
        password="Test@123"
    )

    employee_a = Employee.objects.create(
        employee_id="EMP011",
        user=user_a,
        department=department,
        designation=designation,
        date_of_joining=date(2025, 1, 1)
    )

    employee_b = Employee.objects.create(
        employee_id="EMP012",
        user=user_b,
        department=department,
        designation=designation,
        date_of_joining=date(2025, 1, 1),
        reporting_manager=employee_a
    )

    # Attempt to make A report to B.
    serializer = EmployeeSerializer(
        employee_a,
        data={"reporting_manager": employee_b.id},
        partial=True
    )

    assert not serializer.is_valid()
    assert "reporting_manager" in serializer.errors


# Test 14: Valid HR account
def test_valid_hr_account(
    employee_data,
    department,
    designation
):

    hr_user = User.objects.create_user(
        username="hr_user",
        email="hr@example.com",
        password="Test@123",
        role=User.Role.HR
    )

    employee_data["user"] = hr_user.id

    serializer = EmployeeSerializer(data=employee_data)

    assert serializer.is_valid(), serializer.errors


# Test 15: Valid employee update
def test_valid_employee_update(
    employee_user,
    department,
    designation
):

    employee = Employee.objects.create(
        employee_id="EMP020",
        user=employee_user,
        department=department,
        designation=designation,
        date_of_joining=date(2026, 1, 1)
    )

    data = {
        "phone_number": "9876543210",
        "address": "Coimbatore"
    }

    serializer = EmployeeSerializer(
        employee,
        data=data,
        partial=True
    )

    assert serializer.is_valid(), serializer.errors

    updated_employee = serializer.save()

    assert updated_employee.phone_number == "9876543210"
    assert updated_employee.address == "Coimbatore"

