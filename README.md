# Backend Developer Assessment

## Overview
This project implements a Dockerized data pipeline:

Flask API → FastAPI → PostgreSQL

## Setup Instructions

1. Clone repo / unzip
2. Run:
   docker-compose up -d --build

## Services

- Flask API: http://localhost:5000
- FastAPI: http://localhost:8000

## API Endpoints

### Flask
- GET /api/customers?page=1&limit=10
- GET /api/customers/{id}

### FastAPI
- POST /api/ingest
- GET /api/customers?page=1&limit=10
- GET /api/customers/{id}

## Features
- Pagination support
- Data ingestion pipeline
- PostgreSQL storage
- Dockerized setup

## Notes
- Uses SQLAlchemy ORM
- Uses Docker Compose for orchestration