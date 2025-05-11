from sqlalchemy import Column, Integer, String, DateTime, Text, Float, Boolean, JSON, ForeignKey
from sqlalchemy.sql import func
from pgvector.sqlalchemy import Vector
from app.db.database import Base
import sqlalchemy as sa

class AudioRecording(Base):
    __tablename__ = "audio_recordings"
    
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    file_path = Column(String(500))
    file_size = Column(Integer)
    duration_seconds = Column(Float)
    language = Column(String(10))
    upload_timestamp = Column(DateTime(timezone=True), server_default=func.now())
    status = Column(String(50), default="pending")  # pending, transcribed, analyzed
    
class Transcript(Base):
    __tablename__ = "transcripts"
    
    id = Column(Integer, primary_key=True, index=True)
    audio_id = Column(Integer, ForeignKey('audio_recordings.id'))
    transcript_text = Column(Text)
    language = Column(String(10))
    confidence_score = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
class AnalysisResult(Base):
    __tablename__ = "analysis_results"
    
    id = Column(Integer, primary_key=True, index=True)
    transcript_id = Column(Integer, ForeignKey('transcripts.id'))
    needs_categories = Column(JSON)  # List of identified needs
    urgency_score = Column(Float)  # 0-1 scale
    sentiment_score = Column(Float)  # -1 to 1 scale
    risk_level = Column(String(50))  # low, medium, high, critical
    key_themes = Column(JSON)  # List of key themes
    location_info = Column(JSON)
    timestamp_analyzed = Column(DateTime(timezone=True), server_default=func.now())
    
class VectorEmbedding(Base):
    __tablename__ = "vector_embeddings"
    
    id = Column(Integer, primary_key=True, index=True)
    transcript_id = Column(Integer, ForeignKey('transcripts.id'))
    embedding = Column(Vector(1536))  # OpenAI embedding dimensions
    embedding_model = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
