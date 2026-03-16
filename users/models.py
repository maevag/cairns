from django.conf import settings
from django.db import models

class Profile(models.Model):
    class Gender(models.TextChoices):
        MALE = "male", "male"
        FEMALE = "female", "female"

    class StoveType(models.TextChoices):
        GAS = "gas", "gas"
        ALCOHOL = "alcohol", "alcohol"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profiles",
    )
    first_name = models.CharField(max_length=80)
    gender = models.CharField(max_length=10, choices=Gender.choices)
    body_weight_kg = models.PositiveIntegerField(null=True, blank=True)
    backpack_volume_l = models.PositiveIntegerField(null=True, blank=True)
    food_weight_max_g = models.PositiveIntegerField(null=True, blank=True)
    has_portable_stove = models.BooleanField(default=False)
    stove_type = models.CharField(
        null=True,
        max_length=10,
        choices=StoveType.choices,
        blank=True,
    )
    gas_tank_weight_g = models.PositiveIntegerField(null=True, blank=True)
    diets = models.JSONField(default=list)
    food_intolerances = models.JSONField(default=list)

    updated_on = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together=["user", "first_name"]

    def __str__(self) -> str:
        return f"Profil de {self.first_name} ({self.user.username})"
