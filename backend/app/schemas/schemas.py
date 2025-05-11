from pydantic import BaseModel, ConfigDict
from typing import List, Optional, Dict, Any
from datetime import datetime

class AudioRecordingBase(BaseModel):
    filename: str
    file_size: int
    duration_seconds: Optional[float] = None

class AudioRecordingCreate(AudioRecordingBase):
    pass

class AudioRecording(AudioRecordingBase):
    id: int
    upload_timestamp: datetime
    status: str
    
    model_config = ConfigDict(from_attributes=True)

class TranscriptBase(BaseModel):
    transcript_text: str
    language: str
    confidence_score: float

class TranscriptCreate(TranscriptBase):
    audio_id: int

class Transcript(TranscriptBase):
    id: int
    audio_id: int
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

class AnalysisResultBase(BaseModel):
    needs_categories: List[str]
    urgency_score: float
    sentiment_score: float
    risk_level: str
    key_themes: List[str]
    location_info: Optional[Dict[str, Any]] = None

class AnalysisResultCreate(AnalysisResultBase):
    transcript_id: int

class AnalysisResult(AnalysisResultBase):
    id: int
    transcript_id: int
    timestamp_analyzed: datetime
    
    model_config = ConfigDict(from_attributes=True)

class SearchQuery(BaseModel):
    query: str
    limit: int = 10
    similarity_threshold: float = 0.7

class SearchResult(BaseModel):
    transcript_text: str
    similarity_score: float
    needs_categories: List[str]
    urgency_score: float
    risk_level: str
