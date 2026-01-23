from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # WEB ROUTES
    path("", include("society.urls")),
]