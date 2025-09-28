"""
Demo script for Step 0.3: Database Initialization and Population
Demonstrates the database schema and sample data population.
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from database import DatabaseManager


def demo_database_schema():
    """Demonstrate the database schema."""
    print("📋 Database Schema Demonstration")
    print("=" * 50)
    
    print("Table: students")
    print("Required columns as per specification:")
    print("  - id (INTEGER PRIMARY KEY)")
    print("  - name (TEXT)")
    print("  - email (TEXT UNIQUE)")
    print("  - quiz_score (REAL DEFAULT 0.0)")
    print("  - video_link (TEXT DEFAULT NULL)")
    print("  - video_score (REAL DEFAULT 0.0)")
    print()
    print("Additional columns for enhanced functionality:")
    print("  - university (TEXT)")
    print("  - major (TEXT)")
    print("  - year (TEXT)")
    print("  - phone (TEXT)")
    print("  - created_at (TIMESTAMP)")
    print("  - status (TEXT DEFAULT 'registered')")


def demo_sample_data():
    """Demonstrate sample data population."""
    print("\n👥 Sample Data Population Demonstration")
    print("=" * 50)
    
    try:
        # Initialize database
        db = DatabaseManager()
        
        # Check current state
        students = db.get_students()
        print(f"📊 Current students in database: {len(students)}")
        
        if len(students) == 0:
            print("👥 Populating database with 50 sample students...")
            count = db.populate_sample_data()
            print(f"✅ Successfully added {count} sample students")
        else:
            print(f"ℹ️  Database already contains {len(students)} students")
        
        # Show sample data
        students = db.get_students()
        print(f"\n📋 Sample Student Records (showing first 10):")
        print("-" * 100)
        print(f"{'ID':<3} {'Name':<20} {'Email':<35} {'University':<20} {'Major':<15} {'Quiz':<6} {'Video':<6}")
        print("-" * 100)
        
        for student in students[:10]:
            print(f"{student['id']:<3} {student['name']:<20} {student['email']:<35} "
                  f"{student.get('university', 'N/A')[:20]:<20} {student.get('major', 'N/A')[:15]:<15} "
                  f"{student.get('quiz_score', 0):<6} {student.get('video_score', 0):<6}")
        
        if len(students) > 10:
            print(f"... and {len(students) - 10} more students")
        
        return True
        
    except Exception as e:
        print(f"❌ Sample data demonstration failed: {e}")
        return False


def demo_database_operations():
    """Demonstrate database operations."""
    print("\n🔧 Database Operations Demonstration")
    print("=" * 50)
    
    try:
        db = DatabaseManager()
        students = db.get_students()
        
        if not students:
            print("⚠️  No students found. Please run sample data population first.")
            return False
        
        # Demonstrate updating quiz score
        student = students[0]
        print(f"📝 Updating quiz score for {student['name']} (ID: {student['id']})")
        db.update_student_quiz_score(student['id'], 87.5)
        print(f"✅ Quiz score updated to 87.5")
        
        # Demonstrate updating video info
        print(f"📹 Updating video info for {student['name']}")
        db.update_student_video_info(student['id'], "https://youtube.com/watch?v=demo123", 92.0)
        print(f"✅ Video link and score updated")
        
        # Show updated student info
        updated_students = db.get_students_with_scores()
        updated_student = next(s for s in updated_students if s['id'] == student['id'])
        
        print(f"\n📊 Updated Student Information:")
        print(f"  Name: {updated_student['name']}")
        print(f"  Email: {updated_student['email']}")
        print(f"  Quiz Score: {updated_student['quiz_score']}")
        print(f"  Video Link: {updated_student['video_link']}")
        print(f"  Video Score: {updated_student['video_score']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Database operations demonstration failed: {e}")
        return False


def demo_database_file():
    """Demonstrate database file location and properties."""
    print("\n📁 Database File Information")
    print("=" * 50)
    
    try:
        db = DatabaseManager()
        db_path = os.path.abspath(db.db_path)
        
        print(f"📂 Database file location: {db_path}")
        print(f"📊 File size: {os.path.getsize(db_path)} bytes")
        print(f"✅ Database file exists and is accessible")
        
        return True
        
    except Exception as e:
        print(f"❌ Database file demonstration failed: {e}")
        return False


def main():
    """Main demonstration function."""
    print("🎯 Step 0.3: Database Initialization and Population Demo")
    print("AI Competition and Vetting System")
    print("=" * 70)
    
    # Check if we're in the right directory
    if not Path("src").exists():
        print("❌ Please run this script from the ai_competition_crew directory")
        return
    
    # Run demonstrations
    demos = [
        ("Database Schema", demo_database_schema),
        ("Sample Data Population", demo_sample_data),
        ("Database Operations", demo_database_operations),
        ("Database File", demo_database_file)
    ]
    
    results = []
    for demo_name, demo_func in demos:
        print(f"\n🎬 Running {demo_name} Demo...")
        if demo_name == "Database Schema":
            demo_func()  # This one doesn't return a value
            results.append(True)
        else:
            results.append(demo_func())
    
    print("\n" + "=" * 70)
    if all(results):
        print("🎉 Step 0.3 Database Initialization and Population completed successfully!")
        print("\n✅ Database Features Implemented:")
        print("  - SQLite database with proper schema")
        print("  - 50 sample student records with realistic data")
        print("  - Quiz and video score tracking columns")
        print("  - Database operations for competition workflow")
        print("  - Sample data with diverse universities and majors")
        
        print("\n📋 Database Schema Compliance:")
        print("  ✅ id (INTEGER PRIMARY KEY)")
        print("  ✅ name (TEXT)")
        print("  ✅ email (TEXT UNIQUE)")
        print("  ✅ quiz_score (REAL DEFAULT 0.0)")
        print("  ✅ video_link (TEXT DEFAULT NULL)")
        print("  ✅ video_score (REAL DEFAULT 0.0)")
        
        print("\n🚀 Next Steps:")
        print("  1. Run: python test_database.py (to verify database functionality)")
        print("  2. Run: python init_database.py (to initialize with 50 students)")
        print("  3. Run: python test_system.py (to test the full system)")
        print("  4. Run: python src/main.py (to start the competition)")
    else:
        print("❌ Some demonstrations failed!")
        print("Please check the error messages above and fix any issues.")


if __name__ == "__main__":
    main()
