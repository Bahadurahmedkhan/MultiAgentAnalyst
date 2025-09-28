"""
Test script for the AI Competition System.
Verifies that all components are properly configured.
"""

import os
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

def test_imports():
    """Test that all modules can be imported."""
    try:
        from database import DatabaseManager
        from agents import get_all_agents
        from tasks import get_competition_tasks
        from tools import database_tool, email_tool, youtube_tool
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_database():
    """Test database initialization."""
    try:
        from database import db
        # Test database connection
        students = db.get_students()
        print(f"✅ Database connection successful (found {len(students)} students)")
        return True
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def test_agents():
    """Test agent creation."""
    try:
        from agents import get_all_agents
        agents = get_all_agents()
        print(f"✅ Created {len(agents)} agents successfully")
        return True
    except Exception as e:
        print(f"❌ Agent creation error: {e}")
        return False

def test_tasks():
    """Test task creation."""
    try:
        from tasks import get_competition_tasks
        tasks = get_competition_tasks()
        print(f"✅ Created {len(tasks)} tasks successfully")
        return True
    except Exception as e:
        print(f"❌ Task creation error: {e}")
        return False

def test_environment():
    """Test environment configuration."""
    required_vars = ['OPENAI_API_KEY']
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    
    if missing_vars:
        print(f"⚠️  Missing environment variables: {', '.join(missing_vars)}")
        print("   Set these in your .env file or environment")
        return False
    else:
        print("✅ Environment variables configured")
        return True

def main():
    """Run all tests."""
    print("🧪 Testing AI Competition System...")
    print("=" * 40)
    
    tests = [
        ("Environment", test_environment),
        ("Imports", test_imports),
        ("Database", test_database),
        ("Agents", test_agents),
        ("Tasks", test_tasks)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🔍 Testing {test_name}...")
        results.append(test_func())
    
    print("\n" + "=" * 40)
    if all(results):
        print("🎉 All tests passed! System is ready to run.")
        print("\nTo start the competition:")
        print("  python src/main.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\nMake sure to:")
        print("  1. Install dependencies: pip install -r requirements.txt")
        print("  2. Set up environment variables in .env file")
        print("  3. Check that all files are in the correct locations")

if __name__ == "__main__":
    main()
