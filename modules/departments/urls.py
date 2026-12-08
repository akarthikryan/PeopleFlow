
from django.urls import path

from .views import (
    DepartmentListCreateAPIView,
    DepartmentDetailAPIView,
    DesignationListCreateAPIView,
    DesignationDetailAPIView
)


urlpatterns = [

    # Department APIs

    path(
        'departments/',
        DepartmentListCreateAPIView.as_view(),
        name='department-list-create'
    ),

    path(
        'departments/<int:pk>/',
        DepartmentDetailAPIView.as_view(),
        name='department-detail'
    ),

    # Designation APIs

    path(
        'designations/',
        DesignationListCreateAPIView.as_view(),
        name='designation-list-create'
    ),

    path(
        'designations/<int:pk>/',
        DesignationDetailAPIView.as_view(),
        name='designation-detail'
    ),

]
