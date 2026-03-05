from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('STAFF', 'Staff'),
        ('STUDENT', 'Student'),
    )


    role = models.CharField(
    max_length=10,
    choices=ROLE_CHOICES,
    default='STUDENT'
)
    
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    course = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    present = models.BooleanField(default=True) 

