
from django.urls import path

from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CustomTokenObtainPairView,
    UserProfileAPIView
)


urlpatterns = [

    # Login
    path(
        'login/',
        CustomTokenObtainPairView.as_view(),
        name='token_obtain_pair'
    ),

    # Refresh access token
    path(
        'token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),

    # Current logged-in user
    path(
        'profile/',
        UserProfileAPIView.as_view(),
        name='user-profile'
    ),

]
