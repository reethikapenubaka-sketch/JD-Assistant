
import { useState } from "react";
import ReactMarkdown from "react-markdown";
import "./App.css";

function App() {
  const [jobDescription, setJobDescription] = useState("");
  const [question, setQuestion] = useState("");

  const [answer, setAnswer] = useState("");
  const [interviewQuestions, setInterviewQuestions] = useState("");

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");

  // Feature 1: Ask Question
  async function askQuestion() {
    if (!jobDescription.trim() || !question.trim()) {
      setMessage("Please enter both the job description and question.");
      return;
    }

    setLoading(true);
    setMessage("");
    setAnswer("");

    try {
      const response = await fetch("http://127.0.0.1:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          job_description: jobDescription,
          question: question,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Something went wrong.");
      }

      setAnswer(data.answer);
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  }

  // Feature 2: Generate Interview Questions
  async function generateQuestions() {
    if (!jobDescription.trim()) {
      setMessage("Please enter a job description first.");
      return;
    }

    setLoading(true);
    setMessage("");
    setInterviewQuestions("");

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/generate-questions",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            job_description: jobDescription,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Something went wrong.");
      }

      setInterviewQuestions(data.questions);
    } catch (error) {
      setMessage(error.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <header>
        <h1>JD Assistant</h1>
        <p>Your AI-powered Job Description Assistant</p>
      </header>

      <main>
        {/* Job Description Section */}
        <section className="card">
          <h2>Job Description</h2>

          <textarea
            placeholder="Paste the job description here..."
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
          />
        </section>

        {/* Ask Question Section */}
        <section className="card">
          <h2>Ask a Question</h2>

          <input
            type="text"
            placeholder="Enter your question..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />

          <button onClick={askQuestion} disabled={loading}>
            {loading ? "Thinking..." : "Ask Question"}
          </button>

          {answer && (
            <div className="answer">
              <h3>AI Answer</h3>

              <div className="answer-results">
                <ReactMarkdown>{answer}</ReactMarkdown>
              </div>
            </div>
          )}
        </section>

        {/* Interview Preparation Section */}
        <section className="card">
          <h2>Interview Preparation</h2>

          <p>
            Generate interview questions based on your job description.
          </p>

          <button onClick={generateQuestions} disabled={loading}>
            {loading
              ? "Generating..."
              : "Generate Interview Questions"}
          </button>

          {interviewQuestions && (
            <div className="answer">
              <h3>Generated Interview Questions</h3>

              <div className="interview-results">
                <ReactMarkdown>
                  {interviewQuestions}
                </ReactMarkdown>
              </div>
            </div>
          )}
        </section>

        {message && <p className="message">{message}</p>}
      </main>
    </div>
  );
}

export default App;
