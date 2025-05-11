#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Starting Humanitarian AI Platform in development mode...${NC}"

# Check if Docker and Docker Compose are installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker is not installed. Please install Docker first.${NC}"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}❌ Docker Compose is not installed. Please install it first.${NC}"
    exit 1
fi

# Check if .env file exists in backend
if [ ! -f "backend/.env" ]; then
    echo -e "${YELLOW}⚠️  backend/.env file not found. Creating from template...${NC}"
    cp backend/.env.example backend/.env
    echo -e "${YELLOW}📝 Please edit backend/.env and add your OpenAI API key${NC}"
fi

# Start backend services
echo -e "${YELLOW}🐳 Starting backend services with Docker Compose...${NC}"
cd backend
docker-compose up -d

echo -e "${GREEN}✅ Backend services started${NC}"
echo -e "${BLUE}📊 Backend API will be available at: http://localhost:8000${NC}"
echo -e "${BLUE}📚 API documentation: http://localhost:8000/docs${NC}"

# Wait for backend to be ready
echo -e "${YELLOW}⏳ Waiting for backend to be ready...${NC}"
sleep 10

# Check if Node.js is installed for frontend
if command -v npm &> /dev/null; then
    echo -e "${YELLOW}🔧 Starting frontend development server...${NC}"
    cd ../frontend
    npm install
    echo -e "${GREEN}✅ Frontend dependencies installed${NC}"
    echo -e "${BLUE}🌐 Frontend will be available at: http://localhost:3000${NC}"
    echo -e "${YELLOW}🚀 Starting React development server...${NC}"
    npm start
else
    echo -e "${RED}❌ Node.js/npm is not installed. Frontend cannot be started.${NC}"
    echo -e "${YELLOW}💡 You can still access the backend API at http://localhost:8000${NC}"
fi
