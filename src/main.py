import os
import sys
import argparse
import logging
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables FIRST
# Use absolute path to ensure .env file is found from any module
import os as _os
_env_path = _os.path.join(_os.path.dirname(_os.path.dirname(__file__)), '.env')
load_dotenv(_env_path)

# Ensure OpenAI API key is set - override placeholder if needed
api_key = os.getenv('OPENAI_API_KEY', '')
if not api_key or api_key == 'your_openai_api_key_here':
    raise ValueError("OPENAI_API_KEY environment variable is required. Please set it in your .env file.")

from crewai import Crew, Process, Task
from .agents import (
    Quiz_Generator, Quiz_Grader, Data_Sorter, Outreach_Specialist, 
    Admin_Interactor, Transcription_Agent, Video_Scorer, Competition_Manager
)
from .tasks import (
    quiz_generation_task, quiz_email_task, quiz_grading_task, selection_task, 
    rubric_task, transcription_task, scoring_task
)
from .tools import DatabaseTool

# Configure logging
def setup_logging():
    """Setup comprehensive logging for the competition system."""
    # Create logs directory if it doesn't exist
    os.makedirs('logs', exist_ok=True)
    
    # Create timestamp for log file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_filename = f'logs/competition_{timestamp}.log'
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename),
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    # Create specific loggers for different components
    logger = logging.getLogger('competition')
    logger.info(f"Competition logging initialized - Log file: {log_filename}")
    return logger

# --- Final Task Definition ---

# Task 8: Final Report Compilation
final_report_task = [
    Task(
        description=(
            "Retrieve the final ranked list of all students who completed both the quiz and video stages. "
            "Use the `get_all_student_data` tool to fetch the database contents. "
            "Sort all students by the SUM of their `quiz_score` and `video_score` (max 105 points). "
            "Generate a final, structured report listing the Top 10 Overall Students with their combined scores. "
            "Address the final report to the 'Competition Administration'."
        ),
        expected_output="A professional, ranked list of the Top 10 students overall, showing their ID, Name, Quiz Score, Video Score, and Total Score.",
        agent=Competition_Manager,
        context=[scoring_task] # Ensures all scoring is complete
    )
]

# --- Main Execution Crew Setup ---

def run_competition(topic: str):
    """Initializes and runs the CrewAI competition workflow."""
    
    # Setup logging
    logger = setup_logging()
    logger.info(f"Starting competition workflow for topic: '{topic}'")
    
    # Initialize the DatabaseTool and ensure the database is ready
    logger.info("Initializing database connection...")
    db_tool = DatabaseTool()
    logger.info("Database connection established")
    
    # 1. Update tasks with the dynamic topic
    logger.info("Updating task descriptions with topic...")
    all_tasks = [
        quiz_generation_task, quiz_email_task, quiz_grading_task, selection_task, 
        rubric_task, transcription_task, scoring_task
    ]
    for task in all_tasks:
        # Use replace instead of format to avoid conflicts with JSON braces
        task.description = task.description.replace('{topic}', topic)
    logger.info(f"Updated {len(all_tasks)} tasks with topic: '{topic}'")

    # 2. Form the Crew
    logger.info("Initializing competition crew with 8 agents...")
    competition_crew = Crew(
        agents=[
            Quiz_Generator, Quiz_Grader, Data_Sorter, Outreach_Specialist, 
            Admin_Interactor, Transcription_Agent, Video_Scorer, Competition_Manager
        ],
        tasks=all_tasks + final_report_task, # Use all 8 defined tasks
        process=Process.sequential, # Enforce strict sequential execution
        manager_llm=Competition_Manager.llm, # Use the Orchestrator's LLM
        verbose=True
    )
    logger.info("Competition crew initialized successfully")

    # 3. Kick off the competition
    logger.info("Starting competition execution...")
    print(f"\n--- Starting Competition on Topic: '{topic}' ---")
    
    try:
        result = competition_crew.kickoff(inputs={'topic': topic})
        logger.info("Competition completed successfully!")
        
        print("\n\n################################################")
        print("              COMPETITION FINISHED")
        print("################################################")
        print(result)
        
        logger.info("Final competition results logged")
        
    except Exception as e:
        logger.error(f"Competition failed with error: {str(e)}")
        raise

if __name__ == "__main__":
    # Simple command-line argument handling for the topic
    parser = argparse.ArgumentParser(description="Run the Multi-Agent Competition System.")
    parser.add_argument(
        '--topic',
        type=str,
        required=True,
        help="The subject matter for the quiz and video assignment (e.g., 'Fundamentals of Quantum Computing')."
    )
    args = parser.parse_args()
    
    # Execute the crew
    run_competition(args.topic)