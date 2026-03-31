from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/auth/", include("apps.accounts.urls")),
    path("api/v1/", include("apps.analysis.urls")),
    path("api/v1/", include("apps.reports.urls")),
    path("api/auth/", include("apps.accounts.urls")),
    path("api/", include("apps.analysis.urls")),
    path("api/", include("apps.reports.urls")),
]
