from django.contrib import admin

from .models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "job_check", "created_at")
    search_fields = ("user__email", "reason")
