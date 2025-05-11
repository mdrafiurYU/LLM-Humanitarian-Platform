import os
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from langchain.embeddings import OpenAIEmbeddings
from langchain.prompts import ChatPromptTemplate
from typing import List, Dict, Any
import json

class LLMAnalysisService:
    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-4",
            temperature=0.1,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        
        self.analysis_prompt = ChatPromptTemplate.from_template("""
        Analyze the following humanitarian crisis testimony and extract key information:
        
        TESTIMONY: {transcript}
        
        Please provide a JSON response with the following structure:
        {{
            "needs_categories": ["category1", "category2", ...],
            "urgency_score": 0.85,  # 0-1 scale
            "sentiment_score": -0.3,  # -1 to 1 scale
            "risk_level": "high",  # low, medium, high, critical
            "key_themes": ["theme1", "theme2", ...],
            "location_mentions": ["location1", "location2", ...]
        }}
        
        Focus on identifying:
        - Immediate needs (food, water, shelter, medical)
        - Safety concerns
        - Infrastructure damage
        - Population movements
        - Resource shortages
        """)
    
    async def analyze_transcript(self, transcript: str) -> Dict[str, Any]:
        """Analyze transcript using LLM"""
        try:
            messages = [
                SystemMessage(content="You are a humanitarian needs assessment expert."),
                HumanMessage(content=self.analysis_prompt.format(transcript=transcript))
            ]
            
            response = await self.llm.agenerate([messages])
            analysis_result = json.loads(response.generations[0][0].text)
            
            return analysis_result
            
        except Exception as e:
            # Fallback analysis if LLM fails
            return {
                "needs_categories": ["emergency_assessment_needed"],
                "urgency_score": 0.7,
                "sentiment_score": -0.5,
                "risk_level": "medium",
                "key_themes": ["requires_immediate_analysis"],
                "location_mentions": []
            }
    
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate vector embedding for text"""
        return await self.embeddings.aembed_query(text)
