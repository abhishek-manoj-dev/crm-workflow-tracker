# CRM Workflow Tracker (Client Nest — sample)

CRM workflow monitoring application for department-wise status tracking and operational follow-up.

> This is a cleaned-up sample version of a workplace project. It uses demo data only — no company or employee data is included. In production this ran with Microsoft SQL Server and Waitress; this sample uses SQLite so anyone can run it locally.

## Features
- Department-wise workflow visibility
- Status tracking for each work item
- Follow-up list for pending/delayed items
- Search and filter by department and status
- Dashboard counts: total, pending, completed, delayed

## Tech used
- Python
- Flask (Waitress in production)
- HTML, CSS, JavaScript
- Microsoft SQL Server (SQLite in this sample)

## Run locally
```bash
pip install -r requirements.txt
python app.py
```
Then open http://127.0.0.1:5000

For production-style serving with Waitress:
```bash
waitress-serve --port=5000 app:app
```

## Database
Main table: `work_items` (id, client_name, department, status, assigned_to, created_at, due_date)
See `schema.sql` for the full structure.

## What I learned
- Designing status flows that match how teams actually work
- Writing SQL queries for dashboard counts
- Keeping follow-up screens simple so teams update them daily

## Author
Abhishek Manoj — Software Engineer, Kerala, India
LinkedIn: https://www.linkedin.com/in/abhishek-manoj-918495448/
GitHub: https://github.com/abhishek-manoj-dev
