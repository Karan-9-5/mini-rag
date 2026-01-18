# Me-API Playground

This project is a personal API playground that simulates a candidate profile system. It includes a RESTful API backend and a modern React frontend.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: SQLite
- **Frontend**: React + Vite + Tailwind CSS
- **Deployment**: (Instructions to be added)

## Architecture

1.  **Backend (`/backend`)**:
    -   Exposes REST endpoints for profile data.
    -   Uses SQLite for data persistence.
    -   Includes a seeding script for initial data.
2.  **Frontend (`/frontend`)**:
    -   Consumes the API to display profile information.
    -   Provides search and filtering capabilities.

## Setup Instructions

### Backend
1.  Navigate to `backend/`
2.  Install dependencies: `pip install -r requirements.txt`
3.  Initialize DB: `python database.py` (or run migrations)
4.  Run server: `uvicorn main:app --reload`

### Frontend
1.  Navigate to `frontend/`
2.  Install dependencies: `npm install`
3.  Run dev server: `npm run dev`

## API Endpoints (Planned)

-   `GET /health`: Health check
-   `GET /profile`: Get full profile
-   `PUT /profile`: Update profile
-   `GET /projects`: List projects (supports filtering)
-   `GET /skills/top`: Get top skills
-   `GET /search`: Search across projects/skills
