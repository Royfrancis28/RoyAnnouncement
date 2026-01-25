from django.urls import path
from .views import enrollment_status

urlpatterns = [
    path('', enrollment_status, name='enrollment_status'),
]
