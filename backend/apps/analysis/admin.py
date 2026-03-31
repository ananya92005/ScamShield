from django.contrib import admin

from .models import JobCheck


@admin.register(JobCheck)
class JobCheckAdmin(admin.ModelAdmin):
    list_display = ("company_name", "email", "fraud_score", "risk_level", "created_at")
    search_fields = ("company_name", "email")
    readonly_fields = ("created_at",)
