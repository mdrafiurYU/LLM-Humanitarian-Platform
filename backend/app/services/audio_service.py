import os
import whisper
import aiofiles
from fastapi import UploadFile, HTTPException
from app.models.models import AudioRecording
from app.schemas.schemas import AudioRecordingCreate
from sqlalchemy.orm import Session
import uuid

class AudioService:
    def __init__(self):
        self.model = whisper.load_model("base")
        
    async def save_upload_file(self, file: UploadFile, upload_dir: str = "uploads") -> str:
        """Save uploaded file and return file path"""
        os.makedirs(upload_dir, exist_ok=True)
        file_extension = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = os.path.join(upload_dir, unique_filename)
        
        async with aiofiles.open(file_path, 'wb') as f:
            content = await file.read()
            await f.write(content)
            
        return file_path, unique_filename
    
    def transcribe_audio(self, file_path: str) -> dict:
        """Transcribe audio using Whisper"""
        try:
            result = self.model.transcribe(file_path)
            return {
                "text": result["text"],
                "language": result.get("language", "en"),
                "segments": result.get("segments", [])
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Transcription failed: {str(e)}")
    
    async def process_audio_recording(self, db: Session, file: UploadFile) -> AudioRecording:
        """Process audio recording and save to database"""
        # Save file
        file_path, filename = await self.save_upload_file(file)
        file_size = os.path.getsize(file_path)
        
        # Create database record
        db_audio = AudioRecording(
            filename=filename,
            file_path=file_path,
            file_size=file_size,
            status="uploaded"
        )
        db.add(db_audio)
        db.commit()
        db.refresh(db_audio)
        
        return db_audio
