from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    ROLE_CHOICES=[('student','Student'),
                  ('teacher', 'Teacher'),
                  ('admin', 'Admin'),
                  ]
    email=models.EmailField(unique=True)
    phone_number=models.CharField(max_length=15, blank=True)
    role=models.CharField(max_length=10,choices=ROLE_CHOICES, default='student')

    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['username']