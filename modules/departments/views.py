from modules.accounts.permissions import DepartmentAccessPermission
from django.db.models.deletion import ProtectedError

from rest_framework import generics, serializers
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Department, Designation
from .serializers import (
    DepartmentSerializer,
    DesignationSerializer
)


class DepartmentListCreateAPIView(generics.ListCreateAPIView):

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated, DepartmentAccessPermission]


class DepartmentDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated, DepartmentAccessPermission]

    def destroy(self, request, *args, **kwargs):

        instance = self.get_object()

        try:
            self.perform_destroy(instance)

        except ProtectedError:
            return Response(
                {
                    "detail": (
                        "This department cannot be deleted "
                        "because it is being used by other records."
                    )
                },
                status=status.HTTP_409_CONFLICT
            )

        return Response(status=status.HTTP_204_NO_CONTENT)


class DesignationListCreateAPIView(generics.ListCreateAPIView):

    queryset = Designation.objects.select_related(
        'department'
    ).all()

    serializer_class = DesignationSerializer
    permission_classes = [
        IsAuthenticated,
        DepartmentAccessPermission
    ]


class DesignationDetailAPIView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Designation.objects.select_related(
        'department'
    ).all()

    serializer_class = DesignationSerializer
    permission_classes = [
        IsAuthenticated,
        DepartmentAccessPermission
        ]
