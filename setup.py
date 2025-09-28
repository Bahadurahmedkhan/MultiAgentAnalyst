"""
Setup script for the AI Competition System.
Helps users configure the system and run initial tests.
"""

import os
import sys
from pathlib import Path

def create_env_file():
    """Create .env file from template if it doesn't exist."""
    env_path = Path(".env")
    example_path = Path("env_example.txt")
    
    if not env_path.exists() and example_path.exists():
        print("📝 Creating .env file from template...")
        with open(example_path, 'r') as f:
            content = f.read()
        
        with open(env_path, 'w') as f:
            f.write(content)
        
        print("✅ .env file created. Please edit it with your actual values.")
        return True
    elif env_path.exists():
        print("✅ .env file already exists.")
        return True
    else:
        print("❌ Could not find env_example.txt")
        return False

def check_dependencies():
    """Check if required dependencies are installed."""
    try:
        import crewai
        import openai
        import youtube_transcript_api
        print("✅ All required dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def setup_database():
    """Initialize the database."""
    try:
        sys.path.append(str(Path(__file__).parent / "src"))
        from database import db
        
        # Test database connection
        students = db.get_students()
        print(f"✅ Database initialized successfully")
        return True
    except Exception as e:
        print(f"❌ Database setup error: {e}")
        return False

def main():
    """Main setup function."""
    print("🚀 AI Competition System Setup")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not Path("src").exists():
        print("❌ Please run this script from the ai_competition_crew directory")
        return
    
    steps = [
        ("Environment file", create_env_file),
        ("Dependencies", check_dependencies),
        ("Database", setup_database)
    ]
    
    results = []
    for step_name, step_func in steps:
        print(f"\n🔧 Setting up {step_name}...")
        results.append(step_func())
    
    print("\n" + "=" * 40)
    if all(results):
        print("🎉 Setup completed successfully!")
        print("\nNext steps:")
        print("  1. Edit .env file with your API keys and email settings")
        print("  2. Run: python test_system.py")
        print("  3. Run: python src/main.py")
    else:
        print("❌ Setup incomplete. Please fix the issues above.")

if __name__ == "__main__":
    main()
