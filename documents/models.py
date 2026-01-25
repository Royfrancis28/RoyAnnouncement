from django.db import models
from students.models import StudentProfile

STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('Ready', 'Ready'),
    ('Completed', 'Completed'),
]

DOC_CHOICES = [
    ('TOR', 'Transcript of Records'),
    ('Good Moral', 'Good Moral Certificate'),
    ('Student Cert', 'Student Certification'),
]

class DocumentRequest(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    doc_type = models.CharField(max_length=50, choices=DOC_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    request_date = models.DateTimeField(auto_now_add=True)
    pickup_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.student.user.get_full_name} - {self.doc_type} ({self.status})"
