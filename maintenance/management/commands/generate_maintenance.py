from django.core.management.base import BaseCommand
from maintenance.services import generate_monthly_maintenance


class Command(BaseCommand):
    help = "Generate monthly maintenance for all flats"

    def handle(self, *args, **kwargs):
        created = generate_monthly_maintenance()
        self.stdout.write(
            self.style.SUCCESS(
                f"✅ Monthly maintenance generated. New records: {created}"
            )
        )