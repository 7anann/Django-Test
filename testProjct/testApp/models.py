from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MinLengthValidator

# Create your models here.


class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username


class UserProfile(models.Model):
    name = models.CharField(max_length=100)
    profile_pic = models.ImageField(upload_to="profile_pics/")
    user = models.OneToOneField(
        CustomUser, on_delete=models.CASCADE, related_name="profile"
    )

    def __str__(self):
        return self.user.username


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField

    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    students = models.ManyToManyField(Student)


class Product(models.Model):
    name = models.CharField(max_length=70)
    price = models.DecimalField(
        max_digits=10, decimal_places=2, validators=[MinValueValidator(1.00)]
    )
    description = models.TextField(
        validators=[MinLengthValidator(10, message="please write longer description")]
    )
    created_at = models.DateTimeField(auto_now_add=True)
