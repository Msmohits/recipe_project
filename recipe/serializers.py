from rest_framework import serializers
from .models import Ingredient, Recipe

class IngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = ["id", "name", "description", "created_at"]

class RecipeSerializer(serializers.ModelSerializer):
    ingredient_ids = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Ingredient.objects.all(), write_only=True, required=False
    )
    ingredients = IngredientSerializer(many=True, read_only=True)

    class Meta:
        model = Recipe
        fields = ["id", "title", "description", "ingredients", "ingredient_ids", "created_at"]

    def create(self, validated_data):
        ing_ids = validated_data.pop("ingredient_ids", [])
        recipe = Recipe.objects.create(**validated_data)
        if ing_ids:
            recipe.ingredients.set(ing_ids)
        return recipe

    def update(self, instance, validated_data):
        ing_ids = validated_data.pop("ingredient_ids", None)
        for k, v in validated_data.items():
            setattr(instance, k, v)
        instance.save()
        if ing_ids is not None:
            instance.ingredients.set(ing_ids)
        return instance
