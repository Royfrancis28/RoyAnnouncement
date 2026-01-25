from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Announcement

@login_required
def announcements_view(request):
    announcements = Announcement.objects.order_by('-created_at')
    return render(request, 'announcements/announcements.html', {'announcements': announcements})
