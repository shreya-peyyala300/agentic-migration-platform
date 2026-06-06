from fastapi import APIRouter
from fastapi import UploadFile

router = APIRouter()

@router.post("/upload")
async def upload_xml(
    file: UploadFile
):
    return {
        "filename": file.filename
    }