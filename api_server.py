"""
FastAPI Backend Server for CrewAI Competition Management System
Provides REST API endpoints for the React frontend to interact with the competition system.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables FIRST, before any other imports
# Use absolute path to ensure .env file is found
_env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(_env_path)

# Ensure OpenAI API key is set from environment variables
api_key = os.getenv('OPENAI_API_KEY', '')
if not api_key or api_key == 'your_openai_api_key_here':
    raise ValueError("OPENAI_API_KEY environment variable is required. Please set it in your .env file.")

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import asyncio
import uuid
from datetime import datetime

# Add the src directory to the path so we can import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.main import run_competition
from src.database import DatabaseManager

# Initialize the App
app = FastAPI(title="CrewAI Competition Backend", version="1.0.0")

# --- CORS Configuration ---
# Allow the React frontend (running on http://localhost:3000, common for development) to connect
origins = [
    "http://localhost:3000",  # Default React development port
    "http://127.0.0.1:3000",
    "http://localhost:3001",  # Alternative React port
    "http://127.0.0.1:3001",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Pydantic Models ---

class CompetitionInput(BaseModel):
    topic: str
    total_marks: int
    time_limit: int
    question_limit: int

class CompetitionResponse(BaseModel):
    crew_id: str
    status: str
    message: str
    timestamp: str

class CompetitionStatus(BaseModel):
    status: str
    message: str
    crew_id: Optional[str] = None
    timestamp: str

# --- Global State Management ---
competition_state = {
    "status": "IDLE",
    "message": "System is awaiting Admin input to launch a competition.",
    "crew_id": None,
    "timestamp": datetime.now().isoformat()
}

# --- API Endpoints ---

@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "message": "CrewAI Competition Backend API",
        "status": "running",
        "version": "1.0.0"
    }

@app.get("/api/status")
async def get_status():
    """Get current competition status."""
    return CompetitionStatus(
        status=competition_state["status"],
        message=competition_state["message"],
        crew_id=competition_state["crew_id"],
        timestamp=competition_state["timestamp"]
    )

@app.post("/api/launch-competition", response_model=CompetitionResponse)
async def launch_competition(request: CompetitionInput):
    """Launch a new competition with the specified parameters."""
    
    # Validate request
    if not request.topic or len(request.topic.strip()) == 0:
        raise HTTPException(status_code=400, detail="Topic cannot be empty")
    
    if request.total_marks <= 0 or request.question_limit <= 0:
        raise HTTPException(status_code=400, detail="Marks and question limit must be positive")
    
    if request.time_limit < 5:
        raise HTTPException(status_code=400, detail="Time limit must be at least 5 minutes")
    
    # Generate unique crew ID
    crew_id = str(uuid.uuid4())
    
    # Update competition state
    competition_state.update({
        "status": "LAUNCHING",
        "message": f"Launching competition for topic: {request.topic}",
        "crew_id": crew_id,
        "timestamp": datetime.now().isoformat()
    })
    
    try:
        # Launch the competition asynchronously using asyncio.to_thread
        # This ensures the server remains responsive while running the synchronous CrewAI function
        
        async def run_competition_task():
            try:
                # Update status to running
                competition_state.update({
                    "status": "RUNNING",
                    "message": f"Competition is running for topic: {request.topic}",
                    "timestamp": datetime.now().isoformat()
                })
                
                # Run the actual competition using asyncio.to_thread
                result = await asyncio.to_thread(run_competition, request.topic)
                
                # Update status to success
                competition_state.update({
                    "status": "SUCCESS",
                    "message": f"Competition completed successfully for topic: {request.topic}",
                    "timestamp": datetime.now().isoformat()
                })
                
            except Exception as e:
                # Update status to error
                competition_state.update({
                    "status": "ERROR",
                    "message": f"Competition failed: {str(e)}",
                    "timestamp": datetime.now().isoformat()
                })
        
        # Start the competition asynchronously
        asyncio.create_task(run_competition_task())
        
        return CompetitionResponse(
            crew_id=crew_id,
            status="LAUNCHING",
            message=f"Competition launched successfully! CrewID: {crew_id}. Agent 1 (Quiz Generator) is now running.",
            timestamp=competition_state["timestamp"]
        )
        
    except Exception as e:
        # Update state to error
        competition_state.update({
            "status": "ERROR",
            "message": f"Failed to launch competition: {str(e)}",
            "timestamp": datetime.now().isoformat()
        })
        
        raise HTTPException(status_code=500, detail=f"Failed to launch competition: {str(e)}")

@app.get("/api/students")
async def get_students():
    """Get list of students from the database."""
    try:
        db = DatabaseManager()
        students = db.get_students()
        return {"students": students}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve students: {str(e)}")

@app.get("/api/students/top")
async def get_top_students(limit: int = 10):
    """Get top performing students."""
    try:
        db = DatabaseManager()
        top_students = db.get_top_students(limit)
        return {"top_students": top_students}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve top students: {str(e)}")

@app.get("/api/quiz/{student_id}")
async def get_quiz(student_id: int):
    """Generate quiz page for a specific student."""
    try:
        # Get student info
        db = DatabaseManager()
        student = db.get_student_by_id(student_id)
        if not student:
            raise HTTPException(status_code=404, detail="Student not found")
        
        # Get the latest quiz from quiz output file
        quiz_file = "quiz_output.json"
        if not os.path.exists(quiz_file):
            raise HTTPException(status_code=404, detail="No quiz available yet")
        
        import json
        with open(quiz_file, 'r') as f:
            quiz_data = json.load(f)
        
        # Read HTML template
        with open('quiz_template.html', 'r') as f:
            template = f.read()
        
        # Generate questions HTML
        questions_html = ""
        for i, question in enumerate(quiz_data.get('quiz_questions', []), 1):
            questions_html += f"""
            <div class="question">
                <h3>Question {i}</h3>
                <p>{question.get('question', '')}</p>
                <div class="options">
            """
            for option_key, option_text in question.get('options', {}).items():
                questions_html += f"""
                    <div class="option">
                        <input type="radio" name="question_{i}" value="{option_key}" id="q{i}_{option_key}">
                        <label for="q{i}_{option_key}">{option_key}) {option_text}</label>
                    </div>
                """
            questions_html += "</div></div>"
        
        # Replace template variables
        html_content = template.replace('{{student_id}}', str(student['id']))
        html_content = html_content.replace('{{student_name}}', student['name'])
        html_content = html_content.replace('{{topic}}', 'AI Fundamentals')  # TODO: Get from competition
        html_content = html_content.replace('{{time_limit}}', '15')
        html_content = html_content.replace('{{question_count}}', str(len(quiz_data.get('quiz_questions', []))))
        html_content = html_content.replace('{{competition_id}}', competition_state.get('crew_id', ''))
        html_content = html_content.replace('{{questions_html}}', questions_html)
        
        return {"html": html_content, "student": student}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate quiz: {str(e)}")

class QuizSubmission(BaseModel):
    student_id: int
    competition_id: str
    answers: dict
    submitted_at: str

@app.post("/api/submit-quiz")
async def submit_quiz(submission: QuizSubmission):
    """Handle quiz submission from students."""
    try:
        # Store the submission in database
        db = DatabaseManager()
        
        # TODO: Grade the submission and update score
        # For now, just store the raw submission
        import json
        submission_data = {
            "student_id": submission.student_id,
            "competition_id": submission.competition_id,
            "answers": submission.answers,
            "submitted_at": submission.submitted_at
        }
        
        # You could store this in a new submissions table
        # For now, we'll trigger the grading agent
        
        return {"success": True, "message": "Quiz submitted successfully", "submission_id": str(uuid.uuid4())}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to submit quiz: {str(e)}")

@app.post("/api/reset")
async def reset_competition():
    """Reset the competition state to IDLE."""
    competition_state.update({
        "status": "IDLE",
        "message": "System is awaiting Admin input to launch a competition.",
        "crew_id": None,
        "timestamp": datetime.now().isoformat()
    })
    return {"message": "Competition state reset to IDLE"}

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting CrewAI Competition Backend API Server...")
    print("📡 API will be available at: http://localhost:8000")
    print("📖 API Documentation: http://localhost:8000/docs")
    print("🌐 CORS enabled for React frontend on localhost:3000")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
