# Django TODO Application

A simple TODO application built with Django that allows users to create, edit, delete, assign due dates, and mark TODOs as resolved.

## Features

- ✅ Create new TODO items
- ✏️ Edit existing TODOs
- 🗑️ Delete TODOs
- 📅 Assign due dates
- ✔️ Mark TODOs as resolved/unresolved

## Technology Stack

- **Framework**: Django 5.2.8
- **Database**: SQLite (default)
- **Package Manager**: `uv` (recommended) or `pip`
- **Python Version**: 3.14+

## Project Structure

```
01-todo/
├── config/              # Project configuration
│   ├── settings.py      # Django settings
│   ├── urls.py          # URL routing
│   └── wsgi.py          # WSGI configuration
├── todo/                # TODO app
│   ├── models.py        # TodoItem model
│   ├── views.py         # View functions
│   ├── forms.py         # Django forms
│   ├── urls.py          # App URL routing
│   ├── admin.py         # Admin configuration
│   └── tests.py         # Test cases
├── templates/           # HTML templates
│   ├── base.html        # Base template
│   ├── home.html        # TODO list view
│   ├── todo_form.html   # Create/Edit form
│   └── todo_confirm_delete.html  # Delete confirmation
├── db.sqlite3           # SQLite database
└── manage.py            # Django management script
```

## Installation

### Prerequisites

- Python 3.14+ installed
- `uv` package manager (recommended) or `pip`

### Setup Instructions

1. **Clone the repository** (or navigate to the project directory)
   ```bash
   cd 01-todo
   ```

2. **Install Django** (if not already installed)
   
   Using `uv`:
   ```bash
   uv pip install django
   ```
   
   Or using `pip`:
   ```bash
   pip install django
   ```

3. **Run migrations**
   ```bash
   python manage.py migrate
   ```

4. **Create a superuser** (optional, for admin access)
   ```bash
   python manage.py createsuperuser
   ```

## Running the Application

Start the development server:

```bash
python manage.py runserver
```

Or with `uv`:

```bash
uv run python manage.py runserver
```

Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Usage

### Creating a TODO
1. Click "Create New Todo" button
2. Fill in the title, description (optional), and due date (optional)
3. Click "Save"

### Editing a TODO
1. Click the "Edit" button next to a TODO item
2. Modify the fields as needed
3. Click "Save"

### Deleting a TODO
1. Click the "Delete" button next to a TODO item
2. Confirm the deletion

### Marking as Resolved
1. Click the "Resolve" or "Unresolve" button to toggle the status

## Testing

Run the test suite:

```bash
python manage.py test
```

Or with `uv`:

```bash
uv run python manage.py test
```

### Test Coverage

The test suite includes:
- Model creation tests
- View response tests (200 OK)
- Form submission tests (Create/Update)
- Delete functionality tests

## Database Model

### TodoItem Model

| Field | Type | Description |
|-------|------|-------------|
| `title` | CharField(max_length=200) | Title of the TODO |
| `description` | TextField | Optional description |
| `due_date` | DateField | Optional due date |
| `is_resolved` | BooleanField | Resolution status (default: False) |

## API Endpoints

| URL | View | Description |
|-----|------|-------------|
| `/` | `todo_list` | List all TODOs |
| `/create/` | `todo_create` | Create new TODO |
| `/update/<pk>/` | `todo_update` | Edit existing TODO |
| `/delete/<pk>/` | `todo_delete` | Delete TODO |
| `/resolve/<pk>/` | `todo_resolve` | Toggle resolved status |

## Configuration

### Settings

The TODO app is registered in `config/settings.py`:

```python
INSTALLED_APPS = [
    ...
    'todo',
]
```

### Templates

Template directory is configured in `TEMPLATES['DIRS']`:

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        ...
    },
]
```

## Homework Questions - Quick Reference

1. **Install Django**: `uv pip install django` or `pip install django`
2. **File to edit for app inclusion**: `settings.py`
3. **Next step after creating models**: Run migrations
4. **Where to put TODO logic**: `views.py`
5. **Where to register template directory**: `TEMPLATES['DIRS']` in project's `settings.py`
6. **Command to run tests**: `python manage.py test`

## Development Notes

- Uses function-based views for simplicity
- SQLite database for development
- Django forms for data validation
- Bootstrap-ready templates (can be styled further)

## Future Enhancements

- Add user authentication
- Add categories/tags for TODOs
- Add priority levels
- Add search and filter functionality
- Add REST API endpoints
- Add frontend framework (React/Vue)

## License

This project is created for educational purposes as part of the AI Dev Tools Zoomcamp.

## Acknowledgments

Built as part of the [AI Dev Tools Zoomcamp](https://github.com/DataTalksClub/ai-dev-tools-zoomcamp/) by DataTalks.Club.
