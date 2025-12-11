from django.db import models
from students.models import StudentProfile

class DocumentRequest(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    doc_type = models.CharField(max_length=50, choices=[('TOR','Transcript of Records'),('Good Moral','Good Moral Certificate'),('Student Cert','Student Certification')])
    status = models.CharField(max_length=20, choices=[('Pending','Pending'),('Ready','Ready'),('Completed','Completed')], default='Pending')
    request_date = models.DateTimeField(auto_now_add=True)
    pickup_date = models.DateField(blank=True, null=True)

# Create your models here.
