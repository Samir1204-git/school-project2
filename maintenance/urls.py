from django.urls import path
from .views import GenerateMaintenanceAPIView

urlpatterns = [
    path('generate/', GenerateMaintenanceAPIView.as_view()),
]