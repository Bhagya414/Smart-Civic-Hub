from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),  # 👈 Add logout here

    # Sidebar navigation
    path('issues/', views.issues_list, name='issue_list'),
    path('reports/', views.reports_list, name='report_list'),
    path('users/', views.users_list, name='user_list'),

    path('report-issue/', views.report_issue, name='report_issue'),
    path('issue/<int:issue_id>/', views.issue_detail, name='issue_detail'),
    path('update-issue/<int:issue_id>/', views.update_issue_status, name='update_issue_status'),
    path('profile/', views.profile, name='profile'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)