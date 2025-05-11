# Humanitarian AI Platform

A full-stack AI application for analyzing qualitative crisis data and improving humanitarian aid decision-making using Large Language Models (LLMs).

## Features

- 🎤 Audio transcription using Whisper ASR
- 🌐 Multi-language support and translation
- 🤖 LLM-powered analysis of humanitarian needs
- 📊 Interactive dashboard with visualizations
- 🔍 Semantic search using RAG (Retrieval Augmented Generation)
- 📈 Real-time insights and risk assessment
- 🐳 Docker containerization
- ☁️ AWS deployment ready

## Technology Stack

### Backend
- **FastAPI** - Python web framework
- **PostgreSQL** with pgvector - Database with vector embeddings
- **LangChain** - LLM orchestration
- **OpenAI Whisper** - Audio transcription
- **OpenAI GPT-4** - Text analysis and embeddings

### Frontend
- **React** - User interface
- **Recharts** - Data visualizations
- **Tailwind CSS** - Styling

### Infrastructure
- **Docker** - Containerization
- **AWS** - Cloud deployment (EC2, RDS, S3)
- **PostgreSQL** - Database

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for frontend development)
- OpenAI API key

### Development Setup

1. **Clone and setup the project:**
   ```bash
   chmod +x scripts/start_dev.sh
   ./scripts/start_dev.sh
