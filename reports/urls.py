from django.urls import path
from . import views

urlpatterns = [
    path('', views.report_view, name='report'),
    path('map/', views.map_view, name='map'),
    path('admin-map/', views.admin_map_view, name='admin_map'),
    path('dashboard/', views.admin_dashboard_view, name='dashboard'),
]