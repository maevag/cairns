from django.contrib import admin

from .models import (
    ChatMessage,
    Food,
    Meal,
    MealFood,
    Recipe,
    Trek,
    TrekDay,
)


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ("trek", "role", "created_at")
    readonly_fields = ("trek", "role", "content", "created_at")
    ordering = ("-created_at",)

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


admin.site.register(Food)
admin.site.register(Trek)
admin.site.register(TrekDay)
admin.site.register(Meal)
admin.site.register(MealFood)
admin.site.register(Recipe)
