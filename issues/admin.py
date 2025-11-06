# from django.contrib import admin
# from .models import Issue

# @admin.register(Issue)
# class IssueAdmin(admin.ModelAdmin):
#     list_display = ['title', 'status', 'reported_by', 'created_at']
#     list_filter = ['status']
#     search_fields = ['title', 'description', 'reported_by__username']

from django.contrib import admin
from .models import Issue, Report, UserProfile


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'created_by', 'created_at')
    list_editable = ('status',)  # Allows admin to edit status directly from the list
    list_filter = ('category', 'status', 'created_at')
    search_fields = ('title', 'description', 'created_by__username')
    ordering = ('-created_at',)
    list_per_page = 10  # Show 10 issues per page for cleaner view


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'issue', 'created_by', 'created_at')
    list_filter = ('created_at', 'issue')
    search_fields = ('title', 'description', 'issue__title')
    ordering = ('-created_at',)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'is_verified')
    list_filter = ('is_verified',)
    search_fields = ('user__username', 'phone')
    ordering = ('user',)

admin.site.site_header = "Civic Hub Administration"
admin.site.site_title = "Civic Hub Admin"
admin.site.index_title = "Manage Issues and Reports"