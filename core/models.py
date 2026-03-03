from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    is_student = models.BooleanField(default=False)
    is_tutor = models.BooleanField(default=False)

    def __str__(self):
        return self.username

class TutorProfile(models.fields.related.OneToOneRel):
    pass # Wait, this should be models.Model

class TutorProfile(models.Model):
    VERIFICATION_STATUS = (
        ('Pending', 'Pending'),
        ('Verified', 'Verified'),
        ('Rejected', 'Rejected'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='tutor_profile')
    qualification = models.CharField(max_length=200)
    subjects = models.TextField(help_text="Comma separated subjects")
    experience = models.PositiveIntegerField(help_text="Experience in years", default=0)
    location = models.CharField(max_length=100)
    document = models.FileField(upload_to='tutor_documents/', help_text="Upload qualification/ID document")
    status = models.CharField(max_length=20, choices=VERIFICATION_STATUS, default='Pending')

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} - {self.status}"
