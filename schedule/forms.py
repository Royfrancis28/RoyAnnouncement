from django import forms
from .models import Schedule
from django.forms import ModelForm

DAYS_OF_WEEK = [
    ('Monday', 'Monday'),
    ('Tuesday', 'Tuesday'),
    ('Wednesday', 'Wednesday'),
    ('Thursday', 'Thursday'),
    ('Friday', 'Friday'),
    ('Saturday', 'Saturday'),
]

class ScheduleForm(forms.Form):
    student = forms.ModelChoiceField(
        queryset=Schedule._meta.get_field('student').remote_field.model.objects.all(),
        required=False
    )
    subject = forms.ModelChoiceField(queryset=Schedule._meta.get_field('subject').remote_field.model.objects.all())
    days = forms.MultipleChoiceField(
        choices=DAYS_OF_WEEK,
        widget=forms.CheckboxSelectMultiple
    )
    start_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    end_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    room = forms.CharField(max_length=50)

# -------------------------------
# Schedule Edit Form
class ScheduleEditForm(ModelForm):
    class Meta:
        model = Schedule
        fields = ['student', 'subject', 'day', 'start_time', 'end_time', 'room']