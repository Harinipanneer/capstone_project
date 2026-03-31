from fastapi import APIRouter, UploadFile, File
import os
from src.ingestion.ingestion import ingest_file

router = APIRouter()


@router.post("/admin/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        file_path = os.path.join("data", file.filename)

        with open(file_path, "wb") as f:
            f.write(await file.read())

        ingest_file(file_path)

        return {"message": "Uploaded successfully"}

    except Exception as e:
        return {"error": str(e)}