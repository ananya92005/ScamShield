from rest_framework import serializers

from .models import JobCheck


class AnalyzeJobInputSerializer(serializers.Serializer):
    job_description = serializers.CharField(min_length=20)
    company_name = serializers.CharField(max_length=255)
    email = serializers.EmailField()
    url = serializers.URLField(required=False, allow_blank=True)


class JobCheckSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobCheck
        fields = (
            "id",
            "job_description",
            "company_name",
            "email",
            "url",
            "fraud_score",
            "risk_level",
            "result_label",
            "flags",
            "explanation",
            "ml_score",
            "rule_score",
            "domain_score",
            "signal_breakdown",
            "created_at",
        )
        read_only_fields = fields
