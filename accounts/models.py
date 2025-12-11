from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_student = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)

#superadmin Acc
#username: roy
#pass: roy123

#student acc
#username = student1
#email = student1@example.com
#pass = password123