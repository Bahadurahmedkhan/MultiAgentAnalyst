"""
Database initialization and management for the AI Competition System.
Handles SQLite database setup and provides database operations.
"""

import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Any, Optional


class DatabaseManager:
    """Manages SQLite database operations for the competition system."""
    
    def __init__(self, db_path: str = "students.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize the database with required tables."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Students table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                quiz_score REAL DEFAULT 0.0,
                video_link TEXT DEFAULT NULL,
                video_score REAL DEFAULT 0.0,
                university TEXT,
                major TEXT,
                year TEXT,
                phone TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'registered'
            )
        ''')
        
        # Quizzes table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS quizzes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                questions TEXT NOT NULL,  -- JSON string
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'active'
            )
        ''')
        
        # Quiz submissions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS quiz_submissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                quiz_id INTEGER,
                answers TEXT NOT NULL,  -- JSON string
                score INTEGER,
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students (id),
                FOREIGN KEY (quiz_id) REFERENCES quizzes (id)
            )
        ''')
        
        # Video submissions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS video_submissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                youtube_url TEXT NOT NULL,
                transcript TEXT,
                score INTEGER,
                feedback TEXT,
                submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students (id)
            )
        ''')
        
        # Competition phases table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS competition_phases (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                phase_name TEXT NOT NULL,
                status TEXT DEFAULT 'pending',
                started_at TIMESTAMP,
                completed_at TIMESTAMP,
                data TEXT  -- JSON string for phase-specific data
            )
        ''')
        
        # Admin settings table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS admin_settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                setting_name TEXT UNIQUE NOT NULL,
                setting_value TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_student(self, name: str, email: str, university: str = None, 
                   major: str = None, year: str = None, phone: str = None) -> int:
        """Add a new student to the database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO students (name, email, university, major, year, phone)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, email, university, major, year, phone))
        
        student_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return student_id
    
    def get_students(self, status: str = None) -> List[Dict[str, Any]]:
        """Get all students or filter by status."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if status:
            cursor.execute('SELECT * FROM students WHERE status = ?', (status,))
        else:
            cursor.execute('SELECT * FROM students')
        
        columns = [description[0] for description in cursor.description]
        students = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        conn.close()
        return students
    
    def get_student_by_id(self, student_id: int) -> Dict[str, Any]:
        """Get a specific student by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
        
        row = cursor.fetchone()
        if row:
            columns = [description[0] for description in cursor.description]
            student = dict(zip(columns, row))
        else:
            student = None
        
        conn.close()
        return student
    
    def create_quiz(self, title: str, description: str, questions: List[Dict]) -> int:
        """Create a new quiz."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO quizzes (title, description, questions)
            VALUES (?, ?, ?)
        ''', (title, description, json.dumps(questions)))
        
        quiz_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return quiz_id
    
    def submit_quiz(self, student_id: int, quiz_id: int, answers: List[Dict], score: int) -> int:
        """Submit quiz answers and score."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO quiz_submissions (student_id, quiz_id, answers, score)
            VALUES (?, ?, ?, ?)
        ''', (student_id, quiz_id, json.dumps(answers), score))
        
        submission_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return submission_id
    
    def get_top_students(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get top students by quiz score."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT s.*, qs.score, qs.submitted_at
            FROM students s
            JOIN quiz_submissions qs ON s.id = qs.student_id
            ORDER BY qs.score DESC
            LIMIT ?
        ''', (limit,))
        
        columns = [description[0] for description in cursor.description]
        students = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        conn.close()
        return students
    
    def submit_video(self, student_id: int, youtube_url: str, transcript: str = None) -> int:
        """Submit video for analysis."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO video_submissions (student_id, youtube_url, transcript)
            VALUES (?, ?, ?)
        ''', (student_id, youtube_url, transcript))
        
        submission_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return submission_id
    
    def update_video_score(self, submission_id: int, score: int, feedback: str):
        """Update video submission with score and feedback."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE video_submissions 
            SET score = ?, feedback = ?
            WHERE id = ?
        ''', (score, feedback, submission_id))
        
        conn.commit()
        conn.close()
    
    def get_competition_rankings(self) -> List[Dict[str, Any]]:
        """Get final competition rankings combining quiz and video scores."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                s.name,
                s.email,
                s.university,
                qs.score as quiz_score,
                vs.score as video_score,
                (COALESCE(qs.score, 0) + (COALESCE(vs.score, 0)) as total_score
            FROM students s
            LEFT JOIN quiz_submissions qs ON s.id = qs.student_id
            LEFT JOIN video_submissions vs ON s.id = vs.student_id
            WHERE qs.score IS NOT NULL
            ORDER BY total_score DESC
        ''')
        
        columns = [description[0] for description in cursor.description]
        rankings = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        conn.close()
        return rankings
    
    def update_phase_status(self, phase_name: str, status: str, data: Dict = None):
        """Update competition phase status."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if status == 'started':
            cursor.execute('''
                INSERT OR REPLACE INTO competition_phases (phase_name, status, started_at, data)
                VALUES (?, ?, ?, ?)
            ''', (phase_name, status, datetime.now(), json.dumps(data) if data else None))
        elif status == 'completed':
            cursor.execute('''
                UPDATE competition_phases 
                SET status = ?, completed_at = ?, data = ?
                WHERE phase_name = ?
            ''', (status, datetime.now(), json.dumps(data) if data else None, phase_name))
        else:
            cursor.execute('''
                INSERT OR REPLACE INTO competition_phases (phase_name, status, data)
                VALUES (?, ?, ?)
            ''', (phase_name, status, json.dumps(data) if data else None))
        
        conn.commit()
        conn.close()
    
    def get_admin_setting(self, setting_name: str) -> Optional[str]:
        """Get admin setting value."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT setting_value FROM admin_settings WHERE setting_name = ?', (setting_name,))
        result = cursor.fetchone()
        
        conn.close()
        return result[0] if result else None
    
    def set_admin_setting(self, setting_name: str, setting_value: str):
        """Set admin setting value."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO admin_settings (setting_name, setting_value, updated_at)
            VALUES (?, ?, ?)
        ''', (setting_name, setting_value, datetime.now()))
        
        conn.commit()
        conn.close()
    
    def update_student_quiz_score(self, student_id: int, score: float):
        """Update student's quiz score in the students table."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE students 
            SET quiz_score = ?
            WHERE id = ?
        ''', (score, student_id))
        
        conn.commit()
        conn.close()
    
    def update_student_video_info(self, student_id: int, video_link: str, score: float = 0.0):
        """Update student's video link and score in the students table."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE students 
            SET video_link = ?, video_score = ?
            WHERE id = ?
        ''', (video_link, score, student_id))
        
        conn.commit()
        conn.close()
    
    def get_students_with_scores(self) -> List[Dict[str, Any]]:
        """Get all students with their quiz and video scores."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, email, quiz_score, video_link, video_score, university, major, year
            FROM students
            ORDER BY quiz_score DESC, video_score DESC
        ''')
        
        columns = [description[0] for description in cursor.description]
        students = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        conn.close()
        return students
    
    def populate_sample_data(self):
        """Populate the database with 50 sample student records."""
        import random
        
        # Sample data for generating realistic student records
        first_names = [
            'Alex', 'Jordan', 'Taylor', 'Morgan', 'Casey', 'Riley', 'Avery', 'Quinn',
            'Sage', 'River', 'Skyler', 'Phoenix', 'Blake', 'Cameron', 'Drew', 'Emery',
            'Finley', 'Hayden', 'Jamie', 'Kendall', 'Lane', 'Parker', 'Reese', 'Rowan',
            'Sawyer', 'Sidney', 'Tatum', 'Tyler', 'Val', 'Wren', 'Zion', 'Adrian',
            'Bailey', 'Brooklyn', 'Carson', 'Dakota', 'Ellis', 'Harper', 'Indigo',
            'Jasper', 'Kai', 'Lennox', 'Marlowe', 'Nova', 'Orion', 'Peyton', 'Quincy'
        ]
        
        last_names = [
            'Anderson', 'Brown', 'Clark', 'Davis', 'Evans', 'Foster', 'Garcia', 'Harris',
            'Johnson', 'King', 'Lee', 'Miller', 'Nelson', 'Owen', 'Parker', 'Quinn',
            'Roberts', 'Smith', 'Taylor', 'Underwood', 'Vargas', 'White', 'Young', 'Zhang',
            'Adams', 'Baker', 'Campbell', 'Carter', 'Edwards', 'Flores', 'Green', 'Hall',
            'Jackson', 'Jones', 'Lewis', 'Martin', 'Moore', 'Murphy', 'Perez', 'Reed',
            'Richardson', 'Robinson', 'Rodriguez', 'Sanchez', 'Scott', 'Thompson', 'Turner'
        ]
        
        universities = [
            'Stanford University', 'MIT', 'Harvard University', 'UC Berkeley', 'Carnegie Mellon',
            'Georgia Tech', 'University of Washington', 'University of Michigan', 'Cornell University',
            'Princeton University', 'Yale University', 'Columbia University', 'University of Chicago',
            'Northwestern University', 'Duke University', 'Johns Hopkins University', 'Rice University',
            'Vanderbilt University', 'Emory University', 'Georgetown University'
        ]
        
        majors = [
            'Computer Science', 'Data Science', 'Artificial Intelligence', 'Machine Learning',
            'Software Engineering', 'Information Systems', 'Cybersecurity', 'Robotics',
            'Computer Engineering', 'Mathematics', 'Statistics', 'Physics', 'Cognitive Science',
            'Human-Computer Interaction', 'Bioinformatics', 'Computational Biology'
        ]
        
        years = ['Freshman', 'Sophomore', 'Junior', 'Senior', 'Graduate Student', 'PhD Student']
        
        # Generate 50 sample students
        students_data = []
        for i in range(50):
            first_name = random.choice(first_names)
            last_name = random.choice(last_names)
            name = f"{first_name} {last_name}"
            email = f"{first_name.lower()}.{last_name.lower()}@{random.choice(universities).split()[0].lower()}.edu"
            university = random.choice(universities)
            major = random.choice(majors)
            year = random.choice(years)
            
            students_data.append({
                'name': name,
                'email': email,
                'university': university,
                'major': major,
                'year': year,
                'quiz_score': 0.0,
                'video_link': None,
                'video_score': 0.0
            })
        
        # Insert students into database
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for student in students_data:
            cursor.execute('''
                INSERT INTO students (name, email, university, major, year, quiz_score, video_link, video_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                student['name'], student['email'], student['university'], 
                student['major'], student['year'], student['quiz_score'], 
                student['video_link'], student['video_score']
            ))
        
        conn.commit()
        conn.close()
        
        return len(students_data)


# Initialize database on import
db = DatabaseManager()
