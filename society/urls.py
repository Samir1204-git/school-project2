from django.urls import path
from . import views

urlpatterns = [

    # =====================
    # AUTH (WEB)
    # =====================
    path("", views.user_login, name="login"),
    path("login/", views.user_login, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.user_logout, name="logout"),

    # =====================
    # DASHBOARD
    # =====================
    path("dashboard/", views.dashboard, name="dashboard"),

    # =====================
    # MEMBERS (WEB)
    # =====================
    path("members/", views.members_list, name="members_list"),
    path("members/add/", views.add_member, name="add_member"),
    path("members/edit/<int:id>/", views.edit_member, name="edit_member"),
    path("members/delete/<int:id>/", views.delete_member, name="delete_member"),

    # =====================
    # CONTACT
    # =====================
    path("contact/", views.contact, name="contact"),
    path("contacts/", views.contact_list, name="contact_list"),
    path("contacts/delete/<int:id>/", views.delete_contact, name="delete_contact"),
]