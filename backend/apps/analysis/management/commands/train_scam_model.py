from django.core.management.base import BaseCommand

from ml.train import train_model


class Command(BaseCommand):
    help = "Train the scam detection model and save artifacts."

    def handle(self, *args, **options):
        results = train_model()
        self.stdout.write(self.style.SUCCESS("Model training complete."))
        self.stdout.write(f"Accuracy: {results['accuracy']}")
        self.stdout.write(f"F1: {results['f1']}")
