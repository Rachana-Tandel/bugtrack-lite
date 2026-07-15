# BugTrack Lite

BugTrack Lite is a full-stack QA defect tracking application built to manage software bug reports, severity levels, reproduction steps, expected results, actual results, and QA status workflows.

This project was created as a portfolio project to demonstrate full-stack development, REST API design, database integration, and software testing/QA workflow concepts.

## Features

- Create structured bug reports
- Track severity levels: Low, Medium, High, Critical
- Track bug status: Open, In Progress, Resolved, Closed
- Add reproduction steps, expected result, and actual result
- Assign bugs to a tester or developer
- Search bugs by title or description
- Filter bugs by status and severity
- Update bug status
- Delete bug reports
- View dashboard metrics for total, open, in-progress, resolved, and critical bugs
- Automated JSON bug intake workflow for reusable defect report creation
- Backend logging for successful and failed intake events
- Basic error handling for missing fields and invalid severity values
- Technical runbook for setup, troubleshooting, and operational support

## Tech Stack

### Frontend
- React
- JavaScript
- Vite
- CSS

### Backend
- Python
- FastAPI
- SQLAlchemy
- SQLite

## Project Structure

```text
bugtrack-lite/
  backend/
    database.py
    main.py
    models.py
    schemas.py
    requirements.txt

  frontend/
    src/
      App.jsx
      App.css
      index.css
    index.html
    package.json 
