# BugTrack Lite Runbook

## Application Overview

BugTrack Lite is a full-stack QA defect tracking system built with React, JavaScript, Python FastAPI, SQLAlchemy, and SQLite.

The application supports structured defect reporting, QA status tracking, dashboard metrics, and an automated JSON bug intake workflow.

## Services

### Backend

- Framework: Python FastAPI
- Database: SQLite
- ORM: SQLAlchemy
- Local URL: http://127.0.0.1:8000
- API Docs: http://127.0.0.1:8000/docs

### Frontend

- Framework: React
- Build Tool: Vite
- Local URL: http://localhost:5173

## Start Backend

```bash
cd backend
source venv/Scripts/activate
uvicorn main:app --reload 
