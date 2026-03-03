import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.models import User, TutorProfile

# Create a student for testing
student_user, created = User.objects.get_or_create(
    username='novelia',
    defaults={'is_student': True, 'first_name': 'Novelia', 'last_name': 'Joseph'}
)
if created:
    student_user.set_password('testpass123')
    student_user.save()
    print("Created student user: novelia (Novelia Joseph)")

# Create a verified tutor for testing
tutor_user, created = User.objects.get_or_create(
    username='nikitha',
    defaults={'is_tutor': True, 'first_name': 'Nikitha', 'last_name': 'Sebastain'}
)
if created:
    tutor_user.set_password('testpass123')
    tutor_user.save()
    print("Created tutor user: nikitha (Nikitha Sebastain)")

profile, created = TutorProfile.objects.get_or_create(
    user=tutor_user,
    defaults={
        'qualification': 'M.Tech in Computer Science',
        'subjects': 'Computer Science, Python, Web Development',
        'experience': 4,
        'location': 'Ernakulam',
        'status': 'Verified'
    }
)
if not created:
    profile.subjects = 'Computer Science, Python, Web Development'
    profile.location = 'Ernakulam'
    profile.status = 'Verified'
    profile.save()
    print("Updated tutor profile to Verified with requested details")
else:
    print("Created verified tutor profile with requested details")
