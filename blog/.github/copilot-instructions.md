# Copilot Instructions for AI Coding Agents

## Project Overview
- This is a Django-based blog application. The main app is `app/` within the `blog/` Django project.
- The project uses SQLite by default (`db.sqlite3`).
- Media files (e.g., post images) are stored in `media/post_image/`.

## Key Components
- `app/models.py`: Contains Django models (e.g., `Post`).
- `app/views.py`: Handles HTTP requests and responses.
- `app/urls.py`: App-level URL routing.
- `blog/urls.py`: Project-level URL routing.
- `app/templates/`: HTML templates for rendering views.
- `app/admin.py`: Django admin customizations.

## Developer Workflows
- **Run the development server:**
  ```powershell
  python manage.py runserver
  ```
- **Apply migrations:**
  ```powershell
  python manage.py makemigrations
  python manage.py migrate
  ```
- **Create a superuser for admin:**
  ```powershell
  python manage.py createsuperuser
  ```
- **Run tests:**
  ```powershell
  python manage.py test
  ```

## Project Conventions
- All Django apps are located in `app/`.
- Templates are stored in `app/templates/` and follow Django's template inheritance (see `base.html`).
- Static/media files are managed via Django's settings and stored in `media/`.
- Use Django's ORM for all database access; avoid raw SQL unless necessary.
- Use class-based or function-based views as appropriate; see `views.py` for examples.

## Integration & Dependencies
- Uses Django 5.x and Pillow for image handling.
- MySQL client is present but SQLite is default; check `settings.py` for DB config.
- All dependencies are managed via the Python virtual environment in `env/`.

## Examples
- To add a new model, edit `models.py`, run `makemigrations` and `migrate`.
- To add a new view, update `views.py`, map it in `urls.py`, and create a template in `templates/`.

## References
- `manage.py`: Entrypoint for all Django management commands.
- `settings.py`: Project configuration (DB, static/media, installed apps).

---

*Update this file as project structure or conventions evolve. For more, see https://aka.ms/vscode-instructions-docs.*
