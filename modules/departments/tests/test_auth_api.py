import pytest
from rest_framework import status

pytestmark = pytest.mark.django_db

def test_user_can_login_and_receive_jwt(api_client, admin_user):
    response = api_client.post(
        "/api/auth/login/",
        {
            "username": "admin_test",
            "password": "Test@12345",
        },
        format="json",
    )

    assert response.status_code == status.HTTP_200_OK
    assert "access" in response.data
    assert "refresh" in response.data
    assert response.data["user"]["role"] == "ADMIN"

def test_user_can_access_profile_with_jwt(api_client, admin_user):
    login_response = api_client.post(
        "/api/auth/login/",
        {
            "username": "admin_test",
            "password": "Test@12345",
        },
        format="json",
    )

    access_token = login_response.data["access"]

    api_client.credentials(
        HTTP_AUTHORIZATION=f"Bearer {access_token}"
    )

    response = api_client.get("/api/auth/profile/")

    assert response.status_code == status.HTTP_200_OK
    assert response.data["username"] == "admin_test"