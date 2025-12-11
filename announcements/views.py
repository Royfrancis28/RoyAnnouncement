from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Dummy announcements
dummy_announcements = [
    {'title': 'Semester Break', 'content': 'Semester break starts Dec 15.', 'created_at': '2025-12-01'},
    {'title': 'Emergency Drill', 'content': 'Fire drill on Dec 5.', 'created_at': '2025-12-02'},
     {'title': 'Opening Class', 'content': 'Opening class Jan 28', 'created_at': '2025-12-01'},

]

@login_required
def announcements_view(request):
    return render(request, 'announcements/announcements.html', {'announcements': dummy_announcements})
