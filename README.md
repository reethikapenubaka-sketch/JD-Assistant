# JD Assistant

An AI-powered Job Description Assistant that provides grounded answers and generates interview preparation questions using Google Gemini AI.

## Features

- Paste a Job Description.
- Ask questions about the Job Description.
- Get answers with line references.
- Get "Not stated in this posting" when information is missing.
- Generate Technical, Behavioral, and Role-Specific interview questions.
- Get interview questions based on the provided Job Description.

## Technologies Used

- React
- Python
- FastAPI
- Google Gemini API
- HTML
- CSS
- JavaScript

## Project Structure

```text
JD-Assistant/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## How to Run

### 1. Backend Setup

Open a terminal and navigate to the backend folder:

```bash
cd backend
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

Backend runs at:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 2. Frontend Setup

Open another terminal and navigate to the frontend folder:

```bash
cd frontend
```

Install the required dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

Open the frontend in your browser:

`http://localhost:5173`

## Future Improvements

- Add resume analysis.
- Improve citation verification.
- Improve error handling.
- Deploy the application online.
- Add support for uploading job description files.

## AI Tool Usage

Google Gemini API is used to generate answers and interview preparation questions based on the provided
