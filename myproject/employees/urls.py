from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import (
    index,
    employee_list,
    EmployeeDetailView,
    EmployeeProfileListAPIView,
    EmployeeProfileDetailAPIView,
    EmployeeProfileCreateAPIView,
    EmployeeProfileUpdateAPIView,
    EmployeeProfileDeleteAPIView,
    SkillListAPIView,
)

urlpatterns = [
    # Django views (старые)
    path('', index, name='index'),
    path('employees/', employee_list, name='employee_list'),
    path('employees/<int:pk>/', EmployeeDetailView.as_view(), name='employee_detail'),
    
    # DRF API (новые)
    path('api/employees/', EmployeeProfileListAPIView.as_view(), name='employee-list-api'),
    path('api/employees/<int:pk>/', EmployeeProfileDetailAPIView.as_view(), name='employee-detail-api'),
    path('api/employees/create/', EmployeeProfileCreateAPIView.as_view(), name='employee-create-api'),
    path('api/employees/<int:pk>/update/', EmployeeProfileUpdateAPIView.as_view(), name='employee-update-api'),
    path('api/employees/<int:pk>/delete/', EmployeeProfileDeleteAPIView.as_view(), name='employee-delete-api'),
    path('api/skills/', SkillListAPIView.as_view(), name='skills-list-api'),
    
    # JWT autorizatsiya
    path('api/auth/jwt/', TokenObtainPairView.as_view(), name='jwt-obtain'),
    path('api/auth/jwt/refresh/', TokenRefreshView.as_view(), name='jwt-refresh'),
]