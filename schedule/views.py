from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Dummy class schedule
dummy_schedule = [
    {'day': 'Monday', 'time_start': '09:00am', 'time_end': '03:00pm', 'subject': {'name': 'Application Dev'}, 'instructor': 'Prof.Joshua Tiongco'},
    {'day': 'Tuesday', 'time_start': '08:00am', 'time_end': '11:00am', 'subject': {'name': 'Project Management'}, 'instructor': 'Prof.Erickson Salunga'},
    {'day': 'Wednesday', 'time_start': '09:00am', 'time_end': '03:00pm', 'subject': {'name': 'Is Innovation'}, 'instructor': 'Prof.Anthony Rivera'},
    {'day': 'Thursday', 'time_start': '08:00am', 'time_end': '11:00am', 'subject': {'name': 'Business Process'}, 'instructor': 'Prof.Erickison Salunga'},
    {'day': 'Friday', 'time_start': '05:00pm', 'time_end': '08:00pm', 'subject': {'name': 'Quantitative'}, 'instructor': 'Prof.Misel Valencia'},
]

@login_required
def schedule_view(request):
    return render(request, 'schedule/schedule.html', {'schedule': dummy_schedule})
