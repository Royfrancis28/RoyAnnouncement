from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_schedule_view, name='schedule'),
    path('admin/', views.manage_schedules, name='manage_schedules'),
    path('admin/add/', views.add_schedule, name='add_schedule'),
    path('admin/edit/<int:pk>/', views.edit_schedule, name='edit_schedule'),
    path('admin/delete/<int:pk>/', views.delete_schedule, name='delete_schedule'),
]