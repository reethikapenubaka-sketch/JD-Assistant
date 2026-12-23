
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv
import os
import re

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Create FastAPI application
app = FastAPI(
    title="JD Assistant API",
    description="Grounded Job Description Q&A and Interview Preparation",
    version="1.0"
)

# Allow React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to JD Assistant Backend!",
        "status": "Backend is running successfully"
    }


# Input model for asking questions
class QuestionRequest(BaseModel):
    job_description: str
    question: str


# Input model for generating interview questions
class InterviewRequest(BaseModel):
    job_description: str


# Number the non-empty lines in the job description
def number_job_description(job_description):

    lines = job_description.splitlines()
    numbered_lines = []
    line_number = 1

    for line in lines:
        if line.strip():
            numbered_lines.append(
                f"[Line {line_number}] {line.strip()}"
            )
            line_number += 1

    return "\n".join(numbered_lines)


# Check whether the question asks for a detail
# that is not explicitly mentioned in the job description
def asks_for_unmentioned_detail(question, job_description):

    question_lower = question.lower()
    description_lower = job_description.lower()

    # Common details that should not be guessed
    detail_patterns = [
        r"\bwhich version\b",
        r"\bwhat version\b",
        r"\bversion of\b",
        r"\bhow many years\b",
        r"\bhow much experience\b",
        r"\bwhat salary\b",
        r"\bwhat is the salary\b",
        r"\bwhat is the location\b",
        r"\bwhere is the office\b",
        r"\bwhat is the working time\b",
        r"\bwhat are the working hours\b",
        r"\bwhat is the notice period\b",
        r"\bwhich city\b",
        r"\bwhich country\b"
    ]

    # Check whether the question asks for one of these details
    for pattern in detail_patterns:

        if re.search(pattern, question_lower):

            # Find important words in the question
            words = re.findall(r"[a-zA-Z0-9.+#]+", question_lower)

            # Remove common question words
            ignored_words = {
                "which", "what", "where", "when", "how",
                "many", "much", "is", "are", "the", "a",
                "an", "of", "does", "do", "company", "use"
            }

            keywords = [
                word for word in words
                if word not in ignored_words and len(word) > 1
            ]

            # If none of the relevant keywords are in the JD,
            # the requested detail is not stated
            if keywords and not any(
                keyword in description_lower
                for keyword in keywords
            ):
                return True

    return False


# Feature 1: Ask Question
@app.post("/ask")
def ask_question(request: QuestionRequest):

    if not request.job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter a job description."
        )

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter a question."
        )

    # Check for certain unmentioned details first
    if asks_for_unmentioned_detail(
        request.question,
        request.job_description
    ):
        return {
            "answer": "Not stated in this posting."
        }

    numbered_description = number_job_description(
        request.job_description
    )

    prompt = f"""
You are a Job Description Assistant.

Answer using ONLY the numbered job description below.

STRICT RULES:

1. Use only information explicitly stated in the job description.
2. Do not use outside knowledge or assumptions.
3. If the requested information is not explicitly available,
   respond exactly:
   Not stated in this posting.
4. Do not add any other text when the answer is not stated.
5. Do not guess missing details.
6. Support every important claim with the correct source line.
7. Never invent line numbers.
8. Quote the exact relevant sentence when answering.
9. Explain the answer in simple language.

NUMBERED JOB DESCRIPTION:
{numbered_description}

USER QUESTION:
{request.question}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            raise HTTPException(
                status_code=500,
                detail="Gemini returned an empty answer."
            )

        return {"answer": response.text.strip()}

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gemini request failed: {str(e)}"
        )


# Feature 2: Generate Interview Questions
@app.post("/generate-questions")
def generate_questions(request: InterviewRequest):

    if not request.job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Please enter a job description."
        )

    numbered_description = number_job_description(
        request.job_description
    )

    prompt = f"""
You are an expert technical interviewer.

Generate interview preparation questions using ONLY
the numbered job description provided below.

Create these three categories:

1. TECHNICAL QUESTIONS
Generate 5 questions about technical skills,
tools and technologies mentioned in the job description.

2. BEHAVIORAL QUESTIONS
Generate 5 questions related to teamwork,
communication and problem-solving mentioned
in the job description.

3. ROLE-SPECIFIC QUESTIONS
Generate 5 questions related to the responsibilities
and qualifications mentioned in the job description.

RULES FOR EVERY QUESTION:

- Give one short reason explaining why the question is relevant.
- Connect the reason to a specific skill or responsibility.
- Include the correct source reference, such as [Line 3].
- Quote or refer to the relevant job description text.
- Never invent or guess line numbers.
- Do not invent company details or requirements.
- Do not use information outside the job description.
- If a category does not have enough information,
  clearly explain that instead of inventing questions.

FORMAT:

## Technical Questions

1. **Question:** Write the interview question.
   **Reason:** Explain why it is relevant. [Line X]

## Behavioral Questions

1. **Question:** Write the interview question.
   **Reason:** Explain why it is relevant. [Line X]

## Role-Specific Questions

1. **Question:** Write the interview question.
   **Reason:** Explain why it is relevant. [Line X]

NUMBERED JOB DESCRIPTION:
{numbered_description}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            raise HTTPException(
                status_code=500,
                detail="Gemini returned empty interview questions."
            )

        return {"questions": response.text.strip()}

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gemini request failed: {str(e)}"
        )
