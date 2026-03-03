from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, TutorProfile

admin.site.register(User, UserAdmin)

@admin.register(TutorProfile)
class TutorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'qualification', 'experience', 'location', 'status')
    list_filter = ('status', 'location')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'subjects')
    actions = ['verify_tutors', 'reject_tutors']

    def verify_tutors(self, request, queryset):
        queryset.update(status='Verified')
    verify_tutors.short_description = "Mark selected tutors as Verified"

    def reject_tutors(self, request, queryset):
        queryset.update(status='Rejected')
    reject_tutors.short_description = "Mark selected tutors as Rejected"
