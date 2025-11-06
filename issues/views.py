# from django.shortcuts import render, redirect, get_object_or_404
# from .models import Issue
# from .forms import IssueForm
# from django.contrib.auth.decorators import login_required


# def issue_list(request):
#     issues = Issue.objects.all().order_by("-created_at")
#     return render(request, "issues/issue_list.html", {"issues": issues})

# def report_issue(request):
#     if request.method == "POST":
#         form = IssueForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect("issue_list")
#     else:
#         form = IssueForm()
#     return render(request, "issues/report_issue.html", {"form": form})

# def update_issue_status(request, issue_id):
#     issue = get_object_or_404(Issue, id=issue_id)
#     if request.method == "POST":
#         issue.status = request.POST.get("status")
#         issue.save()
#         return redirect("issue_list")
#     return render(request, "issues/update_status.html", {"issue": issue})

# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth import authenticate, login
# from django.contrib.auth.decorators import login_required
# from .models import Issue
# from .forms import IssueForm

# def issue_list(request):
#     issues = Issue.objects.all().order_by('-created_at')
#     return render(request, 'issues/issue_list.html', {'issues': issues})

# @login_required
# def report_issue(request):
#     if request.method == 'POST':
#         form = IssueForm(request.POST, request.FILES)
#         if form.is_valid():
#             issue = form.save(commit=False)
#             issue.reported_by = request.user
#             issue.save()
#             return redirect('issue_list')
#     else:
#         form = IssueForm()
#     return render(request, 'issues/report_issue.html', {'form': form})

# def user_login(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)
#         if user:
#             login(request, user)
#             return redirect('issue_list')
#         else:
#             return render(request, 'issues/login.html', {'error': 'Invalid credentials'})
#     return render(request, 'issues/login.html')

# @login_required
# def update_status(request, issue_id):
#     issue = get_object_or_404(Issue, id=issue_id)
#     if request.method == 'POST':
#         issue.status = request.POST['status']
#         issue.save()
#         return redirect('issue_list')
#     return render(request, 'issues/update_status.html', {'issue': issue})

# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login
# from django.contrib import messages

# def login_view(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             return redirect('home')  # or whatever page you want
#         else:
#             messages.error(request, 'Invalid username or password')

#     return render(request, 'login.html')  # Make sure you have this template
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Report, Issue, UserProfile
from django.http import JsonResponse
from django.conf import settings
import os


# 🏠 Home Page
def home(request):
    return render(request, 'issues/home.html')


# 🔐 Login View
def login_view(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')

        # Check if input is an email
        if '@' in username_or_email:
            try:
                user_obj = User.objects.get(email=username_or_email)
                username = user_obj.username
            except User.DoesNotExist:
                messages.error(request, 'No account found with this email.')
                return render(request, 'issues/login.html')
        else:
            username = username_or_email

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username/email or password.')

    return render(request, 'issues/login.html')

# 📝 Register View
def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'issues/register.html', {'error': 'Username already exists'})

        # Optional: check if email already exists
        if User.objects.filter(email=email).exists():
            return render(request, 'issues/register.html', {'error': 'Email already registered'})

        # Create the user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()

        messages.success(request, 'Registration successful! Please log in.')
        return redirect('login')

    return render(request, 'issues/register.html')

# 📊 Dashboard (Login Required)
@login_required
def dashboard(request):
    user_issues = Issue.objects.filter(created_by=request.user).order_by('-created_at')

    total_issues = user_issues.count()
    resolved_issues = user_issues.filter(status='Resolved').count()
    pending_issues = user_issues.filter(status='Pending').count()

    resolved_percent = int((resolved_issues / total_issues) * 100) if total_issues > 0 else 0

    recent_issues = user_issues[:3]

    context = {
        'total_issues': total_issues,
        'resolved_issues': resolved_issues,
        'pending_issues': pending_issues,
        'resolved_percent': resolved_percent,
        'recent_issues': recent_issues,
    }

    return render(request, 'issues/dashboard.html', context)

# 🕵️ View single issue details
@login_required
def issue_detail(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)
    return render(request, 'issues/issue_detail.html', {'issue': issue})
# 🚪 Logout View
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


# 🧾 Issues Page
@login_required
def issues_list(request):
    issues = Issue.objects.all().order_by('-created_at')
    return render(request, 'issues/issue_list.html', {'issues': issues})


# 📈 Reports Page
@login_required
def reports_list(request):
    reports = Report.objects.all().order_by('-created_at')
    return render(request, 'issues/reports.html', {'reports': reports})

@login_required
def users_list(request):
    users = User.objects.all()
    return render(request, 'issues/users.html', {'users': users})

@login_required
def report_issue(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        category = request.POST.get('category')
        user = request.user

        Issue.objects.create(
            title=title,
            description=description,
            category=category,
            created_by=user
        )
        return redirect('issue_list')  # after submitting, go to issues list

    return render(request, 'issues/report_issue.html')

@login_required
def update_issue_status(request, issue_id):
    issue = Issue.objects.get(id=issue_id, created_by=request.user)

    if request.method == "POST":
        new_status = request.POST.get('status')
        if new_status in ['Pending', 'In Progress', 'Resolved']:
            issue.status = new_status
            issue.save()
            messages.success(request, "Issue status updated successfully!")
            return redirect('issue_list')

    return render(request, 'issues/update_issue.html', {'issue': issue})

@login_required
def profile(request):
    user = request.user
    profile = user.userprofile

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        profile_picture = request.FILES.get('profile_picture')

        # Update basic user info
        if username:
            user.username = username
        if email:
            user.email = email
        if password:
            user.set_password(password)
        user.save()

        # ✅ Update profile picture if uploaded
        if profile_picture:
            profile.profile_picture = profile_picture
            profile.save()

        return redirect('profile')  # refresh page

    return render(request, 'issues/profile.html', {'user': user})