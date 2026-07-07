from django.urls import path

from .views import WorkplaceDetailAPIView, WorkplaceListAPIView, WorkplaceMoveAPIView

urlpatterns = [
    path("api/workplaces/", WorkplaceListAPIView.as_view(), name="workplace-list-api"),
    path("api/workplaces/<int:pk>/", WorkplaceDetailAPIView.as_view(), name="workplace-detail-api"),
    path("api/workplaces/<int:pk>/move/", WorkplaceMoveAPIView.as_view(), name="workplace-move-api"),
]