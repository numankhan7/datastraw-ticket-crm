# Customer Support Ticket CRM

A Django-based customer support ticket CRM built for the Datastraw AI + Tech Intern assessment. The application lets support users create customer tickets, search and filter the ticket list, view ticket details, add notes, update ticket status, and use simple REST API endpoints for the same core workflow.

## Features

- User authentication with login, logout, registration, and password reset templates.
- Create support tickets with customer name, customer email, issue title, and description.
- Auto-generated ticket IDs such as `TKT-001`.
- Ticket list page showing ticket ID, customer, subject, status, and creation date.
- Search across ticket ID, customer name, customer email, subject, and description.
- Status filter for `Open`, `In Progress`, and `Closed`.
- Ticket detail page with full customer and issue information.
- Add notes/comments to tickets.
- Update ticket status from the detail page.
- REST API for creating, listing, retrieving, and updating tickets.
- SQLite database for local development and simple deployment.

## Database Schema

### `Ticket`

| Field | Type | Description |
| --- | --- | --- |
| `id` | BigAutoField | Internal primary key |
| `ticket_id` | CharField, unique | Public ticket ID, generated automatically |
| `customer_name` | CharField | Customer name |
| `customer_email` | EmailField | Customer email address |
| `subject` | CharField | Issue title |
| `description` | TextField | Issue details |
| `status` | CharField | `Open`, `In Progress`, or `Closed` |
| `created_at` | DateTimeField | Auto-created timestamp |
| `updated_at` | DateTimeField | Auto-updated timestamp |
| `created_by` | ForeignKey User | Authenticated user who created the ticket |

### `Note`

| Field | Type | Description |
| --- | --- | --- |
| `id` | BigAutoField | Internal primary key |
| `ticket` | ForeignKey Ticket | Related support ticket |
| `note_text` | TextField | Note/comment body |
| `created_at` | DateTimeField | Auto-created timestamp |
| `created_by` | ForeignKey User | Authenticated user who added the note |

## API Endpoints

### Create Ticket

`POST /api/tickets`

Request body:

```json
{
  "customer_name": "Jane Customer",
  "customer_email": "jane@example.com",
  "subject": "Cannot log in",
  "description": "The customer cannot access the dashboard."
}
```

Response:

```json
{
  "ticket_id": "TKT-001",
  "created_at": "2026-05-31T19:30:16.227535Z"
}
```

### List Tickets

`GET /api/tickets`

Optional query parameters:

- `search`: searches ticket ID, customer name, email, subject, and description.
- `status`: filters by `Open`, `In Progress`, or `Closed`.

Example:

`GET /api/tickets?status=Open&search=jane`

### Get Ticket Details

`GET /api/tickets/<ticket_id>`

Response includes customer details, issue details, status, timestamps, and notes.

### Update Ticket

`PUT /api/tickets/<ticket_id>`

Request body:

```json
{
  "status": "Closed",
  "notes": "Resolved after resetting the customer password."
}
```

Response:

```json
{
  "success": true,
  "updated_at": "2026-05-31T19:35:00.000000Z"
}
```

## Local Setup Instructions

1. Clone the repository.

```bash
git clone <your-repository-url>
cd DjangoProject
```

2. Create and activate a virtual environment.

```bash
python -m venv .venv
.venv\Scripts\activate
```

On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

4. Move into the Django project folder.

```bash
cd helpdesk
```

5. Apply migrations.

```bash
python manage.py migrate
```

6. Create an admin/superuser account.

```bash
python manage.py createsuperuser
```

7. Run the development server.

```bash
python manage.py runserver
```

8. Open the app locally.

```text
http://127.0.0.1:8000/login/
```

## Deployment Instructions

The project can be deployed to platforms such as Render, Railway, or PythonAnywhere.

General deployment steps:

1. Push the source code to GitHub.
2. Create a new Python web service on the deployment platform.
3. Set the build command:

```bash
pip install -r requirements.txt
```

4. Set the start command from the repository root:

```bash
cd helpdesk && python manage.py migrate && gunicorn helpdesk.wsgi
```

5. Configure environment variables using `.env.example` as a guide.
6. Set `DEBUG=False` for production.
7. Add the deployed domain to `ALLOWED_HOSTS`.
8. Run migrations on the deployed database.
9. Create a superuser if admin access is needed.

Note: This project currently uses SQLite as required for the assignment. For a longer-term production system, PostgreSQL would be a stronger choice.

## Screenshots

Add screenshots here before final submission:

- Login page
- Ticket list with search/filter
- Create ticket page
- Ticket detail with notes and status update
- API response example

## QA Status

The following checks were run locally:

- `python manage.py check`
- `python manage.py makemigrations --check --dry-run`
- Functional smoke tests for ticket creation, search, status filtering, notes, status updates, and all required API endpoints.

