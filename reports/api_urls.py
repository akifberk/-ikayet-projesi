from django.urls import path
from .api_views import (
    CategoryListAPIView,
    ComplaintDetailAPIView,
    ComplaintListCreateAPIView,
    ComplaintStatusUpdateAPIView,
    ComplaintDeleteAPIView,
)

urlpatterns = [
    path("complaints/", ComplaintListCreateAPIView.as_view(), name="api_complaint_list_create"),
    path("complaints/<int:pk>/", ComplaintDetailAPIView.as_view(), name="api_complaint_detail"),
    path("complaints/<int:pk>/delete/", ComplaintDeleteAPIView.as_view(), name="api_complaint_delete"),
    path(
        "complaints/<int:pk>/status/",
        ComplaintStatusUpdateAPIView.as_view(),
        name="api_complaint_status_update",
    ),
    path("categories/", CategoryListAPIView.as_view(), name="api_categories"),
]