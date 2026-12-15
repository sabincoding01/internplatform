# from django.conf import settings
# from django.contrib.auth.models import AbstractUser
# from django.db import models


# class User(AbstractUser):
#     class Role(models.TextChoices):
#         STUDENT = "student", "Student"
#         COMPANY = "company", "Company"

#     role = models.CharField(
#         max_length=20,
#         choices=Role.choices,
#         default=Role.STUDENT,
#     )
#     email = models.EmailField(unique=True)

#     def __str__(self):
#         return self.username


# class StudentProfile(models.Model):
#     user = models.OneToOneField(
#         settings.AUTH_USER_MODEL,
#         on_delete=models.CASCADE,
#         related_name="student_profile",
#     )
#     full_name = models.CharField(max_length=150)
#     phone = models.CharField(max_length=20, blank=True)
#     education = models.CharField(max_length=200, blank=True)
#     skills = models.TextField(blank=True)

#     def __str__(self):
#         return self.full_name


# class CompanyProfile(models.Model):
#     user = models.OneToOneField(
#         settings.AUTH_USER_MODEL,
#         on_delete=models.CASCADE,
#         related_name="company_profile",
#     )
#     company_name = models.CharField(max_length=200)
#     website = models.URLField(blank=True)
#     description = models.TextField(blank=True)
#     is_verified = models.BooleanField(default=False)

#     def __str__(self):
#         return self.company_name
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "Student","student"
        COMPANY = "Company","company"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
    )

    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

class StudentProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE,
        related_name="student_profile",
    )

    full_name = models.CharField(max_length=150)
    phone= models.CharField(max_length=20, blank=True)
    education = models.CharField(max_length=200 , blank=True)
    skills = models.TextField(blank=True)

    def __str__(self):
        return self.full_name

class CompanyProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name = "company_profile",

    )

    company_name = models.CharField(max_length=200)
    website = models.URLField(blank=True)
    description= models.TextField(blank=True)
    is_verified= models.BooleanField(default=False)

    def __str__(self):
        return self.company_name


