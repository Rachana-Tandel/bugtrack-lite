from datetime import datetime
import logging 
from pathlib import Path

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import Base, engine, SessionLocal
from models import Bug
from schemas import BugCreate, BugUpdate, BugResponse, BugIntakeRequest

Base.metadata.create_all(bind=engine)

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "bugtrack.log"),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)

app = FastAPI(title="BugTrack Lite API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "BugTrack Lite API is running"}


@app.get("/bugs", response_model=list[BugResponse])
def get_bugs(db: Session = Depends(get_db)):
    bugs = db.query(Bug).order_by(Bug.created_at.desc()).all()
    return bugs


@app.post("/bugs", response_model=BugResponse)
def create_bug(bug: BugCreate, db: Session = Depends(get_db)):
    new_bug = Bug(**bug.model_dump())

    db.add(new_bug)
    db.commit()
    db.refresh(new_bug)

    return new_bug


@app.get("/bugs/{bug_id}", response_model=BugResponse)
def get_bug(bug_id: int, db: Session = Depends(get_db)):
    bug = db.query(Bug).filter(Bug.id == bug_id).first()

    if not bug:
        raise HTTPException(status_code=404, detail="Bug not found")

    return bug


@app.patch("/bugs/{bug_id}", response_model=BugResponse)
def update_bug(
    bug_id: int,
    bug_update: BugUpdate,
    db: Session = Depends(get_db)
):
    bug = db.query(Bug).filter(Bug.id == bug_id).first()

    if not bug:
        raise HTTPException(status_code=404, detail="Bug not found")

    update_data = bug_update.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(bug, key, value)

    bug.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(bug)

    return bug


@app.delete("/bugs/{bug_id}")
def delete_bug(bug_id: int, db: Session = Depends(get_db)):
    bug = db.query(Bug).filter(Bug.id == bug_id).first()

    if not bug:
        raise HTTPException(status_code=404, detail="Bug not found")

    db.delete(bug)
    db.commit()

    return {"message": "Bug deleted successfully"}

@app.post("/automations/bug-intake", response_model=BugResponse)
def automated_bug_intake(
    payload: BugIntakeRequest,
    db: Session = Depends(get_db)
):
    allowed_severities = ["Low", "Medium", "High", "Critical"]

    if not payload.title.strip() or not payload.description.strip():
        logger.warning("Automated bug intake failed: missing title or description")
        raise HTTPException(
            status_code=400,
            detail="Title and description are required."
        )

    severity = payload.severity
    if severity not in allowed_severities:
        logger.warning(
            "Invalid severity received: %s. Defaulting to Medium.",
            severity
        )
        severity = "Medium"

    try:
        new_bug = Bug(
            title=payload.title.strip(),
            description=payload.description.strip(),
            steps_to_reproduce=payload.steps_to_reproduce
            or "Submitted through automated JSON defect intake workflow.",
            expected_result=payload.expected_result
            or "Expected behavior should be verified during QA triage.",
            actual_result=payload.actual_result
            or payload.description.strip(),
            severity=severity,
            status="Open",
            assigned_to=payload.assigned_to,
            root_cause=f"Source system: {payload.source_system}. Pending triage.",
        )

        db.add(new_bug)
        db.commit()
        db.refresh(new_bug)

        logger.info(
            "Automated bug intake succeeded | bug_id=%s | severity=%s | source=%s",
            new_bug.id,
            new_bug.severity,
            payload.source_system,
        )

        return new_bug

    except Exception as error:
        db.rollback()

        logger.exception(
            "Automated bug intake failed | title=%s | error=%s",
            payload.title,
            str(error),
        )

        raise HTTPException(
            status_code=500,
            detail="Automated bug intake failed. Check application logs."
        )


@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    bugs = db.query(Bug).all()

    return {
        "total": len(bugs),
        "open": len([bug for bug in bugs if bug.status == "Open"]),
        "in_progress": len([bug for bug in bugs if bug.status == "In Progress"]),
        "resolved": len([bug for bug in bugs if bug.status == "Resolved"]),
        "closed": len([bug for bug in bugs if bug.status == "Closed"]),
        "critical": len([bug for bug in bugs if bug.severity == "Critical"]),
    }

