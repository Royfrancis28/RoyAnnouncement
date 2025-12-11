from django.db import models
from students.models import StudentProfile
from grades.models import Subject

class ClassSchedule(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    day = models.CharField(max_length=10)
    time_start = models.TimeField()
    time_end = models.TimeField()
    instructor = models.CharField(max_length=100)

# Create your models here.
