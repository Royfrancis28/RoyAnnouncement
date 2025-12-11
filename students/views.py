from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Dummy notifications for UI testing
dummy_notifications = [
    {'content': 'Your Math grade has been posted.', 'created_at': '2025-12-01'},
    {'content': 'Document request approved.', 'created_at': '2025-11-28'},
]

@login_required
def dashboard(request):
    return render(request, 'students/dashboard.html', {
        'student': request.user,
        'notifications': dummy_notifications
    })

@login_required
def profile_view(request):
    if request.method == 'POST':
        user = request.user
        profile = user.studentprofile

        user.email = request.POST.get('email', user.email)
        profile.address = request.POST.get('address', profile.address)
        profile.birthdate = request.POST.get('birthdate', profile.birthdate)

        if request.FILES.get('profile_picture'):
            profile.profile_picture = request.FILES['profile_picture']

        user.save()
        profile.save()

        return redirect('profile')  # Refresh page after update

    return render(request, 'students/profile.html')
