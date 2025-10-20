# project/graphql_views.py
import graphene
from graphene_django.views import GraphQLView
from django.contrib.auth import get_user_model
from graphql import GraphQLError
from rest_framework.authtoken.models import Token


User = get_user_model()

from graphene_django.views import GraphQLView
from rest_framework.authtoken.models import Token

class TokenGraphQLView(GraphQLView):
    """
    Custom GraphQL view that validates token from Authorization header
    """

    def get_context(self, request):
        # Default context dict
        context = super().get_context(request)

        auth_header = request.headers.get("Authorization", "")
        if not auth_header or (auth_header and auth_header.startswith("Bearer ") == False):
            raise GraphQLError("Authorization header missing or invalid")
        try:
            token_value = auth_header.split(" ")[1]
            token_obj = Token.objects.get(key=token_value)
            request.user = token_obj.user
        except Token.DoesNotExist:
            raise GraphQLError("Token Not validated.")
        return context

