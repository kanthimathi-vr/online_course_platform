from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm
from .models import StudentProfile, InstructorProfile

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            role = form.cleaned_data['role']
            user.set_password(form.cleaned_data['password'])
            user.save()
            user.role = role  # temporarily attach role for signal
            if role == 'student':
                StudentProfile.objects.create(user=user)
            else:
                InstructorProfile.objects.create(user=user)
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard_view(request):
    user = request.user
    role = None
    profile = None
    
    if hasattr(user, 'studentprofile'):
        profile = user.studentprofile
        role = 'Student'
        # You can pass student's progresses if you want:
        progresses = profile.progresses.select_related('course').all()
        context = {'role': role, 'profile': profile, 'progresses': progresses}
        return render(request, 'accounts/student_dashboard.html', context)
    
    elif hasattr(user, 'instructorprofile'):
        profile = user.instructorprofile
        role = 'Instructor'
        context = {'role': role, 'profile': profile}
        return render(request, 'accounts/instructor_dashboard.html', context)
    
    else:
        # User has no profile - redirect or show message
        return redirect('login')  # or an error page
