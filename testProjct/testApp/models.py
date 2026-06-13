from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    profile_pic = models.ImageField(upload_to="profile_pics/")


class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username
