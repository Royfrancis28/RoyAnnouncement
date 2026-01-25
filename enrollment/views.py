from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Enrollment

@login_required
def enrollment_status(request):
    student_profile = request.user.studentprofile
    enrollments = Enrollment.objects.filter(student=student_profile).order_by('-date_requested')
    return render(request, 'enrollment/enrollment.html', {'enrollments': enrollments})
