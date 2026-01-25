from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from students.models import StudentProfile
from accounts.models import User
from .models import Schedule
from .forms import ScheduleForm, ScheduleEditForm

@login_required
def student_schedule_view(request):
    student_profile = request.user.studentprofile
    schedules = Schedule.objects.filter(student=student_profile).order_by('day', 'start_time')

    return render(request, 'schedule/student_schedule.html', {
        'schedules': schedules
    })

# Admin-only decorator
def admin_required(view_func):
    return login_required(
        user_passes_test(
            lambda u: u.is_admin or u.is_superuser,
            login_url='admin_login'
        )(view_func)
    )

# List schedules (already have)
@login_required
def manage_schedules(request):
    schedules = Schedule.objects.all().order_by('day', 'start_time')
    return render(request, 'schedule/manage_schedules.html', {'schedules': schedules})

# Add schedule
@admin_required
def add_schedule(request):
    if request.method == 'POST':
        form = ScheduleForm(request.POST)
        if form.is_valid():
            student = form.cleaned_data['student']
            subject = form.cleaned_data['subject']
            days = form.cleaned_data['days']
            start_time = form.cleaned_data['start_time']
            end_time = form.cleaned_data['end_time']
            room = form.cleaned_data['room']

            for day in days:
                Schedule.objects.create(
                    student=student,
                    subject=subject,
                    day=day,
                    start_time=start_time,
                    end_time=end_time,
                    room=room
                )

            return redirect('manage_schedules')
    else:
        form = ScheduleForm()

    return render(request, 'schedule/schedule_form.html', {
        'form': form,
        'title': 'Add Schedule'
    })


# Edit schedule
@admin_required
def edit_schedule(request, pk):
    schedule = get_object_or_404(Schedule, pk=pk)

    if request.method == 'POST':
        form = ScheduleEditForm(request.POST, instance=schedule)
        if form.is_valid():
            form.save()
            return redirect('manage_schedules')
    else:
        form = ScheduleEditForm(instance=schedule)

    return render(request, 'schedule/schedule_form.html', {
        'form': form,
        'title': 'Edit Schedule'
    })


# Delete schedule
@admin_required
def delete_schedule(request, pk):
    schedule = get_object_or_404(Schedule, pk=pk)
    if request.method == 'POST':
        schedule.delete()
        return redirect('manage_schedules')
    return render(request, 'schedule/schedule_confirm_delete.html', {'schedule': schedule})