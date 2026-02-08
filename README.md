# Todo Application - AI-Powered Task Management

A full-stack todo application with AI chatbot integration, built with Next.js, FastAPI, and OpenAI.

## Features

- **Task Management**: Full CRUD operations for tasks
- **AI Assistant**: Natural language task management via chatbot
- **Authentication**: JWT-based user authentication
- **Real-time Updates**: Live task updates and notifications
- **Responsive Design**: Mobile-first, Tailwind CSS styling
- **RESTful API**: Well-documented API endpoints
- **Docker Support**: Easy deployment with Docker Compose

## Tech Stack

### Frontend
- Next.js 14 (App Router)
- TypeScript
- Tailwind CSS
- React Hooks & Context API

### Backend
- FastAPI
- SQLModel (SQLAlchemy + Pydantic)
- PostgreSQL (Neon)
- JWT Authentication
- OpenAI Integration

### Infrastructure
- Docker & Docker Compose
- PostgreSQL Database
- Nginx (optional)
- Redis (optional)

## Prerequisites

- Node.js 18+ and npm/yarn
- Python 3.11+
- Docker & Docker Compose (optional)
- OpenAI API Key (for AI features)

## Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone <repository-url>
cd hackathon-todo

# Set up environment variables
cp .env.example .env
# Edit .env with your OpenAI API key

# Start all services
docker-compose up -d

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Documentation: http://localhost:8000/docs