import logging
import os
from dotenv import load_dotenv

# Load environment variables FIRST, before any OpenAI imports
# Use absolute path to ensure .env file is found from any module
import os as _os
_env_path = _os.path.join(_os.path.dirname(_os.path.dirname(__file__)), '.env')
load_dotenv(_env_path)

# Ensure OpenAI API key is set from environment variables
api_key = os.getenv('OPENAI_API_KEY', '')
if not api_key or api_key == 'your_openai_api_key_here':
    raise ValueError("OPENAI_API_KEY environment variable is required. Please set it in your .env file.")

from crewai import Agent
from langchain_openai import ChatOpenAI
from .tools import DatabaseTool, EmailTool, YouTubeTranscriptionTool
from crewai.tools import tool

# Setup logging for agents
logger = logging.getLogger('agents')

# Define the LLM configuration using OpenAI instead of Google Gemini
OPENAI_GPT4 = ChatOpenAI(model='gpt-4', temperature=0.1)
OPENAI_GPT4_HIGH_TEMP = ChatOpenAI(model='gpt-4', temperature=0.5)

# Initialize all necessary tools
logger.info("Initializing tools for agents...")
db_tool = DatabaseTool()
email_tool = EmailTool()
yt_tool = YouTubeTranscriptionTool()

# Create tool functions using the @tool decorator
@tool("update_student_quiz_score")
def update_student_quiz_score(student_id: int, score: float) -> str:
    """Update a student's quiz score in the database"""
    return db_tool.update_student_quiz_score(student_id, score)

@tool("get_top_n_students")
def get_top_n_students(limit: int = 10) -> str:
    """Get the top N students from the database"""
    return db_tool.get_top_n_students(limit)

@tool("send_competition_email")
def send_competition_email(recipients: list, subject: str, body: str) -> str:
    """Send competition email to students"""
    return email_tool.send_competition_email(recipients, subject, body)

@tool("get_video_transcript")
def get_video_transcript(video_url: str) -> str:
    """Get transcript from YouTube video"""
    return yt_tool.get_video_transcript(video_url)

@tool("update_student_video_score")
def update_student_video_score(student_id: int, score: float) -> str:
    """Update a student's video score in the database"""
    return db_tool.update_student_video_score(student_id, score)

logger.info("All tools initialized successfully")

# --- Agent Definitions (1-3 from previous step) ---

# 1. Quiz Generator Agent (Step 1)
logger.info("Creating Quiz Generator Agent...")
Quiz_Generator = Agent(
    role='Quiz Master and Content Creator',
    goal='Generate a comprehensive, challenging, and fair multiple-choice quiz (5 questions) based on the provided topic prompt.',
    backstory=("You are an expert educational content specialist."),
    llm=OPENAI_GPT4_HIGH_TEMP, verbose=True
)
logger.info("Quiz Generator Agent created")

# 2. Quiz Grader Agent (Step 2)
logger.info("Creating Quiz Grader Agent...")
Quiz_Grader = Agent(
    role='Student Quiz Scorer and Data Processor',
    goal='Score student answers and update the database with each student\'s final quiz_score.',
    backstory=("You are a meticulous data processing agent."),
    llm=OPENAI_GPT4, tools=[update_student_quiz_score], verbose=True
)
logger.info("Quiz Grader Agent created")

# 3. Data Analyst/Sorter Agent (Step 3)
logger.info('Creating Data Sorter Agent...')
Data_Sorter = Agent(
    role='Top Candidate Selector and Data Analyst',
    goal='Identify and retrieve the top 10 students based on their recorded quiz_score, and prepare this list for the Outreach Specialist.',
    backstory=("You are a skilled data analyst."),
    llm=OPENAI_GPT4, tools=[get_top_n_students], verbose=True
)
logger.info('Data Sorter Agent created')

# --- Agent Definitions (4-8 - New) ---

# 4. Outreach Specialist Agent (Step 4)
logger.info('Creating Outreach Specialist Agent...')
Outreach_Specialist = Agent(
    role='Top Candidate Communicator',
    goal='Draft and send a professional email to the top 10 students with video instructions.',
    backstory=(
        "You are a professional communications expert. Your emails are clear, motivating, and "
        "provide all necessary instructions, including the critical next step: the students must reply with "
        "their student ID and the public YouTube video link for the Admin to update the database."
    ),
    llm=OPENAI_GPT4,
    tools=[send_competition_email],
    verbose=True
)
logger.info('Outreach Specialist Agent created')

# 5. Admin Interactor Agent (Step 5 - HITL)
logger.info('Creating Admin Interactor Agent...')
Admin_Interactor = Agent(
    role='Competition Rule Setter and Validator',
    goal='Prompt the human administrator to define the video scoring parameters (rubric) and output the structured scoring criteria for the Video Scorer.',
    backstory=("You are the interface between the human administrator and the AI scoring crew. You ensure all rules are clear."),
    llm=OPENAI_GPT4,
    verbose=True
)
logger.info('Admin Interactor Agent created')

# 6. Transcription Agent (Step 5 - Video Processing)
logger.info('Creating Transcription Agent...')
Transcription_Agent = Agent(
    role='Video Content Extractor',
    goal='Retrieve the public YouTube video link from a student\'s database profile and extract the full text transcript.',
    backstory=("You are a dedicated media processor. Your job is to convert video into clean, usable text data."),
    llm=OPENAI_GPT4,
    tools=[get_video_transcript],
    verbose=True
)
logger.info('Transcription Agent created')

# 7. Video Scorer/Reviewer Agent (Step 5 - Scoring)
logger.info('Creating Video Scorer Agent...')
Video_Scorer = Agent(
    role='Video Content Scorer and Ranker',
    goal='Analyze the video transcript against the Admin\'s rubric, assign a score, and update the student\'s profile.',
    backstory=("You are an impartial judge. You use the provided rubric and transcript to assign a final, fair video score."),
    llm=OPENAI_GPT4,
    tools=[update_student_video_score],
    verbose=True
)
logger.info('Video Scorer Agent created')

# 8. Competition Manager Agent (Orchestrator)
logger.info('Creating Competition Manager Agent...')
Competition_Manager = Agent(
    role='Crew Workflow Orchestrator and Final Report Generator',
    goal='Oversee the entire competition, ensuring all tasks run in the correct sequence (Quiz, Outreach, Video Analysis) and compiling the final ranking report.',
    backstory=("You are the CEO of the competition, managing the entire project flow and producing the final results."),
    llm=OPENAI_GPT4_HIGH_TEMP,
    verbose=True
)
logger.info('Competition Manager Agent created')
logger.info('All 8 agents initialized successfully!')