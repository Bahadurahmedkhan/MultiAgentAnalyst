import sqlite3
import random
import logging
# from crewai import Tool  # Commented out as it's not used in this file
import os
import requests
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs

# Setup logging for tools
logger = logging.getLogger('tools')

class DatabaseTool:
    """A tool for safe, centralized interaction with the SQLite database."""
    
    def __init__(self, db_path='students.db'):
        self.db_path = db_path
        logger.info(f"Initializing DatabaseTool with path: {db_path}")
        self._ensure_db_exists()
        logger.info("DatabaseTool initialized successfully")

    def _get_conn(self):
        return sqlite3.connect(self.db_path)

    def _ensure_db_exists(self):
        logger.info("Ensuring database and table structure exists...")
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                quiz_score REAL DEFAULT 0.0,
                video_link TEXT,
                video_score REAL DEFAULT 0.0
            )
        """)
        conn.commit()
        conn.close()
        logger.info("Database structure verified/created")

    def update_student_quiz_score(self, student_id: int, score: float):
        """Updates the quiz_score column for a specific student ID."""
        logger.info(f"Updating quiz score for student {student_id} to {score}")
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("UPDATE students SET quiz_score = ? WHERE id = ?", (score, student_id))
        conn.commit()
        conn.close()
        logger.info(f"Quiz score updated for student {student_id}")
        return f"Updated quiz score for student ID {student_id} to {score}."

    def get_all_student_data(self):
        """Retrieves all student data from the table for sorting/grading."""
        logger.info("Retrieving all student data from database...")
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        columns = [desc[0] for desc in cursor.description]
        data = cursor.fetchall()
        conn.close()
        student_list = [dict(zip(columns, row)) for row in data]
        logger.info(f"Retrieved data for {len(student_list)} students")
        return student_list
    
    def get_top_n_students(self, n: int = 10):
        """Queries and returns the top N students based on quiz_score."""
        logger.info(f"Retrieving top {n} students by quiz score...")
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email, quiz_score FROM students ORDER BY quiz_score DESC LIMIT ?", (n,))
        columns = [desc[0] for desc in cursor.description]
        top_students = [dict(zip(columns, row)) for row in cursor.fetchall()]
        conn.close()
        logger.info(f"Retrieved top {len(top_students)} students")
        return top_students

    def update_student_video_link(self, student_id: int, link: str):
        """Updates the video_link column for a specific student ID."""
        logger.info(f"Updating video link for student {student_id}")
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("UPDATE students SET video_link = ? WHERE id = ?", (link, student_id))
        conn.commit()
        conn.close()
        logger.info(f"Video link updated for student {student_id}")
        return f"Updated video link for student ID {student_id}."
    
    def update_student_video_score(self, student_id: int, score: float):
        """Updates the video_score column for a specific student ID."""
        logger.info(f"Updating video score for student {student_id} to {score}")
        conn = self._get_conn()
        cursor = conn.cursor()
        cursor.execute("UPDATE students SET video_score = ? WHERE id = ?", (score, student_id))
        conn.commit()
        conn.close()
        logger.info(f"Video score updated for student {student_id}")
        return f"Updated video score for student ID {student_id} to {score}."


# --- New Email Tool (For Step 2) ---
class EmailTool:
    """A tool for drafting and sending emails (simulated for MVP)."""

    def send_competition_email(self, recipients: str, subject: str, body: str):
        """
        Simulates sending a personalized competition email to the top students.
        (Implementation omitted for brevity, returns confirmation)
        """
        logger.info(f"Sending competition email to: {recipients}")
        print(f"\n--- SIMULATED EMAIL SENT ---")
        print(f"To: {recipients}")
        print(f"Subject: {subject}")
        print(f"--------------------------\n")
        logger.info("Competition email sent successfully")
        return f"Email drafted and 'sent' to {recipients}. Subject: {subject}"


# --- YouTube Transcription Tool (For Step 3) ---
class YouTubeTranscriptionTool:
    """A tool for safely extracting transcripts from public YouTube video URLs."""
    
    @staticmethod
    def _extract_video_id(url):
        """Extracts video ID from various YouTube URL formats."""
        parsed = urlparse(url)
        if parsed.hostname in ('www.youtube.com', 'youtube.com'):
            if 'v' in parse_qs(parsed.query):
                return parse_qs(parsed.query)['v'][0]
        elif parsed.hostname in ('youtu.be'):
            return parsed.path[1:]
        return None

    def get_video_transcript(self, video_url: str) -> str:
        """Extracts the transcript text from a public YouTube video URL."""
        logger.info(f"Extracting transcript from: {video_url}")
        video_id = self._extract_video_id(video_url)
        if not video_id:
            logger.error(f"Could not extract video ID from: {video_url}")
            return "Error: Could not extract a valid YouTube video ID from the URL."
        
        logger.info(f"Extracted video ID: {video_id}")
        try:
            # Use the youtube-transcript-api library to fetch the transcript
            logger.info("Fetching transcript from YouTube API...")
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=['en', 'es', 'de'])
            
            # Combine transcript text chunks into a single string
            transcript_text = ' '.join([item['text'] for item in transcript_list])
            
            if not transcript_text:
                logger.error(f"No transcript found for video ID: {video_id}")
                return f"Error: Transcript not found for video ID {video_id}. Subtitles may be disabled."
            
            logger.info(f"Successfully extracted transcript ({len(transcript_text)} characters)")
            return transcript_text

        except Exception as e:
            logger.error(f"Error retrieving transcript for {video_id}: {e}")
            return f"Error retrieving transcript for {video_id}: {e}"
