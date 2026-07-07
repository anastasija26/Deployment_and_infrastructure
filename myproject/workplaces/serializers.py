from rest_framework import serializers

from employees.models import EmployeeProfile
from .models import Workplace


class WorkplaceSerializer(serializers.ModelSerializer):
    employee_name = serializers.CharField(source="employee.__str__", read_only=True)

    class Meta:
        model = Workplace
        fields = [
            "id",
            "desk_number",
            "employee",
            "employee_name",
            "hire_date",
            "experience_in_days",
        ]
        read_only_fields = ["experience_in_days", "employee_name"]


class WorkplaceMoveSerializer(serializers.Serializer):
    employee_id = serializers.IntegerField()
    desk_number = serializers.CharField()

    def validate_employee_id(self, value):
        if not EmployeeProfile.objects.filter(id=value).exists():
            raise serializers.ValidationError("Сотрудник не найден.")
        return value

    def validate_desk_number(self, value):
        if not Workplace.objects.filter(desk_number=value).exists():
            raise serializers.ValidationError("Стол не найден.")
        return value