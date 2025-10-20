from django.db import models

# Create your models here.
from django.db import models

class Ingredient(models.Model):
    name = models.CharField(max_length=200, unique=True, db_index=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Recipe(models.Model):
    title = models.CharField(max_length=255, unique=True, db_index=True)
    description = models.TextField(blank=True)
    ingredients = models.ManyToManyField(Ingredient, related_name="recipe", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def ingredient_count(self):
        return self.ingredients.count()

    def __str__(self):
        return self.title
