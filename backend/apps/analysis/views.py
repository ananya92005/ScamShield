from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import JobCheck
from .serializers import AnalyzeJobInputSerializer, JobCheckSerializer
from .services.orchestrator import analyze_job_posting


class AnalyzeJobView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = AnalyzeJobInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        validated = serializer.validated_data

        result = analyze_job_posting(
            job_description=validated["job_description"],
            company_name=validated["company_name"],
            email=validated["email"],
            url=validated.get("url", ""),
        )

        job_check = JobCheck.objects.create(
            user=request.user,
            job_description=validated["job_description"],
            company_name=validated["company_name"],
            email=validated["email"],
            url=validated.get("url", ""),
            fraud_score=result["fraud_score"],
            risk_level=result["risk_level"],
            result_label=result["result_label"],
            flags=result["flags"],
            explanation=result["explanation"],
            ml_score=result["ml_score"],
            rule_score=result["rule_score"],
            domain_score=result["domain_score"],
            signal_breakdown=result["signal_breakdown"],
        )

        return Response(JobCheckSerializer(job_check).data, status=status.HTTP_201_CREATED)


class JobCheckListView(generics.ListAPIView):
    serializer_class = JobCheckSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = JobCheck.objects.filter(user=self.request.user)
        limit = min(int(self.request.query_params.get("limit", 20)), 100)
        return queryset[:limit]
