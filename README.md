# Dropbox Sign Website Recreation

## Project Overview
A responsive recreation of selected sections of the Dropbox Sign website, built as a web development internship assignment. The project also includes a Django backend for handling contact enquiries.

## Technologies Used
- HTML5
- CSS3
- JavaScript
- Python
- Django
- SQLite

## Frontend Features
- Responsive navigation bar with dropdown menus.
- Hero section.
- Integrations section with animated logo carousel.
- Features section.
- Responsive mobile navigation.
- Contact enquiry form.

## Backend Features
- Django-based backend.
- Enquiry form submission through a JSON API.
- SQLite database storage.
- Django Admin interface for managing enquiries.
- Basic input validation.

## API Endpoint

**POST** `/api/enquiry/submit/`

Accepts JSON:

```json
{
  "name": "Your Name",
  "email": "you@example.com",
  "phone": "9876543210",
  "message": "Your enquiry message"
}
```

## How to Run the Project

### 1. Backend Setup

Open a terminal in the `backend` directory.

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```cmd
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
python manage.py migrate
```

Start the server:

```bash
python manage.py runserver
```

Backend URL: `http://127.0.0.1:8000/`

### 2. Frontend Setup

Open the `frontend` folder in VS Code and launch `index.html` using Live Server.

### 3. Django Admin

Visit `http://127.0.0.1:8000/admin/`

Create an admin account using:

```bash
python manage.py createsuperuser
```

## Project Structure

- `frontend/` – Website interface and styling.
- `backend/config/` – Django project configuration.
- `backend/contact/` – Enquiry model, API and admin configuration.
- `backend/db.sqlite3` – SQLite database.
