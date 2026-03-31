from django.urls import path

from .views import AnalyzeJobView, JobCheckListView

urlpatterns = [
    path("analyze-job/", AnalyzeJobView.as_view(), name="analyze-job"),
    path("job-checks/", JobCheckListView.as_view(), name="job-checks"),
]
