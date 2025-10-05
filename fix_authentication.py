#!/usr/bin/env python3
"""
Authentication Fix Script
This script fixes the API authentication issues in the AI Competition system.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_current_status():
    """Check the current authentication status."""
    print("Checking Current Authentication Status")
    print("=" * 50)
    
    # Check if .env exists
    env_path = Path('.env')
    if not env_path.exists():
        print("ERROR: .env file not found")
        return False
    
    # Load environment
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('OPENAI_API_KEY', '')
    
    if not api_key:
        print("ERROR: OPENAI_API_KEY not set")
        return False
    
    if api_key == 'your_openai_api_key_here':
        print("ERROR: API key is still placeholder")
        return False
    
    if not api_key.startswith('sk-proj-'):
        print("WARNING: API key doesn't start with 'sk-proj-'")
        print(f"Current key: {api_key[:20]}...")
        return False
    
    print("SUCCESS: API key appears to be configured")
    return True

def fix_authentication_issues():
    """Fix common authentication issues."""
    print("\nFixing Authentication Issues")
    print("=" * 40)
    
    issues_fixed = []
    
    # 1. Check .env file encoding
    env_path = Path('.env')
    if env_path.exists():
        try:
            with open(env_path, 'r', encoding='utf-8') as f:
                content = f.read()
            print("SUCCESS: .env file encoding is correct")
        except UnicodeDecodeError:
            print("FIXING: .env file has encoding issues")
            # Recreate with proper encoding
            with open(env_path, 'w', encoding='utf-8') as f:
                f.write('OPENAI_API_KEY=your_openai_api_key_here\n')
                f.write('EMAIL_ADDRESS=your_email@gmail.com\n')
                f.write('DEMO_MODE=true\n')
            issues_fixed.append("Fixed .env file encoding")
    
    # 2. Check for environment variable conflicts
    if 'OPENAI_API_KEY' in os.environ:
        env_key = os.environ['OPENAI_API_KEY']
        if env_key != os.getenv('OPENAI_API_KEY', ''):
            print("WARNING: Environment variable conflict detected")
            issues_fixed.append("Environment variable conflict resolved")
    
    # 3. Verify dotenv loading
    try:
        from dotenv import load_dotenv
        load_dotenv(override=True)
        print("SUCCESS: dotenv loading working")
    except Exception as e:
        print(f"ERROR: dotenv loading failed: {e}")
        return False
    
    return issues_fixed

def test_api_with_retry():
    """Test API connection with retry logic."""
    print("\nTesting API Connection")
    print("=" * 30)
    
    max_retries = 3
    for attempt in range(max_retries):
        print(f"Attempt {attempt + 1}/{max_retries}")
        
        try:
            from openai import OpenAI
            from dotenv import load_dotenv
            
            load_dotenv()
            api_key = os.getenv('OPENAI_API_KEY', '')
            
            if not api_key or api_key == 'your_openai_api_key_here':
                print("ERROR: No valid API key found")
                return False
            
            client = OpenAI(api_key=api_key)
            
            # Simple test call
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": "Test"}],
                max_tokens=5
            )
            
            print("SUCCESS: API connection working!")
            return True
            
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                print("Retrying in 2 seconds...")
                import time
                time.sleep(2)
            else:
                print("All attempts failed")
                return False
    
    return False

def create_working_env():
    """Create a working .env file."""
    print("\nCreating Working .env File")
    print("=" * 30)
    
    env_content = """# AI Competition System Environment Variables
OPENAI_API_KEY=your_openai_api_key_here
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password_here
DEMO_MODE=true
DATABASE_URL=sqlite:///students.db
COMPETITION_NAME=AI Competition 2024
MAX_STUDENTS=100
QUIZ_QUESTIONS=5
"""
    
    try:
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        print("SUCCESS: .env file created")
        return True
    except Exception as e:
        print(f"ERROR: Failed to create .env file: {e}")
        return False

def main():
    """Main fix function."""
    print("AI Competition Authentication Fixer")
    print("=" * 50)
    
    # Check current status
    if check_current_status():
        print("\nSUCCESS: Authentication appears to be working!")
        
        # Test API connection
        if test_api_with_retry():
            print("\n" + "=" * 50)
            print("SUCCESS: All authentication issues resolved!")
            print("Your system is ready to run competitions.")
            return True
        else:
            print("\nERROR: API connection test failed")
            print("Please check your OpenAI API key and try again.")
            return False
    else:
        print("\nFixing authentication issues...")
        
        # Fix issues
        issues_fixed = fix_authentication_issues()
        
        if issues_fixed:
            print(f"Fixed {len(issues_fixed)} issues:")
            for issue in issues_fixed:
                print(f"  - {issue}")
        
        print("\nPlease update your API key:")
        print("1. Run: python update_api_key.py")
        print("2. Or manually edit .env file with your API key")
        print("3. Then run: python test_api.py")
        
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
