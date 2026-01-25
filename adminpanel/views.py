from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from students.models import StudentProfile
from grades.models import Subject, Grade
from announcements.models import Announcement
from enrollment.models import Enrollment
from documents.models import DocumentRequest
from accounts.models import User
from grades.models import Grade
from announcements.models import Announcement
from .forms import StudentForm, SubjectForm, GradeForm, AnnouncementForm


# ------------------------------
# Decorator to allow only admin users
# ------------------------------
def admin_required(view_func):
    """
    Allows access only to users with is_admin=True or superusers.
    Redirects unauthorized users to the admin login page.
    """
    decorated_view_func = login_required(
        user_passes_test(
            lambda u: u.is_admin or u.is_superuser,
            login_url='admin_login'
        )(view_func)
    )
    return decorated_view_func

# ------------------------------
# Admin Login
# ------------------------------
def admin_login(request):
    """
    Admin login view. Only users with is_admin=True or superuser can log in.
    Any existing session is cleared to avoid conflicts.
    """
    if request.user.is_authenticated:
        logout(request)  # Clear existing session to prevent redirect conflicts

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None and (user.is_admin or user.is_superuser):
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid credentials or not an admin.')

    return render(request, 'adminpanel/admin_login.html')

# ------------------------------
# Admin Logout
# ------------------------------
@login_required
def admin_logout(request):
    """
    Logout any logged-in admin.
    """
    logout(request)
    return redirect('admin_login')

# ------------------------------
# Admin Dashboard
# ------------------------------
@admin_required
def dashboard(request):
    """
    Admin dashboard view showing counts of students, grades, subjects, etc.
    """
    context = {
        'students_count': StudentProfile.objects.count(),
        'grades_count': Grade.objects.count(),
        'subjects_count': Subject.objects.count(),
        'announcements_count': Announcement.objects.count(),
        'enrollments_count': Enrollment.objects.count(),
        'documents_count': DocumentRequest.objects.count(),
    }
    return render(request, 'adminpanel/dashboard.html', context)

# ------------------------------
# Manage Students
# ------------------------------
@admin_required
def manage_students(request):
    students = StudentProfile.objects.all()
    return render(request, 'adminpanel/manage_students.html', {'students': students})

# ------------------------------
# Manage Subjects
# ------------------------------
@admin_required
def manage_subjects(request):
    subjects = Subject.objects.all()
    return render(request, 'adminpanel/manage_subjects.html', {'subjects': subjects})

# ------------------------------
# Manage Grades
# ------------------------------
@admin_required
def manage_grades(request):
    grades = Grade.objects.all()
    return render(request, 'adminpanel/manage_grades.html', {'grades': grades})

# ------------------------------
# Manage Announcements
# ------------------------------
@admin_required
def manage_announcements(request):
    announcements = Announcement.objects.all()
    return render(request, 'adminpanel/manage_announcements.html', {'announcements': announcements})

# ------------------------------
# Manage Enrollments
# ------------------------------
@admin_required
def manage_enrollments(request):
    enrollments = Enrollment.objects.all()
    return render(request, 'adminpanel/manage_enrollments.html', {'enrollments': enrollments})

# ------------------------------
# Manage Document Requests
# ------------------------------
@admin_required
def manage_documents(request):
    documents = DocumentRequest.objects.all()
    return render(request, 'adminpanel/manage_documents.html', {'documents': documents})


# ------------------------------
# Edit Student Profile
# ------------------------------
@admin_required
def manage_students(request):
    students = StudentProfile.objects.select_related('user').all()
    return render(request, 'adminpanel/manage_students.html', {'students': students})

@admin_required
def edit_student(request, student_id):
    student_profile = get_object_or_404(StudentProfile, id=student_id)
    user = student_profile.user

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student_profile)
        if form.is_valid():
            student_profile = form.save()
            # Update user email if needed
            user.email = request.POST.get('email', user.email)
            user.first_name = request.POST.get('first_name', user.first_name)
            user.last_name = request.POST.get('last_name', user.last_name)
            user.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('manage_students')
    else:
        form = StudentForm(instance=student_profile)

    return render(request, 'adminpanel/edit_student.html', {'form': form, 'user': user})

@admin_required
def manage_subjects(request):
    subjects = Subject.objects.all()
    return render(request, 'adminpanel/manage_subjects.html', {'subjects': subjects})

@admin_required
def add_subject(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject added successfully.')
            return redirect('manage_subjects')
    else:
        form = SubjectForm()
    return render(request, 'adminpanel/add_subject.html', {'form': form})

@admin_required
def edit_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)
        if form.is_valid():
            form.save()
            messages.success(request, 'Subject updated successfully.')
            return redirect('manage_subjects')
    else:
        form = SubjectForm(instance=subject)
    return render(request, 'adminpanel/edit_subject.html', {'form': form})

@admin_required
def delete_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    subject.delete()
    messages.success(request, 'Subject deleted successfully.')
    return redirect('manage_subjects')

# ------------------------------
# Manage Grades
@admin_required
def manage_grades(request):
    grades = Grade.objects.select_related('student', 'subject').all()
    return render(request, 'adminpanel/manage_grades.html', {'grades': grades})

@admin_required
def add_grade(request):
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grade added successfully.')
            return redirect('manage_grades')
    else:
        form = GradeForm()
    return render(request, 'adminpanel/add_grade.html', {'form': form})

@admin_required
def edit_grade(request, grade_id):
    grade = get_object_or_404(Grade, id=grade_id)
    if request.method == 'POST':
        form = GradeForm(request.POST, instance=grade)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grade updated successfully.')
            return redirect('manage_grades')
    else:
        form = GradeForm(instance=grade)
    return render(request, 'adminpanel/edit_grade.html', {'form': form})

@admin_required
def delete_grade(request, grade_id):
    grade = get_object_or_404(Grade, id=grade_id)
    grade.delete()
    messages.success(request, 'Grade deleted successfully.')
    return redirect('manage_grades')

# ------------------------------
# Manage Announcements
@admin_required
def manage_announcements(request):
    announcements = Announcement.objects.all().order_by('-created_at')
    return render(request, 'adminpanel/manage_announcements.html', {'announcements': announcements})

@admin_required
def add_announcement(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Announcement added successfully.')
            return redirect('manage_announcements')
    else:
        form = AnnouncementForm()
    return render(request, 'adminpanel/add_announcement.html', {'form': form})

@admin_required
def edit_announcement(request, announcement_id):
    announcement = get_object_or_404(Announcement, id=announcement_id)
    if request.method == 'POST':
        form = AnnouncementForm(request.POST, instance=announcement)
        if form.is_valid():
            form.save()
            messages.success(request, 'Announcement updated successfully.')
            return redirect('manage_announcements')
    else:
        form = AnnouncementForm(instance=announcement)
    return render(request, 'adminpanel/edit_announcement.html', {'form': form})

@admin_required
def delete_announcement(request, announcement_id):
    announcement = get_object_or_404(Announcement, id=announcement_id)
    announcement.delete()
    messages.success(request, 'Announcement deleted successfully.')
    return redirect('manage_announcements')

# ------------------------------
# Manage Enrollments
@admin_required
def manage_enrollments(request):
    enrollments = Enrollment.objects.select_related('student__user', 'subject').order_by('-request_date')
    return render(request, 'adminpanel/manage_enrollments.html', {'enrollments': enrollments})

@admin_required
def approve_enrollment(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id)
    enrollment.status = 'Approved'
    enrollment.save()
    messages.success(request, f"Enrollment for {enrollment.student.user.get_full_name} approved.")
    return redirect('manage_enrollments')

@admin_required
def reject_enrollment(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id)
    enrollment.status = 'Rejected'
    enrollment.save()
    messages.success(request, f"Enrollment for {enrollment.student.user.get_full_name} rejected.")
    return redirect('manage_enrollments')

# ------------------------------
# Manage Document Requests
@admin_required
def manage_documents(request):
    documents = DocumentRequest.objects.select_related('student__user').order_by('-request_date')
    return render(request, 'adminpanel/manage_documents.html', {'documents': documents})

@admin_required
def mark_ready(request, document_id):
    document = get_object_or_404(DocumentRequest, id=document_id)
    document.status = 'Ready'
    document.save()
    messages.success(request, f"{document.doc_type} request for {document.student.user.get_full_name} is now Ready.")
    return redirect('manage_documents')

@admin_required
def mark_completed(request, document_id):
    document = get_object_or_404(DocumentRequest, id=document_id)
    document.status = 'Completed'
    document.save()
    messages.success(request, f"{document.doc_type} request for {document.student.user.get_full_name} is now Completed.")
    return redirect('manage_documents')