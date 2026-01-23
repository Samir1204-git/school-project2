from django.contrib import admin
from .models import Maintenance


@admin.register(Maintenance)
class MaintenanceAdmin(admin.ModelAdmin):
    list_display = ("flat", "month", "year", "amount", "is_paid")
    list_filter = ("month", "year", "is_paid")
    search_fields = ("flat__flat_number",)