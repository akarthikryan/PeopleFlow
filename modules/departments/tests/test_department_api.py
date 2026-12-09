
import pytest
from rest_framework import status

from modules.departments.models import Department

pytestmark = pytest.mark.django_db

DEPARTMENT_URL = "/api/departments/"

def test_admin_can_create_department(api_client, admin_user):
    api_client.force_authenticate(user=admin_user)

    payload = {
        "name": "Human Resources",
        "code": "HR",
        "description": "HR department",
        "is_active": True,
    }

    response = api_client.post(
        DEPARTMENT_URL,
        payload,
        format="json",
    )

    assert response.status_code == status.HTTP_201_CREATED
    assert Department.objects.filter(code="HR").exists()

def test_employee_cannot_create_department(api_client, employee_user):
    api_client.force_authenticate(user=employee_user)

    payload = {
        "name": "Finance",
        "code": "FIN",
        "description": "Finance department",
        "is_active": True,
    }

    response = api_client.post(
        DEPARTMENT_URL,
        payload,
        format="json",
    )

    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_hr_can_create_department(api_client, hr_user):
    api_client.force_authenticate(user=hr_user)

    payload = {
        "name": "Finance",
        "code": "FIN",
        "description": "Finance department",
        "is_active": True,
    }

    response = api_client.post(
        DEPARTMENT_URL,
        payload,
        format="json",
    )

    assert response.status_code == status.HTTP_201_CREATED

def test_authenticated_user_can_list_departments(
    api_client, employee_user, department
):
    api_client.force_authenticate(user=employee_user)

    response = api_client.get(DEPARTMENT_URL)

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) >= 1

def test_admin_can_update_department(
    api_client, admin_user, department
):
    api_client.force_authenticate(user=admin_user)

    response = api_client.patch(
        f"{DEPARTMENT_URL}{department.id}/",
        {"description": "Updated engineering department"},
        format="json",
    )

    assert response.status_code == status.HTTP_200_OK

    department.refresh_from_db()
    assert department.description == "Updated engineering department"

def test_employee_cannot_update_department(
    api_client, employee_user, department
):
    api_client.force_authenticate(user=employee_user)

    response = api_client.patch(
        f"{DEPARTMENT_URL}{department.id}/",
        {"name": "Updated Engineering"},
        format="json",
    )

    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_admin_can_delete_department(
    api_client, admin_user, department
):
    api_client.force_authenticate(user=admin_user)

    response = api_client.delete(
        f"{DEPARTMENT_URL}{department.id}/"
    )

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert not Department.objects.filter(id=department.id).exists()

def test_hr_cannot_delete_department(
    api_client, hr_user, department
):
    api_client.force_authenticate(user=hr_user)

    response = api_client.delete(
        f"{DEPARTMENT_URL}{department.id}/"
    )

    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_department_cannot_be_deleted_when_designations_exist(
    api_client, admin_user, department, designation
):
    api_client.force_authenticate(user=admin_user)

    response = api_client.delete(
        f"{DEPARTMENT_URL}{department.id}/"
    )

    assert response.status_code == status.HTTP_409_CONFLICT
    assert Department.objects.filter(id=department.id).exists()

def test_unauthenticated_user_cannot_list_departments(api_client):
    response = api_client.get(DEPARTMENT_URL)

    assert response.status_code == status.HTTP_401_UNAUTHORIZED