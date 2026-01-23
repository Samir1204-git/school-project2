from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication

from .services import generate_monthly_maintenance
from .permissions import IsAdminTreasurerOrReadOnly


class GenerateMaintenanceAPIView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAdminTreasurerOrReadOnly]

    def post(self, request):
        amount = request.data.get("amount", 2000)

        created, skipped = generate_monthly_maintenance(
            amount=amount,
            user=request.user
        )

        return Response(
            {
                "message": "Maintenance generation completed",
                "created": created,
                "skipped": skipped,
            },
            status=status.HTTP_201_CREATED
        )