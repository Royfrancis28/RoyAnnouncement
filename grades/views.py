from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Grade

@login_required
def grades_view(request):
    student_profile = request.user.studentprofile

    # Get all grades for this student
    grades = Grade.objects.filter(student=student_profile).select_related('subject').order_by('semester', 'subject__code')

    return render(request, 'grades/grades.html', {'grades': grades})

@login_required
def grades_pdf(request):
    # Placeholder: You can later generate PDF using ReportLab, WeasyPrint, etc.
    student_profile = request.user.studentprofile
    grades = Grade.objects.filter(student=student_profile).select_related('subject').order_by('semester', 'subject__code')
    return render(request, 'grades/grades.html', {'grades': grades})
