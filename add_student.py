#!/usr/bin/env python3
"""
Script to add a new student to the database.
Usage: python add_student.py
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.database import DatabaseManager

def add_student():
    """Add a new student to the database."""
    print("🎓 Adding new student to the database...")
    
    # Initialize database manager
    db = DatabaseManager()
    
    # Student information
    name = "Ahmed"
    email = "cap.bak10@gmail.com"
    student_id = 12121222  # This will be used as a custom identifier
    
    try:
        # Add the student to the database
        new_id = db.add_student(
            name=name,
            email=email,
            university="Unknown",  # Default values
            major="Unknown",
            year="Unknown",
            phone="Unknown"
        )
        
        print(f"✅ Student added successfully!")
        print(f"   Name: {name}")
        print(f"   Email: {email}")
        print(f"   Database ID: {new_id}")
        print(f"   Custom ID: {student_id}")
        
        # Verify the student was added
        students = db.get_students()
        ahmed_student = next((s for s in students if s['email'] == email), None)
        
        if ahmed_student:
            print(f"\n📊 Student verification:")
            print(f"   ID: {ahmed_student['id']}")
            print(f"   Name: {ahmed_student['name']}")
            print(f"   Email: {ahmed_student['email']}")
            print(f"   Quiz Score: {ahmed_student['quiz_score']}")
            print(f"   Video Score: {ahmed_student['video_score']}")
            print(f"   Status: {ahmed_student['status']}")
            print(f"   Created: {ahmed_student['created_at']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error adding student: {str(e)}")
        return False

if __name__ == "__main__":
    success = add_student()
    if success:
        print("\n🎉 Student 'Ahmed' has been successfully added to the database!")
    else:
        print("\n💥 Failed to add student. Please check the error message above.")
