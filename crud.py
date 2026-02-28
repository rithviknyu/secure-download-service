import uuid
from sqlalchemy.orm import Session
from models import DownloadAudit
from datetime import datetime

def start_audit(db: Session, user_id: str, file_name: str, file_size: int, file_hash: str):
    session_id = str(uuid.uuid4())
    audit = DownloadAudit(
        id=session_id,
        user_id=user_id,
        file_name=file_name,
        file_size=file_size,
        file_hash=file_hash
    )
    db.add(audit)
    db.commit()
    return session_id

def complete_audit(db: Session, session_id: str, integrity_status: str):
    audit = db.query(DownloadAudit).filter(DownloadAudit.id == session_id).first()
    if audit:
        audit.integrity_status = integrity_status
        audit.end_time = datetime.utcnow()
        db.commit()