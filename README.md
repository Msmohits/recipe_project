# Recipe Project

This is a **Recipe Management Application** built with **Django**, **Django REST Framework**, and **Graphene-Django** (GraphQL). Users can create and manage **Ingredients** and **Recipes**.

---

## Features

- **Ingredients**
  - Create, update, and delete ingredients.
  - List ingredients with filters and pagination.

- **Recipes**
  - Create recipes and connect multiple ingredients in a single request.
  - View recipe details with all its ingredients.
  - Calculate and display `ingredient_count` for each recipe.
  - Add/remove ingredients from a recipe.

- **Authentication**
  - GraphQL endpoints require authenticated users.
  - Supports token-based authentication.

---

## Tech Stack

- **Backend:** Django, Django REST Framework
- **GraphQL:** Graphene-Django
- **Database:** PostgreSQL (or any supported DB)
- **Authentication:** Django Token / JWT

---

## API / GraphQL Endpoint

### GraphQL Endpoint (Playground available)
- `/graphql/`
- Supports queries and mutations for Ingredients and Recipes.
- Requires authentication.
- Token Format: {
  "Authorization": "Bearer 82b56a24f174e51a1b466d7345764442db6537da"
}


##Setup Instructions
```bash
# Clone the repository
git clone git@github.com:Msmohits/recipe_project.git
cd recipe_project

# Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# .venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run the development server
python manage.py runserver
