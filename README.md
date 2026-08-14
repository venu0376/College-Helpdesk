# Campus Helpdesk API

![Campus helpdesk architecture](evidence/figures/01-architecture.png)

Campus Helpdesk is a Flask and SQLite service for academic information, FAQ search and support ticket routing. I rebuilt the original repository to remove conflicting server files and give every request one documented API contract.

## What it does

Students can request an academic summary, view a timetable, search a controlled FAQ set, create a support ticket and retrieve the same ticket by number. Ticket requests are assigned to Academic, Finance, IT, Facilities, Student Services or General. Urgent safety and access terms set high priority.

The service uses clear HTTP responses, validates required fields and stores tickets in SQLite instead of losing them when the process restarts.

## API

| Method | Route | Result |
| --- | --- | --- |
| GET | `/health` | Service status |
| GET | `/api/students/{id}/academic-summary` | Attendance and results |
| GET | `/api/students/{id}/timetable` | Class schedule |
| GET | `/api/faqs/search?q=` | Ranked known answers |
| POST | `/api/tickets` | Routed ticket with HD number |
| GET | `/api/tickets/{ticket_id}` | Stored ticket details |

## Evidence

![Ticket lifecycle](evidence/figures/02-ticket-lifecycle.png)

![API contract](evidence/figures/03-api-contract.png)

![Routing evaluation](evidence/figures/04-routing-evaluation.png)

The routing evaluation contains 20 labelled examples across five categories and achieved 100 percent accuracy on that controlled set. Seven API tests cover success and error scenarios.

![Automated tests](evidence/figures/05-test-results.png)

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
python app.py
```

Example ticket request:

```json
{
  "student_id": "CSE22041",
  "subject": "WiFi login problem",
  "description": "My portal password is not working"
}
```

## Project structure

```text
helpdesk                 application factory, routes, storage and services
tests                    Flask API integration tests
evidence/figures         architecture and measured evaluation images
reports/evaluation.json  routing results
reports/*.pdf            detailed project report
```

The data in this repository is fictional. The current version does not include authentication and must not be connected to real student records.

## Documentation

The [project report](reports/Campus_Helpdesk_API_Report.pdf) explains the root problem, routes, ticket storage, evaluation, testing and safe-use limits across 18 pages.

## Author

Venu Mandadi

