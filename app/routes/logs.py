
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import IntegrationLog

router = APIRouter(prefix="/sync", tags=["Integration Logs"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/logs")
def get_sync_logs(db: Session = Depends(get_db)):
    logs = db.query(IntegrationLog).order_by(
        IntegrationLog.id.desc()
    ).all()

    return logs
