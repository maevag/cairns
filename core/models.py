from django.conf import settings
from django.db import models


class Diet(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self) -> str:
        return self.name


class Food(models.Model):
    class Category(models.TextChoices):
        STARCHES = "starches", "féculents"
        PROTEINS = "proteins", "protéines"
        FATS = "fats", "lipides"
        DRIED_FRUITS = "dried_fruits", "fruits secs"
        SNACKS = "snacks", "snacks"

    name = models.CharField(max_length=120, unique=True)
    category = models.CharField(max_length=30, choices=Category.choices)

    def __str__(self) -> str:
        return self.name


class Profile(models.Model):
    class Gender(models.TextChoices):
        MALE = "male", "male"
        FEMALE = "female", "female"

    class StoveType(models.TextChoices):
        GAS = "gas", "gas"
        ALCOHOL = "alcohol", "alcohol"
        ESBIT = "esbit", "esbit"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profiles",
    )
    first_name = models.CharField(max_length=80, blank=True)
    gender = models.CharField(max_length=10, choices=Gender.choices, blank=True)
    body_weight = models.PositiveIntegerField(null=True, blank=True)
    backpack_volume = models.PositiveIntegerField(null=True, blank=True)
    food_weight_max = models.PositiveIntegerField(null=True, blank=True)
    has_portable_stove = models.BooleanField(default=False)
    stove_type = models.CharField(
        max_length=10,
        choices=StoveType.choices,
        blank=True,
    )
    gas_tank_weight = models.PositiveIntegerField(null=True, blank=True)
    diets = models.ManyToManyField(Diet, blank=True, related_name="profiles")
    food_intolerances = models.ManyToManyField(
        Food,
        blank=True,
        related_name="intolerant_profiles",
    )
    food_dislikes = models.ManyToManyField(
        Food,
        blank=True,
        related_name="dislike_profiles",
    )
    updated_on = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.user} profile"


class Trek(models.Model):
    class StoveType(models.TextChoices):
        GAS = "gas", "gaz"
        ALCOHOL = "alcohol", "alcool"
        ESBIT = "esbit", "esbit"

    class CookingConstraint(models.TextChoices):
        HOT = "hot", "hot"
        COLD = "cold", "cold"
        MIXED = "mixed", "mixed"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="treks",
    )
    name = models.CharField(max_length=120)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    num_days = models.PositiveIntegerField()
    distance = models.PositiveIntegerField()
    total_elevation_gain = models.PositiveIntegerField()
    max_altitude = models.PositiveIntegerField()
    food_weight_max = models.PositiveIntegerField(null=True, blank=True)
    has_portable_stove = models.BooleanField(null=True, blank=True)
    stove_type = models.CharField(
        max_length=10,
        choices=StoveType.choices,
        blank=True,
    )
    gas_available = models.PositiveIntegerField(null=True, blank=True)
    cooking_constraint = models.CharField(
        max_length=10,
        choices=CookingConstraint.choices,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name


class TrekDay(models.Model):
    class CookingConstraint(models.TextChoices):
        HOT = "hot", "hot"
        COLD = "cold", "cold"
        MIXED = "mixed", "mixed"

    trek = models.ForeignKey(
        Trek,
        on_delete=models.CASCADE,
        related_name="days",
    )
    day_number = models.PositiveIntegerField()
    date = models.DateField()
    distance_km = models.PositiveIntegerField()
    elevation_gain = models.PositiveIntegerField()
    cooking_constraint = models.CharField(
        max_length=10,
        choices=CookingConstraint.choices,
        blank=True,
    )

    def __str__(self) -> str:
        return f"{self.trek} day {self.day_number}"


class Recipe(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.name


class Meal(models.Model):
    class MealType(models.TextChoices):
        BREAKFAST = "breakfast", "breakfast"
        MORNING_SNACK = "morning_snack", "morning_snack"
        LUNCH = "lunch", "lunch"
        AFTERNOON_SNACK = "afternoon_snack", "afternoon_snack"
        DINNER = "dinner", "dinner"

    day = models.ForeignKey(
        TrekDay,
        on_delete=models.CASCADE,
        related_name="meals",
    )
    meal_type = models.CharField(max_length=20, choices=MealType.choices)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    weight_g = models.PositiveIntegerField()
    calories = models.PositiveIntegerField()
    cooking_required = models.BooleanField(default=False)
    recipe = models.ForeignKey(
        Recipe,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="meals",
    )
    foods = models.ManyToManyField(
        Food,
        through="MealFood",
        related_name="meals",
        blank=True,
    )

    def __str__(self) -> str:
        return self.name


class MealFood(models.Model):
    meal = models.ForeignKey(
        Meal,
        on_delete=models.CASCADE,
        related_name="meal_foods",
    )
    food = models.ForeignKey(
        Food,
        on_delete=models.CASCADE,
        related_name="meal_foods",
    )
    weight_g = models.PositiveIntegerField()

    class Meta:
        unique_together = ("meal", "food")

    def __str__(self) -> str:
        return f"{self.meal} - {self.food}"


class ChatMessage(models.Model):
    class Role(models.TextChoices):
        USER = "user", "user"
        ASSISTANT = "assistant", "assistant"

    trek = models.ForeignKey(
        Trek,
        on_delete=models.CASCADE,
        related_name="chat_messages",
    )
    role = models.CharField(max_length=10, choices=Role.choices)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.role} - {self.created_at}"
