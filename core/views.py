from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import StudentSignUpForm, TutorSignUpForm
from .models import TutorProfile

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'core/home.html')

def student_signup(request):
    if request.method == 'POST':
        form = StudentSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('student_dashboard')
    else:
        form = StudentSignUpForm()
    return render(request, 'core/signup.html', {'form': form, 'title': 'Student Registration'})

def tutor_signup(request):
    if request.method == 'POST':
        form = TutorSignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('tutor_dashboard')
    else:
        form = TutorSignUpForm()
    return render(request, 'core/signup.html', {'form': form, 'title': 'Tutor Registration'})

@login_required
def dashboard_redirect(request):
    if getattr(request.user, 'is_tutor', False):
        return redirect('tutor_dashboard')
    elif getattr(request.user, 'is_student', False):
        return redirect('student_dashboard')
    return redirect('home')

@login_required
def student_dashboard(request):
    if getattr(request.user, 'is_tutor', False):
        return redirect('tutor_dashboard')

    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    
    tutors = TutorProfile.objects.filter(status='Verified').select_related('user')
    
    if query:
        tutors = tutors.filter(subjects__icontains=query)
    if location:
        tutors = tutors.filter(location__icontains=location)
        
    return render(request, 'core/student_dashboard.html', {
        'tutors': tutors,
        'query': query,
        'location': location
    })

@login_required
def tutor_dashboard(request):
    if getattr(request.user, 'is_student', False):
        return redirect('student_dashboard')

    try:
        profile = request.user.tutor_profile
    except TutorProfile.DoesNotExist:
        profile = None
    return render(request, 'core/tutor_dashboard.html', {'profile': profile})
