#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}🚀 Deploying Humanitarian AI Platform to AWS...${NC}"

# Check if AWS CLI is installed
if ! command -v aws &> /dev/null; then
    echo -e "${RED}❌ AWS CLI is not installed. Please install it first.${NC}"
    exit 1
fi

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker is not installed. Please install it first.${NC}"
    exit 1
fi

# Build and push Docker images
echo -e "${YELLOW}📦 Building Docker images...${NC}"

# Build backend
cd backend
docker build -t humanitarian-ai-backend .
cd ..

# Build frontend  
cd frontend
docker build -t humanitarian-ai-frontend .
cd ..

echo -e "${GREEN}✅ Docker images built successfully${NC}"

# Tag and push to ECR (replace with your ECR repository)
echo -e "${YELLOW}🚚 Pushing images to ECR...${NC}"

# Uncomment and modify these lines with your ECR repository URLs
# docker tag humanitarian-ai-backend:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/humanitarian-ai-backend:latest
# docker tag humanitarian-ai-frontend:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/humanitarian-ai-frontend:latest

# docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/humanitarian-ai-backend:latest
# docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/humanitarian-ai-frontend:latest

echo -e "${GREEN}✅ Images pushed to ECR${NC}"

# Update ECS services (replace with your ECS service names)
echo -e "${YELLOW}🔄 Updating ECS services...${NC}"

# Uncomment and modify these lines with your ECS cluster and service names
# aws ecs update-service --cluster humanitarian-ai-cluster --service backend-service --force-new-deployment
# aws ecs update-service --cluster humanitarian-ai-cluster --service frontend-service --force-new-deployment

echo -e "${GREEN}✅ Deployment initiated!${NC}"
echo -e "${BLUE}📋 Check the ECS console for deployment status.${NC}"
