# Cairns Project Guidelines

## Overview

Cairns is a Django-based web application for planning trek meals and managing hiking logistics. The app helps users create profiles, plan multi-day treks, and manage meal planning with dietary constraints.

## Tech Stack

- **Backend**: Django 6.0+ (Python 3.12+)
- **Database**: PostgreSQL
- **Frontend**: TailwindCSS v4 + DaisyUI
- **Package Manager**: Poetry
- **Environment**: python-dotenv for local development

## Architecture

### Core Models

The data model centers around trek planning with these key entities:

- **Profile**: User hiking profiles with dietary restrictions, gear, and preferences
- **Trek**: Multi-day trek planning with dates, distance, elevation
- **TrekDay**: Individual trek days with specific constraints
- **Meal**: Meals with nutritional info, cooking requirements
- **Food**: Food items with categories (starches, proteins, fats, dried fruits, snacks)
- **Recipe**: Meal recipes with food ingredients via MealFood through-table
- **ChatMessage**: Conversation history for trek planning (user/assistant)
- **Diet**: Dietary preference tags (vegan, vegetarian, etc.)

See [core/models.py](../core/models.py) for the complete data schema.

### Project Structure

```
cairns/          # Django project config (settings, urls, wsgi/asgi)
core/            # Main Django app with models, views, admin
  templates/     # Django templates
  static/css/    # TailwindCSS v4 source and compiled output
ux/              # Wireframes and design assets
```

## Development Workflow

### Setup

```bash
# Install dependencies
poetry install

# Activate virtual environment
poetry shell

# Set up database (see .env configuration below)
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

### Environment Configuration

Create a `.env` file in the project root with:

```
DB_NAME=cairns
DB_USER=<your_username>
DB_PASSWORD=<optional>
DB_HOST=localhost
DB_PORT=5432
```

Default values in [cairns/settings.py](../cairns/settings.py) work for local PostgreSQL setup.

### Database Migrations

```bash
# After model changes
python manage.py makemigrations
python manage.py migrate
```

### CSS Development

TailwindCSS v4 is configured with DaisyUI plugin. Source: [core/static/css/input.css](../core/static/css/input.css)

The compiled output.css is loaded in templates. Changes to input.css require rebuilding (implementation TBD).

## Code Conventions

### Models

- Use `TextChoices` for enums (see Category, Gender, StoveType, etc.)
- Bilingual choice labels where applicable (French + English)
- Explicit `related_name` on all ForeignKey/ManyToMany fields
- Type hints in `__str__()` methods: `-> str`
- Use `blank=True` for optional fields, `null=True` for optional database fields

### Admin

- Register all models in [core/admin.py](../core/admin.py)
- ChatMessage is read-only in admin (no add/delete permissions)
- Use `@admin.register()` decorator for custom admin classes

### Settings

- Keep `SECRET_KEY` insecure for development only
- Load environment variables via `python-dotenv`
- Database config uses `os.environ.get()` with sensible defaults

## Testing

Currently minimal test coverage. Run tests with:

```bash
python manage.py test
```

## Key Files to Reference

- [core/models.py](../core/models.py) - complete data model with all relationships
- [cairns/settings.py](../cairns/settings.py) - project configuration
- [core/admin.py](../core/admin.py) - admin customization patterns
- [core/templates/index.html](../core/templates/index.html) - template structure with TailwindCSS

## Common Pitfalls

- PostgreSQL must be running locally before migrations
- Poetry virtualenv path: `.venv` is gitignored - use `poetry shell` or `poetry run`
- Static files: Remember `{% load static %}` in templates
- DaisyUI components require the compiled output.css - ensure build process runs after CSS changes
