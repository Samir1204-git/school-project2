from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum, Count


from .models import Payment, Member
from datetime import datetime

import csv
from django.http import HttpResponse


# ===============================
# MONTHLY PAYMENT REPORT
# ===============================
class MonthlyPaymentReportView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        month = request.GET.get("month")
        year = request.GET.get("year")

        if not month or not year:
            return Response(
                {"error": "month and year are required"},
                status=400
            )

        payments = Payment.objects.filter(
            month__iexact=month,
            year=year,
            is_paid=True
        )

        total_amount = payments.aggregate(
            total=Sum("amount")
        )["total"] or 0

        data = {
            "month": month,
            "year": year,
            "total_paid": total_amount,
            "payments_count": payments.count()
        }

        return Response(data)


# ===============================
# YEARLY PAYMENT REPORT
# ===============================
class YearlyPaymentReportView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        year = request.GET.get("year")

        if not year:
            return Response(
                {"error": "year is required"},
                status=400
            )

        payments = Payment.objects.filter(
            year=year,
            is_paid=True
        )

        total_amount = payments.aggregate(
            total=Sum("amount")
        )["total"] or 0

        data = {
            "year": year,
            "total_paid": total_amount,
            "payments_count": payments.count()
        }

        return Response(data)


# =================================
# MEMBER WISE PAYMENT REPORT
# =================================
class MemberWisePaymentReportView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        payments = (
            Payment.objects
            .filter(is_paid=True)
            .values("member", "member__name")
            .annotate(
                total_paid=Sum("amount"),
                payments_count=Count("id")
            )
            .order_by("member__name")
        )

        data = []
        for p in payments:
            data.append({
                "member_id": p["member"],
                "member_name": p["member__name"],
                "total_paid": p["total_paid"] or 0,
                "payments_count": p["payments_count"]
            })

        return Response(data)


# ============================
# UNPAID PAYMENTS REPORT
# ============================
class UnpaidPaymentReportView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        unpaid_payments = (
            Payment.objects
            .filter(is_paid=False)
            .values("member__id", "member__name")
            .annotate(
                total_unpaid=Sum("amount"),
                payments_count=Count("id")
            )
        )

        data = []
        for item in unpaid_payments:
            data.append({
                "member_id": item["member__id"],
                "member_name": item["member__name"],
                "total_unpaid": item["total_unpaid"] or 0,
                "payments_count": item["payments_count"]
            })

        return Response(data)


class DateRangePaymentReportView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from_date = request.GET.get("from_date")
        to_date = request.GET.get("to_date")

        if not from_date or not to_date:
            return Response(
                {"error": "from_date and to_date are required"},
                status=400
            )

        from_date = datetime.strptime(from_date, "%Y-%m-%d").date()
        to_date = datetime.strptime(to_date, "%Y-%m-%d").date()

        payments = Payment.objects.filter(
            is_paid=True,
            paid_on__gte=from_date,
            paid_on__lte=to_date
        )

        total_amount = payments.aggregate(
            total=Sum("amount")
        )["total"] or 0

        data = {
            "from_date": from_date,
            "to_date": to_date,
            "total_paid": total_amount,
            "payments_count": payments.count()
        }

        return Response(data)

class MonthlyPaymentCSVExportView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        month = request.GET.get("month")
        year = request.GET.get("year")

        if not month or not year:
            return Response(
                {"error": "month and year are required"},
                status=400
            )

        payments = Payment.objects.filter(
            month__iexact=month,
            year=year,
            is_paid=True
        ).select_related("member")

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = (
            f'attachment; filename="monthly_report_{month}_{year}.csv"'
        )

        writer = csv.writer(response)
        writer.writerow(["Member Name", "Flat", "Amount", "Paid Date"])

        for payment in payments:
            writer.writerow([
                payment.member.name,
                payment.member.flat_number,
                payment.amount,
                payment.created_at.date()
            ])

        return response


class YearlyPaymentCSVExportView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        year = request.GET.get("year")

        if not year:
            return Response(
                {"error": "year is required"},
                status=400
            )

        payments = Payment.objects.filter(
            created_at__year=year,   # 👈 DOUBLE UNDERSCORE
            is_paid=True
        ).select_related("member")

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="yearly_report_{year}.csv"'

        writer = csv.writer(response)
        writer.writerow(["Member Name", "Flat", "Amount", "Paid Date"])

        for payment in payments:
            writer.writerow([
                payment.member.name,
                payment.member.flat_number,
                payment.amount,
                payment.created_at.date()
            ])

        return response