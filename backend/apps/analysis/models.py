from django.conf import settings
from django.db import models


class RiskLevel(models.TextChoices):
    LOW = "Low", "Low"
    MEDIUM = "Medium", "Medium"
    HIGH = "High", "High"


class JobCheck(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="job_checks")
    job_description = models.TextField()
    company_name = models.CharField(max_length=255)
    email = models.EmailField()
    url = models.URLField(blank=True)
    fraud_score = models.PositiveSmallIntegerField()
    risk_level = models.CharField(max_length=10, choices=RiskLevel.choices)
    result_label = models.CharField(max_length=10)
    flags = models.JSONField(default=list)
    explanation = models.TextField()
    ml_score = models.FloatField(default=0)
    rule_score = models.FloatField(default=0)
    domain_score = models.FloatField(default=0)
    signal_breakdown = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return f"{self.company_name} - {self.fraud_score}"
