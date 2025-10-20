from django.contrib import admin
from recipe.models import Ingredient, Recipe

# Register your models here.

@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description", "created_at")
    list_per_page = 10
    search_fields = ("name",)


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "ingredient_count", "created_at")
    list_per_page = 10
    search_fields = ("title",)
