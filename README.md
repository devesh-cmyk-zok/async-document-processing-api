# Async Document Processing API

An asynchronous document processing backend built using FastAPI, Redis, Celery and PostgreSQL.

## Overview

This project aims to provide an API where users can upload PDF documents, process them asynchronously in the background, and retrieve their processing status and extracted text.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Redis
- Celery
- Alembic
- Pydantic
- PyPDF

## Planned Features

- PDF document uploads
- File validation
- Document metadata storage
- Asynchronous background processing
- PDF text extraction
- Processing status tracking
- Extracted text retrieval
- Task failure handling and automatic retries

## Project Status

Currently in development.

## Architecture

The application will use FastAPI for API requests, PostgreSQL for persistent document storage, Redis as the Celery message broker and result backend, and Celery workers for background processing.

## Setup

Setup instructions and usage examples will be added as development progresses.

## Author

[Devesh Ingale](https://github.com/devesh-cmyk-zok)