from django.db import models
from django.conf import settings


class Maintenance(models.Model):
    flat = models.ForeignKey(
        "society.Flat",
        on_delete=models.CASCADE,
        related_name="maintenances"
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    month = models.PositiveSmallIntegerField()  # 1–12
    year = models.PositiveSmallIntegerField()
    is_paid = models.BooleanField(default=False)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("flat", "month", "year")
        ordering = ["-year", "-month"]

    def __str__(self):
        return f"{self.flat} - {self.month}/{self.year}"