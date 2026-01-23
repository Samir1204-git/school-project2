from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings


# ==================================================
# CUSTOM USER (SINGLE SOURCE OF TRUTH)
# ==================================================
class User(AbstractUser):
    ROLE_ADMIN = "ADMIN"
    ROLE_TREASURER = "TREASURER"
    ROLE_RESIDENT = "RESIDENT"
    ROLE_GUARD = "GUARD"

    ROLE_CHOICES = (
        (ROLE_ADMIN, "Admin"),
        (ROLE_TREASURER, "Treasurer"),
        (ROLE_RESIDENT, "Resident"),
        (ROLE_GUARD, "Guard"),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=ROLE_RESIDENT
    )

    def __str__(self):
        return f"{self.username} [{self.role}]"


# ==================================================
# SOCIETY
# ==================================================
class Society(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Societies"

    def __str__(self):
        return self.name


# ==================================================
# BLOCK
# ==================================================
class Block(models.Model):
    society = models.ForeignKey(
        Society,
        on_delete=models.CASCADE,
        related_name="blocks"
    )
    name = models.CharField(max_length=50)
    total_floors = models.PositiveIntegerField()

    class Meta:
        unique_together = ("society", "name")

    def __str__(self):
        return f"{self.society.name} - Block {self.name}"


# ==================================================
# FLAT
# ==================================================
class Flat(models.Model):
    block = models.ForeignKey(
        Block,
        on_delete=models.CASCADE,
        related_name="flats"
    )
    flat_number = models.CharField(max_length=10)
    floor = models.PositiveIntegerField()

    FLAT_TYPE_CHOICES = (
        ("1BHK", "1 BHK"),
        ("2BHK", "2 BHK"),
        ("3BHK", "3 BHK"),
    )

    flat_type = models.CharField(
        max_length=10,
        choices=FLAT_TYPE_CHOICES
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="owned_flats",
        limit_choices_to={"role": "RESIDENT"}
    )

    class Meta:
        unique_together = ("block", "flat_number")

    def __str__(self):
        return f"{self.block} - Flat {self.flat_number}"


# ==================================================
# MEMBER (OCCUPANT)
# ==================================================
class Member(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    flat = models.ForeignKey(
        Flat,
        on_delete=models.CASCADE,
        related_name="members"
    )
    created_at = models.DateTimeField(auto_now_add=True)  # ✅ FIXED

    def __str__(self):
        return self.name


# ==================================================
# CONTACT
# ==================================================
class Contact(models.Model):
    society = models.ForeignKey(
        Society,
        on_delete=models.CASCADE,
        related_name="contacts"
    )
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.email}"


# ==================================================
# PAYMENT (FOR MAINTENANCE)
# ==================================================
class Payment(models.Model):
    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    amount = models.PositiveIntegerField()
    month = models.CharField(max_length=20)
    year = models.PositiveIntegerField()

    is_paid = models.BooleanField(default=False)
    paid_on = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return f"{self.member.name} - {self.month}/{self.year}"