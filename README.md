# Flask Todo Application

A lightweight full-stack todo application built with Flask, Flask-SQLAlchemy, SQLite, Jinja2, and Bootstrap. It demonstrates basic CRUD operations, server-rendered templates, form handling, and database integration.

## Features

- Create todo items with a title, description, priority, and due date
- Mark todos as complete or reopen them
- Filter the todo list by open or completed status
- Start a 25-minute Pomodoro focus timer for a todo
- View productivity analytics, overdue tasks, priorities, and focus sessions
- View all todos on the home page
- Update existing todo items
- Delete todo items
- Store data persistently in a local SQLite database
- Responsive UI powered by Bootstrap 5

## Tech Stack

- **Backend:** Python 3, Flask
- **Database:** SQLite with Flask-SQLAlchemy
- **Frontend:** Jinja2 templates and Bootstrap 5
- **Template Engine:** Jinja2

## Project Structure

```text
flask-course/
|-- app.py
|-- instance/
|   `-- todo.db
|-- static/
|   `-- govind.txt
|-- templates/
|   |-- base.html
|   |-- index.html
|   `-- update.html
`-- README.md
```

## Prerequisites

- Python 3.10 or newer
- `pip`

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/GovinndArora/Flask-Tutorial.git
cd Flask-Tutorial
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```bat
python -m venv venv
venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install Flask Flask-SQLAlchemy
```

### 4. Initialize the database

The repository includes `instance/todo.db`, so initialization is not normally required for an existing copy. To create or reset the database schema manually, run:

```bash
python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

> Resetting the database may require deleting `instance/todo.db` first. This removes all existing todo entries.

### 5. Run the application

```bash
python app.py
```

Open **http://127.0.0.1:5000** in a browser.

## Application Routes

| Method | Route | Description |
|---|---|---|
| `GET` | `/` | Displays all todos |
| `POST` | `/` | Creates a new todo |
| `GET` | `/update/<id>` | Displays the update form |
| `POST` | `/update/<id>` | Updates a todo |
| `POST` | `/delete/<id>` | Deletes a todo |
| `POST` | `/complete/<id>` | Marks a todo complete or open |
| `GET` | `/pomodoro/<id>` | Opens the 25-minute Pomodoro timer |
| `POST` | `/pomodoro/<id>` | Records a completed Pomodoro session |
| `GET` | `/analytics` | Displays productivity and deadline analytics |
| `GET` | `/show` | Prints all todos to the server console |

## Development

Flask runs with debug mode enabled in `app.py`. Debug mode is useful during local development, but it must be disabled when deploying the application.

For development, make sure the virtual environment is activated before running Python or installing packages:

```bash
python app.py
```

## Database

The database configuration is:

```python
sqlite:///todo.db
```

Flask-SQLAlchemy creates `todo.db` inside the application's `instance` directory. The `Todo` model stores:

- `sno`: Primary key
- `title`: Todo title
- `desc`: Todo description
- `date_created`: Creation timestamp
- `due_date`: Optional due date
- `priority`: Low, medium, or high
- `is_completed`: Completion status
- `completed_at`: Completion timestamp
- `pomodoro_sessions`: Number of completed Pomodoro sessions

## Contributing

Contributions are welcome. To contribute:

1. Fork the repository
2. Create a feature branch
3. Make and test your changes
4. Submit a pull request

## Author

Created by **Govind Arora**.
