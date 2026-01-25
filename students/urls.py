from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='student_dashboard'),  # main dashboard
    path('profile/', views.profile_view, name='profile'),
    path('documents/', views.document_requests_view, name='document_requests'),
]
