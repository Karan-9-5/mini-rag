# Database Schema

The database uses SQLite with the following schema (managed via SQLAlchemy):

## Tables

### `profile`
Stores the candidate's personal details.
- `id` (Integer, PK): Unique identifier
- `name` (String): Full name
- `email` (String): Contact email
- `bio` (Text): Short biography
- `github_url` (String): Link to GitHub profile
- `linkedin_url` (String): Link to LinkedIn profile
- `portfolio_url` (String): Link to personal website

### `skills`
List of technical skills.
- `id` (Integer, PK)
- `name` (String, Unique): Name of the skill (e.g., "Python")
- `category` (String): Category (e.g., "Backend", "Frontend")
- `proficiency` (Integer): 1-5 rating

### `projects`
Showcase of projects.
- `id` (Integer, PK)
- `title` (String): Project title
- `description` (Text): Project description
- `link` (String): URL to the project

### `project_skills` (Association Table)
Many-to-Many relationship between `projects` and `skills`.
- `project_id` (FK -> projects.id)
- `skill_id` (FK -> skills.id)

### `experience`
Work history.
- `id` (Integer, PK)
- `company` (String): Company name
- `role` (String): Job title
- `start_date` (String): ISO date or string
- `end_date` (String): ISO date or string (NULL for current)
- `description` (Text): Job responsibilities

## JSON Representation

Example `Profile` JSON:
```json
{
  "id": 1,
  "name": "Avinash (Candidate)",
  "email": "avinash@example.com",
  "bio": "Full Stack Developer passionate about AI.",
  "github_url": "https://github.com/avinash",
  "linkedin_url": "https://linkedin.com/in/avinash",
  "portfolio_url": null
}
```
