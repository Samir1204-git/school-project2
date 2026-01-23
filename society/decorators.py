from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        user = request.user

        if not user.is_authenticated:
            return redirect("login")

        if getattr(user, "role", None) == "ADMIN":
            return view_func(request, *args, **kwargs)

        messages.error(request, "Admin access required ❌")
        return redirect("dashboard")

    return wrapper


def treasurer_or_admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        user = request.user

        if not user.is_authenticated:
            return redirect("login")

        if getattr(user, "role", None) in ["ADMIN", "TREASURER"]:
            return view_func(request, *args, **kwargs)

        messages.error(request, "You don’t have permission ❌")
        return redirect("dashboard")

    return wrapper