from django.db import models
from students.models import StudentProfile

class Subject(models.Model):
    code = models.CharField(max_length=10)
    name = models.CharField(max_length=100)
    description = models.TextField()
    
    def __str__(self):
        # Show code and name in dropdowns
        return f"{self.code} - {self.name}"

class Grade(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    semester = models.CharField(max_length=20)
    grade = models.FloatField()

    def __str__(self):
        # Helpful if you list grades somewhere
        return f"{self.student.user.get_full_name()} - {self.subject.code} ({self.semester})"
