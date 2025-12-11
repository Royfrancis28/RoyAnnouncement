from django.urls import path
from . import views

urlpatterns = [
    path('', views.grades_view, name='grades'),           # grades list
    path('pdf/', views.grades_pdf, name='grades_pdf'),    # downloadable PDF
]
