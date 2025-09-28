"""
Database initialization and population script for Step 0.3.
Creates the students.db file and populates it with 50 sample student records.
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from database import DatabaseManager


def initialize_database():
    """Initialize the database and populate with sample data."""
    print("🗄️  Initializing AI Competition Database...")
    print("=" * 50)
    
    try:
        # Initialize database (this creates the schema)
        print("📋 Creating database schema...")
        db = DatabaseManager()
        print("✅ Database schema created successfully")
        
        # Check if students already exist
        existing_students = db.get_students()
        if existing_students:
            print(f"⚠️  Database already contains {len(existing_students)} students")
            response = input("Do you want to clear existing data and repopulate? (y/N): ")
            if response.lower() == 'y':
                print("🗑️  Clearing existing data...")
                # Drop and recreate tables
                conn = db.db_path
                import sqlite3
                conn_obj = sqlite3.connect(conn)
                cursor = conn_obj.cursor()
                cursor.execute('DROP TABLE IF EXISTS students')
                cursor.execute('DROP TABLE IF EXISTS quizzes')
                cursor.execute('DROP TABLE IF EXISTS quiz_submissions')
                cursor.execute('DROP TABLE IF EXISTS video_submissions')
                cursor.execute('DROP TABLE IF EXISTS competition_phases')
                cursor.execute('DROP TABLE IF EXISTS admin_settings')
                conn_obj.commit()
                conn_obj.close()
                
                # Reinitialize
                db = DatabaseManager()
                print("✅ Database cleared and reinitialized")
            else:
                print("ℹ️  Keeping existing data")
                return
        
        # Populate with sample data
        print("\n👥 Populating database with 50 sample students...")
        num_students = db.populate_sample_data()
        print(f"✅ Successfully added {num_students} sample students")
        
        # Verify the data
        print("\n🔍 Verifying database population...")
        students = db.get_students()
        print(f"📊 Total students in database: {len(students)}")
        
        # Show sample of the data
        print("\n📋 Sample student records:")
        print("-" * 80)
        print(f"{'ID':<3} {'Name':<20} {'Email':<30} {'University':<15} {'Major':<15}")
        print("-" * 80)
        
        for i, student in enumerate(students[:5]):  # Show first 5 students
            print(f"{student['id']:<3} {student['name']:<20} {student['email']:<30} "
                  f"{student['university'][:15]:<15} {student['major'][:15]:<15}")
        
        if len(students) > 5:
            print(f"... and {len(students) - 5} more students")
        
        # Show database schema
        print("\n📋 Database Schema:")
        print("-" * 50)
        print("Table: students")
        print("Columns:")
        print("  - id (INTEGER PRIMARY KEY)")
        print("  - name (TEXT)")
        print("  - email (TEXT UNIQUE)")
        print("  - quiz_score (REAL DEFAULT 0.0)")
        print("  - video_link (TEXT DEFAULT NULL)")
        print("  - video_score (REAL DEFAULT 0.0)")
        print("  - university (TEXT)")
        print("  - major (TEXT)")
        print("  - year (TEXT)")
        print("  - phone (TEXT)")
        print("  - created_at (TIMESTAMP)")
        print("  - status (TEXT DEFAULT 'registered')")
        
        print(f"\n🎉 Database initialization completed successfully!")
        print(f"📁 Database file: {os.path.abspath(db.db_path)}")
        print(f"👥 Total students: {len(students)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Database initialization failed: {str(e)}")
        return False


def show_database_stats():
    """Show current database statistics."""
    try:
        db = DatabaseManager()
        students = db.get_students()
        
        print("\n📊 Database Statistics:")
        print("-" * 30)
        print(f"Total students: {len(students)}")
        
        # Count by university
        universities = {}
        majors = {}
        years = {}
        
        for student in students:
            uni = student.get('university', 'Unknown')
            major = student.get('major', 'Unknown')
            year = student.get('year', 'Unknown')
            
            universities[uni] = universities.get(uni, 0) + 1
            majors[major] = majors.get(major, 0) + 1
            years[year] = years.get(year, 0) + 1
        
        print(f"\n🏫 Top Universities:")
        for uni, count in sorted(universities.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  {uni}: {count} students")
        
        print(f"\n🎓 Top Majors:")
        for major, count in sorted(majors.items(), key=lambda x: x[1], reverse=True)[:5]:
            print(f"  {major}: {count} students")
        
        print(f"\n📚 Year Distribution:")
        for year, count in sorted(years.items()):
            print(f"  {year}: {count} students")
            
    except Exception as e:
        print(f"❌ Error getting database stats: {str(e)}")


def main():
    """Main function to initialize the database."""
    print("🤖 AI Competition Database Initialization")
    print("Step 0.3: Database Initialization and Population")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("src").exists():
        print("❌ Please run this script from the ai_competition_crew directory")
        return
    
    # Initialize database
    success = initialize_database()
    
    if success:
        # Show statistics
        show_database_stats()
        
        print("\n✅ Database initialization completed successfully!")
        print("\nNext steps:")
        print("  1. Run: python test_system.py (to test the system)")
        print("  2. Run: python src/main.py (to start the competition)")
    else:
        print("\n❌ Database initialization failed!")
        print("Please check the error messages above and try again.")


if __name__ == "__main__":
    main()
