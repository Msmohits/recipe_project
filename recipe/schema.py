import graphene
from graphene_django import DjangoObjectType
from graphene import relay
from graphene_django.filter import DjangoFilterConnectionField
import django_filters
from graphql import GraphQLError

from .models import Ingredient, Recipe
from .serializers import IngredientSerializer, RecipeSerializer

# Filters
class IngredientFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(field_name="name", lookup_expr="icontains")

    class Meta:
        model = Ingredient
        fields = {
            "name": ["icontains"],
        }

class RecipeFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(field_name="title", lookup_expr="icontains")

    class Meta:
        model = Recipe
        fields = {
            "title": ["icontains"],
        }

# nodes
class IngredientNode(DjangoObjectType):
    class Meta:
        model = Ingredient
        interfaces = (relay.Node,)
        filterset_class = IngredientFilter
        fields = ("id", "name", "description", "created_at")

class RecipeNode(DjangoObjectType):
    ingredient_count = graphene.Int()

    class Meta:
        model = Recipe
        interfaces = (relay.Node,)
        filterset_class = RecipeFilter
        fields = ("id", "title", "description", "ingredients", "created_at")

    def resolve_ingredient_count(self, info):
        return self.ingredients.count()

# Mutations
class CreateIngredient(graphene.Mutation):
    ingredient = graphene.Field(IngredientNode)

    class Arguments:
        name = graphene.String(required=True)
        description = graphene.String()

    def mutate(self, info, name, description=None):
        user = info.context.user
        if not user or not user.is_authenticated:
            raise GraphQLError("Authentication required")
        data = {"name": name, "description": description or ""}
        serializer = IngredientSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()
        return CreateIngredient(ingredient=instance)

class UpdateIngredient(graphene.Mutation):
    ingredient = graphene.Field(IngredientNode)

    class Arguments:
        id = graphene.ID(required=True)
        name = graphene.String()
        description = graphene.String()

    def mutate(self, info, id, name=None, description=None):
        user = info.context.user
        if not user or not user.is_authenticated:
            raise GraphQLError("Authentication required")
        try:
            ingredient = Ingredient.objects.get(pk=id)
        except Ingredient.DoesNotExist:
            raise GraphQLError("Ingredient not found")
        serializer = IngredientSerializer(ingredient, data={"name": name or ingredient.name, "description": description or ingredient.description})
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()
        return UpdateIngredient(ingredient=instance)

class DeleteIngredient(graphene.Mutation):
    ok = graphene.Boolean()

    class Arguments:
        id = graphene.ID(required=True)

    def mutate(self, info, id):
        user = info.context.user
        if not user or not user.is_authenticated:
            raise GraphQLError("Authentication required")
        try:
            ingredient = Ingredient.objects.get(pk=id)
            ingredient.delete()
            return DeleteIngredient(ok=True)
        except Ingredient.DoesNotExist:
            raise GraphQLError("Ingredient not found")

class CreateRecipe(graphene.Mutation):
    recipe = graphene.Field(RecipeNode)

    class Arguments:
        title = graphene.String(required=True)
        description = graphene.String()
        ingredient_ids = graphene.List(graphene.ID)

    def mutate(self, info, title, description=None, ingredient_ids=None):
        user = info.context.user
        if not user or not user.is_authenticated:
            raise GraphQLError("Authentication required")
        data = {"title": title, "description": description or ""}
        if ingredient_ids:
            data["ingredient_ids"] = ingredient_ids
        serializer = RecipeSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save()
        return CreateRecipe(recipe=instance)

class AddIngredientToRecipe(graphene.Mutation):
    recipe = graphene.Field(RecipeNode)

    class Arguments:
        recipe_id = graphene.ID(required=True)
        ingredient_id = graphene.ID(required=True)

    def mutate(self, info, recipe_id, ingredient_id):
        user = info.context.user
        if not user or not user.is_authenticated:
            raise GraphQLError("Authentication required")
        try:
            recipe = Recipe.objects.get(pk=recipe_id)
            ingredient = Ingredient.objects.get(pk=ingredient_id)
        except (Recipe.DoesNotExist, Ingredient.DoesNotExist):
            raise GraphQLError("Invalid IDs")
        recipe.ingredients.add(ingredient)
        return AddIngredientToRecipe(recipe=recipe)

class RemoveIngredientFromRecipe(graphene.Mutation):
    recipe = graphene.Field(RecipeNode)

    class Arguments:
        recipe_id = graphene.ID(required=True)
        ingredient_id = graphene.ID(required=True)

    def mutate(self, info, recipe_id, ingredient_id):
        user = info.context.user
        if not user or not user.is_authenticated:
            raise GraphQLError("Authentication required")
        try:
            recipe = Recipe.objects.get(pk=recipe_id)
            ingredient = Ingredient.objects.get(pk=ingredient_id)
        except (Recipe.DoesNotExist, Ingredient.DoesNotExist):
            raise GraphQLError("Invalid IDs")
        recipe.ingredients.remove(ingredient)
        return RemoveIngredientFromRecipe(recipe=recipe)

# Query
class Query(graphene.ObjectType):
    ingredient = relay.Node.Field(IngredientNode)
    all_ingredients = DjangoFilterConnectionField(IngredientNode)
    recipe = relay.Node.Field(RecipeNode)
    all_recipes = DjangoFilterConnectionField(RecipeNode)

class Mutation(graphene.ObjectType):
    create_ingredient = CreateIngredient.Field()
    update_ingredient = UpdateIngredient.Field()
    delete_ingredient = DeleteIngredient.Field()
    create_recipe = CreateRecipe.Field()
    add_ingredient_to_recipe = AddIngredientToRecipe.Field()
    remove_ingredient_from_recipe = RemoveIngredientFromRecipe.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)
