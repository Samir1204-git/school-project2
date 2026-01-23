from rest_framework import serializers
from .models import Member, Flat, Payment


# ==================================================
# FLAT SERIALIZER (READ ONLY)
# ==================================================
class FlatSerializer(serializers.ModelSerializer):
    block_name = serializers.CharField(
        source="block.name",
        read_only=True
    )

    owner_username = serializers.CharField(
        source="owner.username",
        read_only=True
    )

    class Meta:
        model = Flat
        fields = [
            "id",
            "flat_number",
            "floor",
            "flat_type",
            "block_name",
            "owner_username",
        ]


# ==================================================
# MEMBER SERIALIZER
# ==================================================
class MemberSerializer(serializers.ModelSerializer):
    # 🔹 READ
    flat = FlatSerializer(read_only=True)

    # 🔹 WRITE
    flat_id = serializers.PrimaryKeyRelatedField(
        queryset=Flat.objects.all(),
        source="flat",
        write_only=True
    )

    class Meta:
        model = Member
        fields = [
            "id",
            "name",
            "phone",
            "flat",
            "flat_id",
        ]

    # ===============================
    # VALIDATION
    # ===============================
    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain digits only"
            )

        if len(value) < 10 or len(value) > 15:
            raise serializers.ValidationError(
                "Phone number must be between 10 and 15 digits"
            )

        return value

    # ===============================
    # Payment Serializer
    # ===============================

class PaymentSerializer(serializers.ModelSerializer):
    member_name = serializers.CharField(source="member.name", read_only=True)

    class Meta:
        model = Payment
        fields = [
            "id",
            "member",
            "member_name",
            "amount",
            "month",
            "year",
            "is_paid",
            "paid_on",
        ]