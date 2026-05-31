# Final Evaluator Checklist

## Core Requirements

- [ ] App runs locally with `python manage.py runserver`.
- [ ] SQLite database is used.
- [ ] User can register and log in.
- [ ] User can create a support ticket.
- [ ] Ticket ID is generated automatically.
- [ ] Ticket timestamp is generated automatically.
- [ ] Home/list page displays ticket ID, customer name, title, status, and date.
- [ ] Search works across ticket ID, customer name, customer email, subject, and description.
- [ ] Status filter works for `Open`, `In Progress`, and `Closed`.
- [ ] Ticket detail page displays full ticket information.
- [ ] Ticket status can be updated.
- [ ] Notes/comments can be added to a ticket.

## API Requirements

- [ ] `POST /api/tickets` creates a ticket.
- [ ] `GET /api/tickets` lists tickets.
- [ ] `GET /api/tickets?search=<term>` searches tickets.
- [ ] `GET /api/tickets?status=Open` filters tickets by status.
- [ ] `GET /api/tickets/<ticket_id>` returns ticket details.
- [ ] `PUT /api/tickets/<ticket_id>` updates status and/or adds notes.

## Repository Requirements

- [ ] `README.md` includes overview, features, schema, API docs, setup, deployment, and screenshots section.
- [ ] `requirements.txt` is present.
- [ ] `.gitignore` is present.
- [ ] `.env.example` is present.
- [ ] Virtual environment folder is not committed.
- [ ] SQLite database file is not committed unless intentionally included for demo data.

## Final Submission

- [ ] Public deployed app URL is working.
- [ ] GitHub repository URL is accessible.
- [ ] Demo video link is accessible.
- [ ] Submission email includes deployed URL, GitHub URL, demo video URL, and a short approach summary.
