#!/usr/bin/env python3
"""
Environment Fix Script for AI Competition System
This script helps you set up the proper environment configuration.
"""

import os
import sys

def create_env_file():
    """Create a proper .env file with instructions."""
    env_content = """# AI Competition System Environment Variables
# Replace with your actual OpenAI API key

# OpenAI API Configuration (REQUIRED)
OPENAI_API_KEY=your_openai_api_key_here

# Email Configuration (Optional - for student notifications)
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password_here

# System Configuration
DEMO_MODE=true
DATABASE_URL=sqlite:///students.db
COMPETITION_NAME=AI Competition 2024
MAX_STUDENTS=100
QUIZ_QUESTIONS=5
"""
    
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    
    if os.path.exists(env_path):
        print("WARNING: .env file already exists. Backing up to .env.backup")
        os.rename(env_path, env_path + '.backup')
    
    with open(env_path, 'w') as f:
        f.write(env_content)
    
    print("SUCCESS: Created .env file")
    print("\nNEXT STEPS:")
    print("1. Get your OpenAI API key from: https://platform.openai.com/api-keys")
    print("2. Edit the .env file and replace 'your_openai_api_key_here' with your actual key")
    print("3. Your key should start with 'sk-proj-'")
    print("4. Save the file and try running the competition again")

def check_current_setup():
    """Check the current environment setup."""
    print("Checking current environment setup...")
    
    # Check if .env exists
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    if not os.path.exists(env_path):
        print("ERROR: No .env file found")
        return False
    
    # Load and check the .env file
    from dotenv import load_dotenv
    load_dotenv(env_path)
    
    api_key = os.getenv('OPENAI_API_KEY', '')
    if not api_key or api_key == 'your_openai_api_key_here':
        print("ERROR: OpenAI API key not configured properly")
        print("   Current value:", api_key[:20] + "..." if len(api_key) > 20 else api_key)
        return False
    
    if not api_key.startswith('sk-proj-'):
        print("ERROR: Invalid OpenAI API key format")
        print("   Your key should start with 'sk-proj-'")
        return False
    
    print("SUCCESS: Environment configuration looks good!")
    return True

if __name__ == "__main__":
    print("AI Competition Environment Fixer")
    print("=" * 50)
    
    if len(sys.argv) > 1 and sys.argv[1] == "check":
        if check_current_setup():
            print("\nSUCCESS: Environment is properly configured!")
        else:
            print("\nERROR: Environment needs to be fixed")
            print("Run: python fix_environment.py")
    else:
        create_env_file()
        print("\nPlease edit the .env file with your actual API key")
        print("Then run: python fix_environment.py check")
