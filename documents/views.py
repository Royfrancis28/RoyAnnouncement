# documents/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from students.models import StudentProfile
from .models import DocumentRequest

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
            return redirect('document_requests')  # redirect to same page

    # Show student's document requests
    requests = DocumentRequest.objects.filter(student=student_profile).order_by('-request_date')

    return render(request, 'documents/document_requests.html', {
        'requests': requests
    })
