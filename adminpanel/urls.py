from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='admin_dashboard'),
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('students/', views.manage_students, name='admin_students'),
    path('subjects/', views.manage_subjects, name='admin_subjects'),
    path('grades/', views.manage_grades, name='admin_grades'),
    path('announcements/', views.manage_announcements, name='admin_announcements'),
    path('enrollments/', views.manage_enrollments, name='admin_enrollments'),
    path('documents/', views.manage_documents, name='admin_documents'),

    path('students/', views.manage_students, name='manage_students'),
    path('students/edit/<int:student_id>/', views.edit_student, name='edit_student'),

    # Subjects
    path('subjects/', views.manage_subjects, name='manage_subjects'),
    path('subjects/add/', views.add_subject, name='add_subject'),
    path('subjects/edit/<int:subject_id>/', views.edit_subject, name='edit_subject'),
    path('subjects/delete/<int:subject_id>/', views.delete_subject, name='delete_subject'),

    # Grades
    path('grades/', views.manage_grades, name='manage_grades'),
    path('grades/add/', views.add_grade, name='add_grade'),
    path('grades/edit/<int:grade_id>/', views.edit_grade, name='edit_grade'),
    path('grades/delete/<int:grade_id>/', views.delete_grade, name='delete_grade'),

    # Announcements
    path('announcements/', views.manage_announcements, name='manage_announcements'),
    path('announcements/add/', views.add_announcement, name='add_announcement'),
    path('announcements/edit/<int:announcement_id>/', views.edit_announcement, name='edit_announcement'),
    path('announcements/delete/<int:announcement_id>/', views.delete_announcement, name='delete_announcement'),

    # Enrollments
    path('enrollments/', views.manage_enrollments, name='manage_enrollments'),
    path('enrollments/approve/<int:enrollment_id>/', views.approve_enrollment, name='approve_enrollment'),
    path('enrollments/reject/<int:enrollment_id>/', views.reject_enrollment, name='reject_enrollment'),

    # Document Requests
    path('documents/', views.manage_documents, name='manage_documents'),
    path('documents/ready/<int:document_id>/', views.mark_ready, name='mark_ready'),
    path('documents/completed/<int:document_id>/', views.mark_completed, name='mark_completed'),

]
