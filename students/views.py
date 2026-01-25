from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import StudentProfile
from announcements.models import Announcement
from documents.models import DocumentRequest
from grades.models import Grade
from enrollment.models import Enrollment

@login_required
def dashboard(request):
    student_profile, _ = StudentProfile.objects.get_or_create(user=request.user)

    # -----------------------------
    # Document Notifications
    # -----------------------------
    doc_requests = DocumentRequest.objects.filter(
        student=student_profile,
        status__in=['Ready', 'Completed']
    ).order_by('-request_date')[:5]

    doc_notifications = [
        {
            'content': f'Your {d.doc_type} request is {d.status}.',
            'created_at': d.request_date
        }
        for d in doc_requests
    ]

    # -----------------------------
    # Announcements Notifications
    # -----------------------------
    announcements = Announcement.objects.all().order_by('-created_at')[:5]

    announcement_notifications = [
        {
            'content': f'{a.title} ({a.type.title()})',
            'created_at': a.created_at
        }
        for a in announcements
    ]

    # -----------------------------
    # Enrollment Notifications
    # -----------------------------
    enrollments = Enrollment.objects.filter(student=student_profile).order_by('-request_date')[:5]

    enrollment_notifications = [
        {
            'content': f'Your enrollment in {e.subject.name} is {e.status}.',
            'created_at': e.request_date
        }
        for e in enrollments
    ]

    # -----------------------------
    # Merge and sort all notifications
    # -----------------------------
    notifications = doc_notifications + announcement_notifications + enrollment_notifications
    notifications = sorted(
        notifications,
        key=lambda x: x['created_at'],
        reverse=True
    )[:5]  # Show latest 5 notifications

    # -----------------------------
    # Counts for dashboard cards
    # -----------------------------
    grades_count = Grade.objects.filter(student=student_profile).count()
    announcements_count = Announcement.objects.count()
    enrollments_count = Enrollment.objects.filter(student=student_profile).count()
    documents_count = DocumentRequest.objects.filter(student=student_profile).count()

    # -----------------------------
    # Pass context to template
    # -----------------------------
    context = {
        'student': request.user,
        'notifications': notifications,
        'grades_count': grades_count,
        'announcements_count': announcements_count,
        'enrollments_count': enrollments_count,
        'documents_count': documents_count,
    }

    return render(request, 'students/dashboard.html', context)


@login_required
def profile_view(request):
    user = request.user
    profile, _ = StudentProfile.objects.get_or_create(user=user)

    if request.method == 'POST':
        # Update user's first name, last name, and email
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)

        # Update student profile fields
        profile.address = request.POST.get('address', profile.address)
        profile.birthdate = request.POST.get('birthdate', profile.birthdate)

        # Update profile picture if uploaded
        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']

        # Save changes
        user.save()
        profile.save()

        return redirect('profile')

    return render(request, 'students/profile.html', {
        'user': user,
        'profile': profile
    })

# -----------------------------
# Document Requests View
@login_required
def document_requests_view(request):
    student_profile = request.user.studentprofile

    if request.method == 'POST':
        doc_type = request.POST.get('doc_type')
        if doc_type:
            DocumentRequest.objects.create(
                student=student_profile,
                doc_type=doc_type
            )
            return redirect('document_requests')  # Redirect to same page

    # Show student's document requests
    requests = DocumentRequest.objects.filter(student=student_profile).order_by('-request_date')

    return render(request, 'students/document_requests.html', {
        'requests': requests
    })