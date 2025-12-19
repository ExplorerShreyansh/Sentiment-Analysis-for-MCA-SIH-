import os
import csv
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from app import models
from app.database import get_db

router = APIRouter(prefix="/files", tags=["Files"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_csv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    # Ensure it's a CSV
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    # Define path
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save file in chunks (optimized for large files)
    try:
        with open(file_path, "wb") as f:
            for chunk in iter(lambda: file.file.read(1024 * 1024), b""):  # 1 MB chunks
                f.write(chunk)
    finally:
        file.file.close()

    # Validate header
    with open(file_path, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        headers = next(reader)

    required_cols = {"date", "comment_id", "comment_text"}
    if not required_cols.issubset(headers):
        os.remove(file_path)
        raise HTTPException(
            status_code=400,
            detail=f"CSV must contain columns: {required_cols}, found: {headers}"
        )

    # Count rows efficiently (excluding header)
    with open(file_path, "r", encoding="utf-8") as f:
        row_count = sum(1 for _ in f) - 1

    # File size from OS
    file_size = os.path.getsize(file_path)

    # Insert metadata into uploaded_files table
    new_upload = models.UploadedFile(
        file_path=file_path,
        file_size=file_size,
        no_of_records=row_count,
        is_processed=False,
        processing_date=None,
        created_at=datetime.utcnow(),
    )
    db.add(new_upload)
    db.commit()
    db.refresh(new_upload)

    return {
        "message": "File uploaded successfully",
        "file_id": new_upload.id,
        "file_size": file_size,
        "records": row_count
    }

#File upload was not very optimized below.
"""import os
import pandas as pd
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from ..database import get_db

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

router = APIRouter(prefix="/files", tags=["Files"])

@router.post("/upload", response_model=schemas.FileUploadResponse)
def upload_csv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    # Ensure CSV file
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save uploaded file
    with open(file_path, "wb") as f:
        content = file.file.read()
        f.write(content)

    # Validate CSV structure
    try:
        df = pd.read_csv(file_path)
    except Exception:
        os.remove(file_path)
        raise HTTPException(status_code=400, detail="Invalid or corrupted CSV file")

    required_cols = {"date", "comment_id", "comment_text"}
    if not required_cols.issubset(df.columns):
        os.remove(file_path)
        raise HTTPException(status_code=400, detail=f"CSV must contain columns: {required_cols}")

    # Insert record into uploaded_files
    file_record = models.UploadedFile(
        file_path=file_path,
        file_size=len(content),
        no_of_records=len(df),
        is_processed=False,
    )

    db.add(file_record)
    db.commit()
    db.refresh(file_record)

    return file_record
"""