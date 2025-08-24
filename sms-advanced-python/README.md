# School Management System (Advanced Python)

Advanced web app built with **Django + Django REST Framework**.

## Features
- Students, Teachers, Classrooms, Subjects
- Enrollment, Attendance, Exams, Marks, Fees
- REST API with Swagger UI at `/docs/`
- Django Admin for data management

## Quick Start
```bash
# 1) Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Migrate & seed demo data
python manage.py migrate
python manage.py loaddata  # (none provided; optional)
python manage.py seed_demo

# 4) Run server
python manage.py runserver
```

Open:
- Swagger UI: http://127.0.0.1:8000/docs/
- Admin: http://127.0.0.1:8000/admin/  (login: admin / admin123)

## Auth
- API uses Session Authentication (login via /admin or Django session). For production, add JWT/Token auth.

## Example API Endpoints
- `GET /api/students/`
- `POST /api/students/` JSON body: `{ "name":"A", "roll_no":"R1", "classroom":1 }`
- `GET /api/attendance/?search=10A-01`
- `GET /api/subjects/?search=MATH`

## Notes
- Database: SQLite by default (`db.sqlite3`).
- Timezone: Asia/Kolkata.
- Extend with custom permissions, pagination, and reporting as needed.
