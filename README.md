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
│   └── .env (create locally; do not upload)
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
│   ├── vite.config.js
│   └── eslint.config.js
│
├── .gitignore
└── README.md
```

## How to Run

### Prerequisites

- Python installed
- Node.js and npm installed
- Google Gemini API key

### 1. Backend Setup

Open a terminal and navigate to the backend folder:

```bash
cd backend
```

Create and activate a virtual environment (recommended):

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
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

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

### 2. Frontend Setup

Open a second terminal and navigate to the frontend folder:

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

Open the application in your browser:

http://localhost:5173

## How to Use

1. Open the JD Assistant application.
2. Paste a job description into the Job Description section.
3. Enter a question and click **Ask Question**.
4. View the AI-generated answer with relevant line references.
5. Click **Generate Interview Questions** to generate technical, behavioral, and role-specific questions.

## Future Improvements

- Add resume analysis.
- Improve citation verification.
- Improve error handling.
- Deploy the application online.
- Add support for uploading job description files.

## AI Tool Usage

Google Gemini API is used to generate answers and interview preparation questions based on the provided job description.

The application instructs the AI to use the supplied job description as its source and respond with "Not stated in this posting." when requested information is unavailable.

## Security

- API keys are stored in a local `.env` file.
- The `.env` file is excluded from GitHub using `.gitignore`.
- Never share or upload your actual API key.
