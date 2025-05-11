from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import asyncio

from app.db.database import get_db
from app.schemas import schemas
from app.services.audio_service import AudioService
from app.services.llm_service import LLMAnalysisService
from app.services.rag_service import RAGService
from app.models import models

router = APIRouter()

audio_service = AudioService()
llm_service = LLMAnalysisService()
rag_service = RAGService()

@router.post("/upload-audio/", response_model=schemas.AudioRecording)
async def upload_audio(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload and process audio recording"""
    if not file.content_type.startswith('audio/'):
        raise HTTPException(400, "File must be an audio file")
    
    audio_recording = await audio_service.process_audio_recording(db, file)
    return audio_recording

@router.post("/transcribe/{audio_id}")
async def transcribe_audio(
    audio_id: int,
    db: Session = Depends(get_db)
):
    """Transcribe audio recording"""
    audio = db.query(models.AudioRecording).filter(models.AudioRecording.id == audio_id).first()
    if not audio:
        raise HTTPException(404, "Audio recording not found")
    
    # Transcribe audio
    transcription_result = audio_service.transcribe_audio(audio.file_path)
    
    # Save transcript
    transcript = models.Transcript(
        audio_id=audio_id,
        transcript_text=transcription_result["text"],
        language=transcription_result["language"],
        confidence_score=0.95  # Placeholder
    )
    db.add(transcript)
    db.commit()
    db.refresh(transcript)
    
    # Update audio status
    audio.status = "transcribed"
    db.commit()
    
    return {"transcript_id": transcript.id, "text": transcription_result["text"]}

@router.post("/analyze/{transcript_id}")
async def analyze_transcript(
    transcript_id: int,
    db: Session = Depends(get_db)
):
    """Analyze transcript using LLM"""
    transcript = db.query(models.Transcript).filter(models.Transcript.id == transcript_id).first()
    if not transcript:
        raise HTTPException(404, "Transcript not found")
    
    # Analyze with LLM
    analysis_result = await llm_service.analyze_transcript(transcript.transcript_text)
    
    # Save analysis
    db_analysis = models.AnalysisResult(
        transcript_id=transcript_id,
        needs_categories=analysis_result["needs_categories"],
        urgency_score=analysis_result["urgency_score"],
        sentiment_score=analysis_result["sentiment_score"],
        risk_level=analysis_result["risk_level"],
        key_themes=analysis_result["key_themes"],
        location_info={"mentions": analysis_result.get("location_mentions", [])}
    )
    db.add(db_analysis)
    
    # Process for RAG
    await rag_service.process_transcript_for_rag(db, transcript_id, transcript.transcript_text)
    
    db.commit()
    db.refresh(db_analysis)
    
    return db_analysis

@router.post("/search", response_model=List[schemas.SearchResult])
async def search_transcripts(
    query: schemas.SearchQuery,
    db: Session = Depends(get_db)
):
    """Semantic search across transcripts"""
    results = await rag_service.semantic_search(
        db, 
        query.query, 
        query.limit, 
        query.similarity_threshold
    )
    return results

@router.get("/dashboard/insights")
async def get_dashboard_insights(db: Session = Depends(get_db)):
    """Get insights for dashboard"""
    # Get top needs
    top_needs_query = """
    SELECT UNNEST(needs_categories) as need, COUNT(*) as count
    FROM analysis_results
    GROUP BY need
    ORDER BY count DESC
    LIMIT 10
    """
    top_needs = db.execute(text(top_needs_query)).fetchall()
    
    # Get risk distribution
    risk_distribution_query = """
    SELECT risk_level, COUNT(*) as count
    FROM analysis_results
    GROUP BY risk_level
    """
    risk_distribution = db.execute(text(risk_distribution_query)).fetchall()
    
    # Get average urgency
    avg_urgency_query = "SELECT AVG(urgency_score) FROM analysis_results"
    avg_urgency = db.execute(text(avg_urgency_query)).scalar()
    
    return {
        "top_needs": [{"need": row[0], "count": row[1]} for row in top_needs],
        "risk_distribution": [{"risk_level": row[0], "count": row[1]} for row in risk_distribution],
        "average_urgency": avg_urgency,
        "total_transcripts": db.query(models.Transcript).count()
    }
