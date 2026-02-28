from sqlalchemy import Column, String, Integer, DateTime
from sqlalchemy.sql import func
from database import Base

class DownloadAudit(Base):
    __tablename__ = "download_audit"

    id = Column(String, primary_key=True)  # session_id
    user_id = Column(String)
    file_name = Column(String)
    file_size = Column(Integer)
    file_hash = Column(String)
    integrity_status = Column(String, default="IN_PROGRESS")
    start_time = Column(DateTime, default=func.now())
    end_time = Column(DateTime)