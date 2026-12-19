
# TaskFlow

TaskFlow is a full-stack, multi-user task management web application built using Python and Django. It enables users to organize their daily tasks, assign priorities, track completion progress and manage their own records.

## Features

- User registration, login and logout
- Task creation, viewing, editing and deletion
- Task completion toggling
- User-specific dashboards and statistics
- Task searching and combined filtering
- Server-side form validation
- Object-level authorization
- Protected JSON API endpoints
- Notification messages
- Responsive web design
- Automated backend testing

## Application Preview

### Dashboard
![Taskflow Dashboard](screenshots/dashboard.png)

### Create Task
![Taskflow Creeate Task](screenshots/create-task.png)

### Task Details
![Taskflow Task Details](screenshots/task-details.png)

### Edit Task
![Taskflow Edit Task](screenshots/edit-task.png)

### Delete Task
![Taskflow Delete Task](screenshots/delete-task.png)

### Login
![Taskflow Login](screenshots/login.png)

### Mobile Dashboard
![Taskflow Mobile Dashboard](screenshots/mobile.png)

## Technology Stack

- Python
- Django
- SQLite
- Django ORM
- Django Templates
- HTML, CSS and JavaScript
- Font Awesome
- Git and GitHub

## Local Installation

1. Clone the repository.
2. Create a Python virtual environment using `python -m venv .venv`.
3. Activate the virtual environment.
4. Install dependencies using `pip install -r requirements.txt`.
5. Set the `DJANGO_SECRET_KEY` environment variable.
6. Apply migrations using `python manage.py migrate`.
7. Start the server using `python manage.py runserver`.
8. Open `http://127.0.0.1:8000/`.

## Automated Testing

Run `python manage.py test tasks` to execute the automated backend test suite.

## Author

Sean Carl Magallon
