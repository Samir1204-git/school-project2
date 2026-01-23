# ======================================================
# DJANGO IMPORTS (WEB)
# ======================================================
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q

# ======================================================
# DRF IMPORTS (API)
# ======================================================
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authentication import TokenAuthentication
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import api_view, permission_classes, authentication_classes

# ======================================================
# LOCAL IMPORTS
# ======================================================
from .models import Member, Contact, Flat, Payment
from .forms import MemberForm, ContactForm, RegisterForm
from .serializers import (
    MemberSerializer,
    FlatSerializer,
    PaymentSerializer
)
from .decorators import admin_required, treasurer_or_admin_required
from .permissions import IsAdminTreasurerReadOnly

# ======================================================
# DASHBOARD (WEB)
# ======================================================
def home_redirect(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return redirect("login")

@login_required
def dashboard(request):
    context = {
        "total_members": Member.objects.count(),
        "total_flats": Flat.objects.count(),
        "total_payments": Payment.objects.count(),
    }
    return render(request, "dashboard.html", context)

# ======================================================
# MEMBERS (WEB)
# ======================================================
@treasurer_or_admin_required
def members_list(request):
    query = request.GET.get("q")
    members = Member.objects.all().order_by("-id")

    if query:
        members = members.filter(
            Q(name__icontains=query) |
            Q(phone__icontains=query)
        )

    paginator = Paginator(members, 5)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "members_list.html", {"page_obj": page_obj})


@admin_required
def add_member(request):
    form = MemberForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Member added successfully ✅")
        return redirect("members_list")
    return render(request, "add_member.html", {"form": form})


@admin_required
def edit_member(request, id):
    member = get_object_or_404(Member, id=id)
    form = MemberForm(request.POST or None, instance=member)
    if form.is_valid():
        form.save()
        messages.success(request, "Member updated successfully ✏️")
        return redirect("members_list")
    return render(request, "edit_member.html", {"form": form})


@admin_required
def delete_member(request, id):
    member = get_object_or_404(Member, id=id)
    member.delete()
    messages.success(request, "Member deleted successfully 🗑️")
    return redirect("members_list")

# ======================================================
# CONTACT (WEB)
# ======================================================
def contact(request):
    form = ContactForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Message sent successfully 📩")
        return redirect("contact")
    return render(request, "contact.html", {"form": form})


@admin_required
def contact_list(request):
    contacts = Contact.objects.all().order_by("-created_at")
    paginator = Paginator(contacts, 5)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "contact_list.html", {"page_obj": page_obj})


@admin_required
def delete_contact(request, id):
    contact = get_object_or_404(Contact, id=id)
    contact.delete()
    messages.success(request, "Contact deleted successfully 🗑️")
    return redirect("contact_list")

# ======================================================
# AUTH (WEB)
# ======================================================
def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Account created successfully 🎉")
        return redirect("dashboard")
    return render(request, "register.html", {"form": form})


def user_login(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )
        if user:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Invalid credentials ❌")
    return render(request, "login.html")


@login_required
def user_logout(request):
    logout(request)
    return redirect("login")

# ======================================================
# API LOGIN (TOKEN AUTH)
# ======================================================
@api_view(["POST"])
@permission_classes([AllowAny])
@authentication_classes([])
def api_login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if not username or not password:
        return Response(
            {"error": "Username and password required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(username=username, password=password)

    if not user:
        return Response(
            {"error": "Invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )

    token, _ = Token.objects.get_or_create(user=user)

    return Response(
        {
            "token": token.key,
            "username": user.username,
            "role": user.role,
        },
        status=status.HTTP_200_OK
    )

# ======================================================
# MEMBERS API
# ======================================================
class MemberListCreateView(ListCreateAPIView):
    queryset = Member.objects.all().order_by("-id")
    serializer_class = MemberSerializer
    permission_classes = [IsAdminTreasurerReadOnly]
    authentication_classes = [TokenAuthentication]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["name", "phone"]
    ordering_fields = ["id", "name"]


class MemberDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Member.objects.all()
    serializer_class = MemberSerializer
    permission_classes = [IsAdminTreasurerReadOnly]
    authentication_classes = [TokenAuthentication]

# ======================================================
# FLATS API
# ======================================================
class FlatListView(ListCreateAPIView):
    queryset = Flat.objects.all()
    serializer_class = FlatSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

# ======================================================
# PAYMENTS API
# ======================================================
class PaymentListCreateView(ListCreateAPIView):
    queryset = Payment.objects.all().order_by("-paid_on")
    serializer_class = PaymentSerializer
    permission_classes = [IsAdminTreasurerReadOnly]
    authentication_classes = [TokenAuthentication]


class PaymentDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAdminTreasurerReadOnly]
    authentication_classes = [TokenAuthentication]


from django.contrib.auth import get_user_model
from django.http import HttpResponse

def create_admin_once(request):
    User = get_user_model()

    if not User.objects.filter(username="admin").exists():
        User.objects.create_superuser(
            username="admin",
            password="admin123",
            email="admin@example.com"
        )
        return HttpResponse("Admin created successfully")

    return HttpResponse("Admin already exists")