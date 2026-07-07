from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from employees.models import EmployeeProfile
from employees.permissions import IsWatcherOrAdmin
from .models import Workplace
from .serializers import WorkplaceMoveSerializer, WorkplaceSerializer


class WorkplaceListAPIView(generics.ListAPIView):
    queryset = Workplace.objects.select_related("employee", "employee__user").all()
    serializer_class = WorkplaceSerializer
    permission_classes = [AllowAny]


class WorkplaceDetailAPIView(generics.RetrieveAPIView):
    queryset = Workplace.objects.select_related("employee", "employee__user").all()
    serializer_class = WorkplaceSerializer
    permission_classes = [AllowAny]


class WorkplaceMoveAPIView(APIView):
    permission_classes = [IsWatcherOrAdmin]

    def post(self, request, pk):
        workplace = get_object_or_404(Workplace, pk=pk)

        serializer = WorkplaceMoveSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        employee = get_object_or_404(
            EmployeeProfile,
            pk=serializer.validated_data["employee_id"],
        )

        workplace.employee = employee
        workplace.desk_number = serializer.validated_data["desk_number"]
        workplace.save()

        return Response(
            WorkplaceSerializer(workplace).data,
            status=status.HTTP_200_OK,
        )