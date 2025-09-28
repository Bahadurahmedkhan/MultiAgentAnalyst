import json
import random
import logging
from crewai import Task
from .agents import Quiz_Generator, Quiz_Grader, Data_Sorter, Outreach_Specialist, Admin_Interactor, Transcription_Agent, Video_Scorer

# Setup logging for tasks
logger = logging.getLogger('tasks')

# Mock data for student answers (50 students, 5 questions each)
# In a real system, this would come from a user form submission.
logger.info("Generating mock student answers for 50 students...")
MOCK_STUDENT_ANSWERS = {
    i + 1: [random.choice(['A', 'B', 'C', 'D']) for _ in range(5)]
    for i in range(50)
}
logger.info(f"Generated mock answers for {len(MOCK_STUDENT_ANSWERS)} students")

# --- Task Definitions ---

# Task 1: Generate the Quiz
logger.info('Creating Quiz Generation Task...')
quiz_generation_task = Task(
    description=(
        "Generate a 5-question multiple-choice quiz (A, B, C, D options) about the topic: "
        "'{topic}'. The output MUST be a JSON object containing two keys: "
        "'quiz_questions' (list of questions) and 'answer_key' (a dictionary mapping "
        "question number to the correct letter answer, e.g., {{'1': 'C', '2': 'A'}})."
    ),
    expected_output="A single, perfectly structured JSON object with the quiz questions and the answer key.",
    agent=Quiz_Generator,
    async_execution=False,
    output_file="quiz_output.json"
)
logger.info('Quiz Generation Task created')

# Task 2: Email All Students with Quiz Links
logger.info('Creating Quiz Email Task...')
quiz_email_task = Task(
    description=(
        "After the quiz has been generated, send quiz links to ALL students in the database. "
        "Use the database tool to get all students, then send each student a personalized email with their unique quiz link. "
        "The email should include: "
        "1. Welcome message for the AI Competition "
        "2. Instructions to take the quiz within the time limit "
        "3. Their personal quiz link: http://localhost:8000/api/quiz/[STUDENT_ID] "
        "4. Deadline information and next steps "
        "Use the `send_competition_email` tool to send emails to all students."
    ),
    expected_output="A confirmation message listing how many students received quiz links and email delivery status.",
    agent=Outreach_Specialist,
    context=[quiz_generation_task], # Must run after quiz is generated
    async_execution=False
)
logger.info('Quiz Email Task created')

# Task 3: Wait and Grade Real Quiz Submissions  
logger.info('Creating Real Quiz Grading Task...')
quiz_grading_task = Task(
    description=(
        "Wait for students to submit their quiz responses through the quiz links. "
        "Monitor the quiz submissions and grade them using the answer key from the quiz generation task. "
        "For each submission received, calculate the score (1 point per correct answer) and use the "
        "`update_student_quiz_score` tool to record their final score in the database. "
        "This task should process real submissions, not mock data. "
        "Continue monitoring until a reasonable time has passed or sufficient submissions are received."
    ),
    expected_output="A summary report of actual quiz submissions received and scored, with student scores updated in the database.",
    agent=Quiz_Grader,
    context=[quiz_email_task], # Wait for emails to be sent first
    async_execution=True 
)
logger.info('Quiz Grading Task created')

# Task 3: Select the Top 10
logger.info('Creating Student Selection Task...')
selection_task = Task(
    description=(
        "Query the database using the `get_top_n_students` tool to retrieve the 10 students with the highest `quiz_score`. "
        "Format the output as a simple, human-readable list of Name, Email, and Score."
    ),
    expected_output="A list of exactly 10 student profiles (ID, Name, Email, Score) who will proceed to the video round.",
    agent=Data_Sorter,
    context=[quiz_grading_task], # Ensures grading is complete before selection
    async_execution=False
)
logger.info('Student Selection Task created')


# Helper function to simulate the Admin receiving emails and updating the DB
# In a real system, this would be a separate Admin UI or script.
def mock_video_update(top_students_list, num_to_update=5):
    """
    Simulates the Admin manually updating the database with public YouTube links
    for a few students who supposedly responded to the email.
    """
    from .tools import DatabaseTool
    db_tool = DatabaseTool()
    
    # Mock video links (replace with real links for testing)
    mock_links = [
        "https://www.youtube.com/watch?v=Xz2Z0x3k_8s",
        "https://www.youtube.com/watch?v=X-4N9mQ1S3o",
        "https://www.youtube.com/watch?v=Xn1N2d3z4e5",
        "https://www.youtube.com/watch?v=Xo6o7p8q9r0",
        "https://www.youtube.com/watch?v=Xp1q2r3s4t5"
    ]
    
    # Assume 5 students (half the top 10) have responded and the Admin updates the DB
    updated_students = []
    
    # Check if the context (top students list) is a string and needs parsing
    if isinstance(top_students_list, str):
        # We need to extract IDs from the clean list output by the Data_Sorter
        import re
        student_ids = re.findall(r'ID: (\d+)', top_students_list)
        
        for i in range(min(num_to_update, len(student_ids))):
            student_id = int(student_ids[i])
            link = mock_links[i]
            # Use the tool defined in src/tools.py (we need to instantiate it again locally)
            db_tool.update_student_video_link(student_id=student_id, link=link)
            updated_students.append(f"ID {student_id}: {link}")
            
        return f"Admin has updated the database with video links for {len(updated_students)} students: {', '.join(updated_students)}"
    else:
        return "Error: Top student list context was not provided correctly for mock update."


# Task 5: Get Scoring Rubric from Admin (HITL Step)
logger.info('Creating Rubric Task...')
rubric_task = Task(
    description=(
        "Ask the human administrator to provide the structured scoring rubric for the YouTube video analysis. "
        "The output MUST be a JSON object defining the weighted criteria (e.g., {{'Content Clarity': 40, 'Presentation Style': 30, 'Technical Accuracy': 30}})."
    ),
    expected_output="A JSON object containing the scoring rubric (weighted criteria).",
    agent=Admin_Interactor,
    async_execution=False
)
logger.info('Rubric Task created')

# Task 6: Mock Video Link Update & Transcription
logger.info('Creating Transcription Task...')
transcription_task = Task(
    description=(
        "First, run the `mock_video_update` helper function to simulate the Admin adding video links for the top students into the database. "
        "Second, select the first updated student from the output of `mock_video_update` and use the `get_video_transcript` tool with their `video_link`. "
        "The output should contain the student ID and the complete transcript text for analysis."
    ),
    expected_output="The student ID and the full, extracted text transcript of the student's YouTube video.",
    agent=Transcription_Agent,
    context=[quiz_email_task], # Assumes quiz emails are sent and Admin has time to update
    callback=mock_video_update # Use the helper function here
)
logger.info('Transcription Task created')

# Task 7: Video Scoring and Final Database Update
logger.info('Creating Video Scoring Task...')
scoring_task = Task(
    description=(
        "Use the scoring rubric from the Admin Interactor (Task 5) and the video transcript from the Transcription Agent (Task 6). "
        "Analyze the transcript based on the rubric, calculate the final `video_score` (out of 100), and use the `update_student_video_score` tool to record this score in the database. "
        "Finally, list the student's ID, the final score, and a brief justification."
    ),
    expected_output="A report confirming the student's final video score was updated in the database, including the student ID and the score (e.g., ID 5: Score 85.0).",
    agent=Video_Scorer,
    context=[rubric_task, transcription_task], # Requires both the rules and the content
    async_execution=False
)
logger.info('Video Scoring Task created')
logger.info('All 7 tasks created successfully!')