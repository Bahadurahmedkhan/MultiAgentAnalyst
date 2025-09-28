"""
Test script for database initialization and population.
Verifies that the database schema and sample data are working correctly.
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

def test_database_initialization():
    """Test database initialization and schema."""
    try:
        from database import DatabaseManager
        
        print("🧪 Testing Database Initialization...")
        
        # Initialize database
        db = DatabaseManager()
        print("✅ Database initialized successfully")
        
        # Test schema by checking if we can query students
        students = db.get_students()
        print(f"✅ Database schema working (found {len(students)} students)")
        
        return True
        
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False

def test_sample_data_population():
    """Test sample data population."""
    try:
        from database import db
        
        print("\n🧪 Testing Sample Data Population...")
        
        # Check current student count
        students_before = db.get_students()
        print(f"📊 Students before population: {len(students_before)}")
        
        # If no students exist, populate
        if len(students_before) == 0:
            print("👥 Populating with sample data...")
            count = db.populate_sample_data()
            print(f"✅ Added {count} sample students")
        else:
            print(f"ℹ️  Database already contains {len(students_before)} students")
        
        # Verify population
        students_after = db.get_students()
        print(f"📊 Total students after: {len(students_after)}")
        
        # Show sample data
        if students_after:
            print("\n📋 Sample student data:")
            print("-" * 80)
            print(f"{'ID':<3} {'Name':<20} {'Email':<30} {'Quiz Score':<10} {'Video Score':<10}")
            print("-" * 80)
            
            for student in students_after[:5]:
                print(f"{student['id']:<3} {student['name']:<20} {student['email']:<30} "
                      f"{student.get('quiz_score', 0):<10} {student.get('video_score', 0):<10}")
            
            if len(students_after) > 5:
                print(f"... and {len(students_after) - 5} more students")
        
        return True
        
    except Exception as e:
        print(f"❌ Sample data population failed: {e}")
        return False

def test_database_operations():
    """Test database operations."""
    try:
        from database import db
        
        print("\n🧪 Testing Database Operations...")
        
        # Test getting students with scores
        students_with_scores = db.get_students_with_scores()
        print(f"✅ get_students_with_scores() returned {len(students_with_scores)} students")
        
        # Test updating quiz score
        if students_with_scores:
            student_id = students_with_scores[0]['id']
            db.update_student_quiz_score(student_id, 85.5)
            print(f"✅ Updated quiz score for student {student_id}")
            
            # Test updating video info
            db.update_student_video_info(student_id, "https://youtube.com/watch?v=test", 92.0)
            print(f"✅ Updated video info for student {student_id}")
        
        return True
        
    except Exception as e:
        print(f"❌ Database operations failed: {e}")
        return False

def test_database_schema():
    """Test database schema compliance."""
    try:
        from database import db
        import sqlite3
        
        print("\n🧪 Testing Database Schema...")
        
        # Connect to database and check schema
        conn = sqlite3.connect(db.db_path)
        cursor = conn.cursor()
        
        # Get table info
        cursor.execute("PRAGMA table_info(students)")
        columns = cursor.fetchall()
        
        # Check required columns
        required_columns = ['id', 'name', 'email', 'quiz_score', 'video_link', 'video_score']
        existing_columns = [col[1] for col in columns]
        
        print("📋 Database Schema:")
        for col in columns:
            print(f"  - {col[1]} ({col[2]})")
        
        missing_columns = [col for col in required_columns if col not in existing_columns]
        if missing_columns:
            print(f"❌ Missing required columns: {missing_columns}")
            return False
        else:
            print("✅ All required columns present")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Schema test failed: {e}")
        return False

def main():
    """Run all database tests."""
    print("🧪 AI Competition Database Tests")
    print("Step 0.3: Database Initialization and Population")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("src").exists():
        print("❌ Please run this script from the ai_competition_crew directory")
        return
    
    tests = [
        ("Database Initialization", test_database_initialization),
        ("Sample Data Population", test_sample_data_population),
        ("Database Operations", test_database_operations),
        ("Database Schema", test_database_schema)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name}...")
        results.append(test_func())
    
    print("\n" + "=" * 60)
    if all(results):
        print("🎉 All database tests passed!")
        print("\n✅ Database is ready for the competition system")
        print("\nNext steps:")
        print("  1. Run: python init_database.py (to initialize with 50 students)")
        print("  2. Run: python test_system.py (to test the full system)")
        print("  3. Run: python src/main.py (to start the competition)")
    else:
        print("❌ Some database tests failed!")
        print("Please check the error messages above and fix any issues.")

if __name__ == "__main__":
    main()
