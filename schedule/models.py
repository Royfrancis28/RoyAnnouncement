from django.db import models
from students.models import StudentProfile
from grades.models import Subject

class Schedule(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, null=True, blank=True)  # for individual schedules
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    day = models.CharField(max_length=10, choices=[
        ('Monday','Monday'),
        ('Tuesday','Tuesday'),
        ('Wednesday','Wednesday'),
        ('Thursday','Thursday'),
        ('Friday','Friday'),
        ('Saturday','Saturday')
    ])
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.subject.name} ({self.day} {self.start_time}-{self.end_time})"
