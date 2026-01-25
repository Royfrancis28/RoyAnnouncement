from django.db.models.signals import post_save
from django.dispatch import receiver
from accounts.models import User
from .models import StudentProfile

@receiver(post_save, sender=User)
def create_student_profile(sender, instance, created, **kwargs):
    # Check the proper field
    if created and instance.is_student:
        StudentProfile.objects.create(user=instance)
