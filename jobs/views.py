from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Job, Bookmark
from .forms import CustomUserCreationForm
from django.contrib.auth import login
from .forms import ProfileUpdateForm
from django.contrib.auth import authenticate, login
from django.views.decorators.cache import never_cache
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import Job




def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created successfully! You can now log in.')
            login(request, user)
            return redirect('home')  # Redirect to home page
    else:
        form = CustomUserCreationForm()

    return render(request, 'jobs/register.html', {'form': form})

@login_required
def profile(request):
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')  # Refresh profile page after update
    else:
        form = ProfileUpdateForm(instance=request.user)

    return render(request, 'jobs/profile.html', {'form': form, 'user': request.user})

def login_view(request):
    if request.method == 'POST':
        print(f"Debug: request.POST data - {request.POST}")  # Print all data

        email = request.POST.get('email')
        password = request.POST.get('password')

        print(f"Debug: Extracted Email - {email}, Password - {password}")

        user = authenticate(request, username=email, password=password)  # Authenticate user

        if user is not None:
            print("Debug: User authenticated successfully")
            login(request, user)  # Log the user in
            return redirect('home')  # Redirect to home page after login
        else:
            print("Debug: Invalid login credentials")
            messages.error(request, 'Invalid email or password')

    return render(request, 'jobs/login.html')

def logout_view(request):
    logout(request)  # This clears the session and logs out the user
    return redirect('home')  # Redirect to the login page after logout

def job_list(request):
    jobs = Job.objects.all().order_by('-posted_date')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})


def home(request):
    job_id = request.GET.get('job_id')
    job_details = None
    jobs = Job.objects.all() 
    if job_id:
        job_details = get_object_or_404(Job, id=job_id)
    return render(request, 'home.html', {'jobs': jobs, 'job_details': job_details})



def job_list(request):
    jobs = Job.objects.all().order_by('-posted_date')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

def bookmark_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    Bookmark.objects.get_or_create(user=request.user, job=job)
    return redirect('home')  # You can change this to redirect wherever you like

def bookmarked_jobs(request):
    bookmarks = Bookmark.objects.filter(user=request.user).select_related('job')
    return render(request, 'jobs/bookmarked_jobs.html', {'bookmarks': bookmarks})

def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'jobs/job_detail.html', {'job': job})
