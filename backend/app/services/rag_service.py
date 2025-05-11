from sqlalchemy.orm import Session
from sqlalchemy import text
from app.models.models import VectorEmbedding, Transcript, AnalysisResult
from app.services.llm_service import LLMAnalysisService
import numpy as np

class RAGService:
    def __init__(self):
        self.llm_service = LLMAnalysisService()
    
    async def semantic_search(self, db: Session, query: str, limit: int = 10, threshold: float = 0.7) -> list:
        """Perform semantic search on transcripts"""
        # Generate query embedding
        query_embedding = await self.llm_service.generate_embedding(query)
        
        # Convert to PostgreSQL vector format
        embedding_array = np.array(query_embedding)
        
        # Perform similarity search
        similarity_query = """
        SELECT t.transcript_text, a.needs_categories, a.urgency_score, a.risk_level,
               (1 - (ve.embedding <=> :embedding)) as similarity
        FROM vector_embeddings ve
        JOIN transcripts t ON ve.transcript_id = t.id
        LEFT JOIN analysis_results a ON t.id = a.transcript_id
        WHERE (1 - (ve.embedding <=> :embedding)) > :threshold
        ORDER BY ve.embedding <=> :embedding
        LIMIT :limit
        """
        
        results = db.execute(
            text(similarity_query),
            {
                "embedding": embedding_array,
                "threshold": threshold,
                "limit": limit
            }
        ).fetchall()
        
        return [
            {
                "transcript_text": row[0],
                "needs_categories": row[1],
                "urgency_score": row[2],
                "risk_level": row[3],
                "similarity_score": row[4]
            }
            for row in results
        ]
    
    async def process_transcript_for_rag(self, db: Session, transcript_id: int, transcript_text: str):
        """Process transcript and store embedding for RAG"""
        # Generate embedding
        embedding = await self.llm_service.generate_embedding(transcript_text)
        
        # Store in database
        db_embedding = VectorEmbedding(
            transcript_id=transcript_id,
            embedding=embedding,
            embedding_model="text-embedding-ada-002"
        )
        db.add(db_embedding)
        db.commit()
