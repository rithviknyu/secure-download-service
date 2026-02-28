from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from crud import start_audit, complete_audit

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Secure Presigned URL Download Service")

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Temporary storage interface stub
class StorageProvider:
    def generate_presigned_url(self, file_name: str) -> str:
        # TODO: Implement for Google Cloud or Azure
        return f"https://example.com/{file_name}?signed=true"

storage = StorageProvider()

@app.post("/download/{file_name}")
def request_download(file_name: str, user_id: str = "user1", db: Session = Depends(get_db)):
    # Start audit
    session_id = start_audit(db, user_id, file_name, 0, "not-available")  # file_size & hash to update later

    # Generate presigned URL
    url = storage.generate_presigned_url(file_name)

    return {
        "session_id": session_id,
        "signed_url": url,
        "file_size": 0,
        "file_hash": "not-available"
    }

@app.post("/download/complete/{session_id}")
def download_complete(session_id: str, integrity_status: str = "SUCCESS", db: Session = Depends(get_db)):
    complete_audit(db, session_id, integrity_status)
    return {"message": "Audit updated successfully"}