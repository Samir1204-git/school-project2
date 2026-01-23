from django.urls import path
from . import views, reports
from .views import (
    MemberListCreateView,
    MemberDetailView,
    FlatListView,
    PaymentListCreateView,
    PaymentDetailView,
)

urlpatterns = [

    # =====================
    # AUTH (API)
    # =====================
    path("login/", views.api_login, name="api_login"),

    # =====================
    # MEMBERS API
    # =====================
    path("members/", MemberListCreateView.as_view()),
    path("members/<int:pk>/", MemberDetailView.as_view()),

    # =====================
    # FLATS API
    # =====================
    path("flats/", FlatListView.as_view()),

    # =====================
    # PAYMENTS API
    # =====================
    path("payments/", PaymentListCreateView.as_view()),
    path("payments/<int:pk>/", PaymentDetailView.as_view()),

    # =====================
    # REPORTS API
    # =====================
    path("reports/payments/monthly/", reports.MonthlyPaymentReportView.as_view()),
    path("reports/payments/yearly/", reports.YearlyPaymentReportView.as_view()),
    path("reports/payments/member-wise/", reports.MemberWisePaymentReportView.as_view()),
    path("reports/payments/unpaid/", reports.UnpaidPaymentReportView.as_view()),
    path("reports/payments/date-range/", reports.DateRangePaymentReportView.as_view()),
    path("reports/payments/monthly/export/", reports.MonthlyPaymentCSVExportView.as_view()),
    path("reports/payments/yearly/export/", reports.YearlyPaymentCSVExportView.as_view()),
]