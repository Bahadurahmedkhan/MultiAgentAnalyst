"""
Robust Competition Runner with Timeout and Error Handling
This version includes timeout protection and better error handling.
"""

import asyncio
import logging
import signal
import sys
from datetime import datetime
from typing import Optional

# Setup logging
logger = logging.getLogger('robust_competition')

class CompetitionTimeoutError(Exception):
    """Raised when competition execution times out."""
    pass

class RobustCompetitionRunner:
    """A robust competition runner with timeout and error handling."""
    
    def __init__(self, timeout_minutes: int = 30):
        self.timeout_minutes = timeout_minutes
        self.timeout_seconds = timeout_minutes * 60
        self.start_time = None
        
    def timeout_handler(self, signum, frame):
        """Handle timeout signal."""
        elapsed = (datetime.now() - self.start_time).total_seconds()
        raise CompetitionTimeoutError(
            f"Competition timed out after {elapsed:.1f} seconds "
            f"({self.timeout_minutes} minutes limit)"
        )
    
    async def run_competition_with_timeout(self, topic: str):
        """Run competition with timeout protection."""
        self.start_time = datetime.now()
        logger.info(f"Starting competition with {self.timeout_minutes} minute timeout")
        
        # Set up timeout signal
        if hasattr(signal, 'SIGALRM'):  # Unix systems
            signal.signal(signal.SIGALRM, self.timeout_handler)
            signal.alarm(self.timeout_seconds)
        
        try:
            # Import here to avoid circular imports
            from src.main import run_competition
            
            # Run the competition
            result = await asyncio.to_thread(run_competition, topic)
            
            # Clear timeout
            if hasattr(signal, 'SIGALRM'):
                signal.alarm(0)
            
            elapsed = (datetime.now() - self.start_time).total_seconds()
            logger.info(f"Competition completed successfully in {elapsed:.1f} seconds")
            
            return result
            
        except CompetitionTimeoutError as e:
            logger.error(f"Competition timeout: {e}")
            raise
        except Exception as e:
            elapsed = (datetime.now() - self.start_time).total_seconds()
            logger.error(f"Competition failed after {elapsed:.1f} seconds: {e}")
            raise
        finally:
            # Clear timeout signal
            if hasattr(signal, 'SIGALRM'):
                signal.alarm(0)

def create_robust_quiz_task(topic: str, max_retries: int = 3):
    """
    Create a robust quiz task with retry logic.
    """
    from crewai import Task
    from .agents import Quiz_Generator
    
    # Simplified task description
    task_description = f"""
    Create a simple 5-question quiz about '{topic}'.
    
    Format your response as JSON:
    {{
        "questions": [
            {{"q": "Question 1?", "options": ["A", "B", "C", "D"], "correct": "A"}},
            {{"q": "Question 2?", "options": ["A", "B", "C", "D"], "correct": "B"}}
        ]
    }}
    
    Keep it simple and valid JSON.
    """
    
    return Task(
        description=task_description,
        expected_output="Valid JSON with 5 quiz questions",
        agent=Quiz_Generator,
        async_execution=False,
        max_retries=max_retries
    )

async def run_robust_competition(topic: str, timeout_minutes: int = 30):
    """Run competition with robust error handling."""
    runner = RobustCompetitionRunner(timeout_minutes)
    
    try:
        result = await runner.run_competition_with_timeout(topic)
        return result
    except CompetitionTimeoutError:
        logger.error("Competition timed out - consider reducing complexity or increasing timeout")
        return {"error": "timeout", "message": "Competition timed out"}
    except Exception as e:
        logger.error(f"Competition failed: {e}")
        return {"error": "execution_failed", "message": str(e)}

# Example usage
if __name__ == "__main__":
    import asyncio
    
    async def main():
        topic = "Machine Learning"
        result = await run_robust_competition(topic, timeout_minutes=15)
        print(f"Result: {result}")
    
    asyncio.run(main())
