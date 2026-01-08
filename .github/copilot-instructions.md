# AI Coding Instructions for Gestion Commerciale

## Architecture Overview
This project implements a 3-tier desktop commercial management application:
- **Presentation Layer**: PyQt6 GUI in `views/`, loading Qt Designer .ui files from `views/ui/`
- **Business Layer**: Controllers in `controllers/` orchestrate logic, models in `models/` handle data access
- **Data Layer**: MySQL database with connection via `database/connection.py`

Follow MVC separation: Views emit signals to controllers, controllers manipulate models for DB operations.

## Key Patterns
- **Database Access**: Use parameterized SQL queries in models with mysql-connector-python (e.g., `cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))`)
- **Authentication**: Hash passwords with bcrypt in `utils/password.py` (e.g., `bcrypt.hashpw(password.encode(), bcrypt.gensalt())`)
- **UI Loading**: Load .ui files in view classes with `uic.loadUi("views/ui/login.ui", self)`
- **Exports**: Generate PDFs with reportlab in `utils/pdf_generator.py`, Excel with openpyxl in `utils/excel_exporter.py`
- **Validation**: Use custom validators in `utils/validators.py` for input checking

## Development Workflow
- **Setup**: `pip install -r requirements.txt`, create MySQL DB, run `database/schema.sql` then `database/seed_data.sql`
- **Run**: `python main.py` (configure .env for DB_HOST, DB_USER, etc.)
- **Test**: `pytest` in `tests/` directory
- **Build Executable**: `pyinstaller --onefile --windowed main.py` (add data files for resources/)

## Project Conventions
- **Controllers**: Handle business logic and UI events (e.g., `auth_controller.py` manages login flow)
- **Models**: CRUD operations per entity (e.g., `user.py` for user table interactions)
- **Views**: PyQt6 QWidget subclasses connecting UI elements to controller methods
- **Config**: Load environment variables in `config.py` using python-dotenv
- **Resources**: Store icons in `resources/icons/`, apply styles from `resources/styles/style.qss`

## Critical Files
- `main.py`: Application entry point initializing main window
- `database/connection.py`: Singleton DB connection function
- `views/main_window.py`: Central window with navigation
- `controllers/auth_controller.py`: Session management and role-based access
- `models/user.py`: User data operations with role checks

Reference the project spec for detailed functional requirements and role permissions.