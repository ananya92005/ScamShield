from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="JobCheck",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("job_description", models.TextField()),
                ("company_name", models.CharField(max_length=255)),
                ("email", models.EmailField(max_length=254)),
                ("url", models.URLField(blank=True)),
                ("fraud_score", models.PositiveSmallIntegerField()),
                ("risk_level", models.CharField(choices=[("Low", "Low"), ("Medium", "Medium"), ("High", "High")], max_length=10)),
                ("result_label", models.CharField(max_length=10)),
                ("flags", models.JSONField(default=list)),
                ("explanation", models.TextField()),
                ("signal_breakdown", models.JSONField(default=dict)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="job_checks", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ("-created_at",)},
        ),
    ]
