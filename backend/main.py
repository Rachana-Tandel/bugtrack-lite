from datetime import datetime

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import Base, engine, SessionLocal
from models import Bug
from schemas import BugCreate, BugUpdate, BugResponse

Base.metadata.create_all(bind=engine)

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