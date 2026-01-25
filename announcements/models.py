from django.db import models

class Announcement(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    type = models.CharField(max_length=50, choices=[('emergency','Emergency'),('general','General'),('academic','Academic')])

    def __str__(self):
        return f"{self.title} ({self.type.title()})"
# Create your models here.
