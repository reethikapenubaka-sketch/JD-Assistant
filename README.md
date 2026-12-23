# JD Assistant

An AI-powered Job Description Assistant that provides grounded answers and generates interview preparation questions.

## Features

- Paste a Job Description.
- Ask questions about the Job Description.
- Get answers with line references.
- Get "Not stated in this posting" when information is missing.
- Generate Technical, Behavioral, and Role-Specific interview questions.

## Technologies Used

- React
- Python
- FastAPI
- Google Gemini API
- HTML and CSS

## Project Structure

- backend: Python FastAPI application
- frontend: React application

## How to Run

### Backend

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
