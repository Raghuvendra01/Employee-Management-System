# Employee Management System

A Django-based web application for managing employee information, including personal details, photos, and contact information.

## Features

- View a list of all employees on the home page
- View detailed information for individual employees
- Admin interface for managing employees
- Image upload functionality for employee photos
- Responsive design with custom CSS styling

## Project Structure

```
project1/
├── db.sqlite3                    # SQLite database
├── manage.py                     # Django management script
├── employee/                     # Employee app
│   ├── migrations/               # Database migrations
│   ├── models.py                 # Employee model
│   ├── views.py                  # View functions
│   ├── urls.py                   # URL patterns
│   ├── admin.py                  # Admin configuration
│   └── ...
├── project1/                     # Main project settings
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Main URL configuration
│   ├── wsgi.py                   # WSGI configuration
│   └── ...
├── templates/                    # HTML templates
│   ├── home.html                 # Home page template
│   └── employee_details.html     # Employee detail template
├── static/                       # Static files
│   └── css/
│       └── style.css             # Custom styles
└── media/                        # Uploaded media files
```

## Setup Instructions

### Prerequisites

- Python 3.x
- Django 6.0.3
- Pillow (for image handling)

### Installation

1. Clone or download the project files
2. Navigate to the project directory
3. Create a virtual environment (recommended):
   ```bash
   python -m venv .venv
   ```
4. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Linux/Mac: `source .venv/bin/activate`
5. Install dependencies:
   ```bash
   pip install django pillow
   ```
6. Run database migrations:
   ```bash
   python manage.py migrate
   ```
7. Create a superuser for admin access:
   ```bash
   python manage.py createsuperuser
   ```
8. Run the development server:
   ```bash
   python manage.py runserver
   ```

### Usage

- Access the application at `http://127.0.0.1:8000/`
- View all employees on the home page
- Click on an employee to view their details
- Access the admin interface at `http://127.0.0.1:8000/admin/` to add/edit employees

## Models

### Employee

- `first_name`: Character field (max 100 chars)
- `last_name`: Character field (max 100 chars)
- `photo`: Image field (uploaded to 'media' directory)
- `designation`: Character field (max 100 chars)
- `email_field`: Email field (unique, max 100 chars)
- `phone_number`: Character field (max 12 chars, optional)
- `created_at`: DateTime field (auto-generated on creation)
- `updated_at`: DateTime field (auto-updated on save)

## URLs

- `/`: Home page displaying all employees
- `/employee/<id>/`: Employee detail page
- `/admin/`: Django admin interface

## Static Files

- CSS styles are located in `static/css/style.css`
- Media files (employee photos) are served from the `media/` directory

## Development

To make changes to the application:

1. Edit the relevant files (models, views, templates, etc.)
2. Run migrations if models are changed: `python manage.py makemigrations && python manage.py migrate`
3. Restart the development server if needed

## Deployment

For production deployment:

1. Set `DEBUG = False` in `settings.py`
2. Configure `ALLOWED_HOSTS`
3. Set a secure `SECRET_KEY`
4. Use a production-ready database (PostgreSQL, MySQL, etc.)
5. Serve static and media files properly
6. Use a WSGI server like Gunicorn

## Troubleshooting

- If images don't display, ensure the `media/` directory exists and has proper permissions
- If static files don't load, run `python manage.py collectstatic` in production
- Check Django logs for any errors during development

## License

This project is for educational purposes. Modify and use as needed.