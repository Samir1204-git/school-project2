from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Member
from .serializers import MemberSerializer


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def members_api(request):

    # 🔹 GET → list members
    if request.method == "GET":
        members = Member.objects.all()
        serializer = MemberSerializer(members, many=True)
        return Response(serializer.data)

    # 🔹 POST → create member
    if request.method == "POST":
        serializer = MemberSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Member created successfully"},
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)