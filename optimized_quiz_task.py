"""
Optimized Quiz Generation Task
This version simplifies the quiz generation to prevent agent getting stuck.
"""

import json
import logging
from crewai import Task
from .agents import Quiz_Generator

# Setup logging
logger = logging.getLogger('optimized_quiz')

def create_optimized_quiz_task(topic: str):
    """
    Create an optimized quiz generation task that's less likely to get stuck.
    """
    
    # Simplified task description to reduce complexity
    task_description = f"""
    Create a 5-question multiple-choice quiz about '{topic}'.
    
    Requirements:
    - 5 questions total
    - Each question has 4 options (A, B, C, D)
    - Questions should be clear and educational
    - Include one correct answer per question
    
    Output format (JSON):
    {{
        "quiz_questions": [
            {{
                "question": "Question text here?",
                "options": {{"A": "Option A", "B": "Option B", "C": "Option C", "D": "Option D"}}
            }}
        ],
        "answer_key": {{"1": "A", "2": "B", "3": "C", "4": "D", "5": "A"}}
    }}
    
    Keep the JSON structure simple and valid.
    """
    
    return Task(
        description=task_description,
        expected_output="A valid JSON object with quiz questions and answer key",
        agent=Quiz_Generator,
        async_execution=False,
        output_file="quiz_output.json"
    )

def create_fallback_quiz_task(topic: str):
    """
    Create a fallback quiz task with even simpler requirements.
    """
    
    simple_description = f"""
    Generate exactly 5 multiple-choice questions about '{topic}'.
    Each question needs 4 answer choices (A, B, C, D).
    Return as JSON with 'questions' and 'answers' keys.
    """
    
    return Task(
        description=simple_description,
        expected_output="JSON with 5 questions and their correct answers",
        agent=Quiz_Generator,
        async_execution=False
    )

# Example usage:
if __name__ == "__main__":
    # Test the optimized task
    topic = "Python Programming"
    task = create_optimized_quiz_task(topic)
    print(f"Created optimized quiz task for: {topic}")
