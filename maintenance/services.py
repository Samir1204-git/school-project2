from datetime import date
from django.db import IntegrityError
from society.models import Flat
from .models import Maintenance


def generate_monthly_maintenance(amount=2000, user=None):
    today = date.today()
    month = today.month        # ✅ safer
    year = today.year

    created_count = 0
    skipped_count = 0

    for flat in Flat.objects.all():
        try:
            Maintenance.objects.create(
                flat=flat,
                amount=amount,
                month=month,
                year=year,
                created_by=user
            )
            created_count += 1
        except IntegrityError:
            skipped_count += 1

    return created_count, skipped_count