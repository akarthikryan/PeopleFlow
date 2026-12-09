
import pytest
from rest_framework import status

from modules.departments.models import Designation

pytestmark = pytest.mark.django_db

DESIGNATION_URL = "/api/designations/"

def test_admin_can_create_designation(
    api_client, admin_user, department
):
    api_client.force_authenticate(user=admin_user)

    payload = {
        "department": department.id,
        "title": "React Developer",
        "description": "Frontend development",
        "is_active": True,
    }

    response = api_client.post(
        DESIGNATION_URL,
        payload,
        format="json",
    )

    assert response.status_code == status.HTTP_201_CREATED
    assert Designation.objects.filter(
        department=department,
        title="React Developer",
    ).exists()

def test_employee_cannot_create_designation(
    api_client, employee_user, department
):
    api_client.force_authenticate(user=employee_user)

    payload = {
        "department": department.id,
        "title": "React Developer",
        "description": "Frontend development",
        "is_active": True,
    }

    response = api_client.post(
        DESIGNATION_URL,
        payload,
        format="json",
    )

    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_authenticated_user_can_list_designations(
    api_client, employee_user, designation
):
    api_client.force_authenticate(user=employee_user)

    response = api_client.get(DESIGNATION_URL)

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) >= 1

def test_admin_can_update_designation(
    api_client, admin_user, designation
):
    api_client.force_authenticate(user=admin_user)

    response = api_client.patch(
        f"{DESIGNATION_URL}{designation.id}/",
        {"title": "Senior Python Developer"},
        format="json",
    )

    assert response.status_code == status.HTTP_200_OK

    designation.refresh_from_db()
    assert designation.title == "Senior Python Developer"

def test_employee_cannot_update_designation(
    api_client, employee_user, designation
):
    api_client.force_authenticate(user=employee_user)

    response = api_client.patch(
        f"{DESIGNATION_URL}{designation.id}/",
        {"title": "Senior Python Developer"},
        format="json",
    )

    assert response.status_code == status.HTTP_403_FORBIDDEN

def test_admin_can_delete_designation(
    api_client, admin_user, designation
):
    api_client.force_authenticate(user=admin_user)

    response = api_client.delete(
        f"{DESIGNATION_URL}{designation.id}/"
    )

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert not Designation.objects.filter(
        id=designation.id
    ).exists()

def test_duplicate_designation_is_rejected(
    api_client, admin_user, department, designation
):
    api_client.force_authenticate(user=admin_user)

    payload = {
        "department": department.id,
        "title": "Python Developer",
        "description": "Duplicate designation",
        "is_active": True,
    }

    response = api_client.post(
        DESIGNATION_URL,
        payload,
        format="json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST