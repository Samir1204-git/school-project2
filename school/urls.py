from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect


def home(request):
    # root URL ko login page pe bhej do
    return redirect("login")


urlpatterns = [
    path("", home),                     # 👈 THIS IS THE FIX
    path("admin/", admin.site.urls),

    # WEB ROUTES
    path("", include("society.urls")),

    # API ROUTES
    path("api/v1/", include("society.api_urls")),
]