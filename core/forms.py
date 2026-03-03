from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction
from .models import User, TutorProfile

class StudentSignUpForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_student = True
        if commit:
            user.save()
        return user

class TutorSignUpForm(UserCreationForm):
    qualification = forms.CharField(required=True)
    subjects = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=True, help_text="Comma separated subjects")
    experience = forms.IntegerField(required=True, min_value=0, help_text="Years of experience")
    location = forms.CharField(required=True)
    document = forms.FileField(required=True, help_text="Upload qualification/ID document")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

    @transaction.atomic
    def save(self):
        user = super().save(commit=False)
        user.is_tutor = True
        user.save()
        TutorProfile.objects.create(
            user=user,
            qualification=self.cleaned_data.get('qualification'),
            subjects=self.cleaned_data.get('subjects'),
            experience=self.cleaned_data.get('experience'),
            location=self.cleaned_data.get('location'),
            document=self.cleaned_data.get('document')
        )
        return user
