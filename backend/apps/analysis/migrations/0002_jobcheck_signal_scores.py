from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("analysis", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="jobcheck",
            name="domain_score",
            field=models.FloatField(default=0),
        ),
        migrations.AddField(
            model_name="jobcheck",
            name="ml_score",
            field=models.FloatField(default=0),
        ),
        migrations.AddField(
            model_name="jobcheck",
            name="rule_score",
            field=models.FloatField(default=0),
        ),
    ]
