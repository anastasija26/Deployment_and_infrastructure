from datetime import timedelta

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import DetailView
from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import EmployeeProfile, Skill
from .permissions import IsAdmin
from .serializers import (
    EmployeeProfileCreateSerializer,
    EmployeeProfileSerializer,
    SkillSerializer,
)


def index(request):
    total_employees = EmployeeProfile.objects.count()
    employees = (
        EmployeeProfile.objects.select_related("user")
        .prefetch_related("employee_skills", "employee_skills__skill", "images")
        .order_by("-hired_at")[:4]
    )
    return render(request, "employees/index.html", {
        "employees": employees,
        "title": "Главная страница",
        "total_employees": total_employees,
    })


def employee_list(request):
    all_employees = (
        EmployeeProfile.objects.select_related("user")
        .prefetch_related("employee_skills", "employee_skills__skill", "images")
        .order_by("-hired_at")
    )

    from django.core.paginator import Paginator
    paginator = Paginator(all_employees, 10)
    page_number = request.GET.get("page")
    employees = paginator.get_page(page_number)

    return render(request, "employees/employee_list.html", {
        "employees": employees,
        "title": "Список сотрудников",
    })


class EmployeeDetailView(LoginRequiredMixin, DetailView):
    model = EmployeeProfile
    template_name = "employees/employee_detail.html"
    context_object_name = "employee"

    def get_object(self):
        return (
            EmployeeProfile.objects.select_related("user")
            .prefetch_related("employee_skills", "employee_skills__skill", "images")
            .get(pk=self.kwargs["pk"])
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = f"Сотрудник {self.object}"
        return context


class EmployeeProfileListAPIView(generics.ListAPIView):
    serializer_class = EmployeeProfileSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = EmployeeProfile.objects.select_related("user").prefetch_related(
            "employee_skills",
            "employee_skills__skill",
            "images",
        ).order_by("-hired_at")

        skill_id = self.request.query_params.get("skill")
        if skill_id:
            queryset = queryset.filter(employee_skills__skill__id=skill_id)

        skill_name = self.request.query_params.get("skill_name")
        if skill_name:
            queryset = queryset.filter(employee_skills__skill__name=skill_name)

        gender = self.request.query_params.get("gender")
        if gender:
            queryset = queryset.filter(gender=gender)

        min_exp = self.request.query_params.get("min_experience")
        if min_exp:
            from datetime import date
            max_date = date.today() - timedelta(days=int(min_exp))
            queryset = queryset.filter(hired_at__lte=max_date)

        max_exp = self.request.query_params.get("max_experience")
        if max_exp:
            from datetime import date
            min_date = date.today() - timedelta(days=int(max_exp))
            queryset = queryset.filter(hired_at__gte=min_date)

        return queryset.distinct()


class EmployeeProfileDetailAPIView(generics.RetrieveAPIView):
    queryset = EmployeeProfile.objects.select_related("user").prefetch_related(
        "employee_skills",
        "employee_skills__skill",
        "images",
    )
    serializer_class = EmployeeProfileSerializer
    permission_classes = [AllowAny]


class EmployeeProfileCreateAPIView(generics.CreateAPIView):
    serializer_class = EmployeeProfileCreateSerializer
    permission_classes = [IsAdmin]


class EmployeeProfileUpdateAPIView(generics.UpdateAPIView):
    queryset = EmployeeProfile.objects.select_related("user").prefetch_related(
        "employee_skills",
        "employee_skills__skill",
        "images",
    )
    serializer_class = EmployeeProfileSerializer
    permission_classes = [IsAdmin]


class EmployeeProfileDeleteAPIView(generics.DestroyAPIView):
    queryset = EmployeeProfile.objects.all()
    serializer_class = EmployeeProfileSerializer
    permission_classes = [IsAdmin]


class SkillListAPIView(generics.ListAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [AllowAny]