#!/usr/bin/env python3
"""
Simple Fix for Quiz Creation Stuck Issue
This script provides a straightforward solution.
"""

import os
import sys
from pathlib import Path

def check_env_file():
    """Check the .env file status."""
    print("Checking .env file...")
    
    env_path = Path('.env')
    if not env_path.exists():
        print("ERROR: .env file not found")
        return False
    
    try:
        with open(env_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if 'OPENAI_API_KEY=your_openai_api_key_here' in content:
            print("ISSUE FOUND: API key is still placeholder")
            return False
        elif 'OPENAI_API_KEY=' in content:
            print("SUCCESS: API key appears to be set")
            return True
        else:
            print("ERROR: OPENAI_API_KEY not found in .env")
            return False
    except Exception as e:
        print(f"ERROR: Cannot read .env file: {e}")
        return False

def provide_manual_fix():
    """Provide manual fix instructions."""
    print("\n" + "="*60)
    print("MANUAL FIX REQUIRED")
    print("="*60)
    
    print("""
The issue is that your .env file has a placeholder API key instead of your real one.

TO FIX THIS:

1. Open the file: ai_competition_crew/.env

2. Find this line:
   OPENAI_API_KEY=your_openai_api_key_here

3. Replace it with your actual API key:
   OPENAI_API_KEY=sk-proj-your-actual-key-here

4. Save the file

5. Test the fix by running:
   python verify_fix.py

YOUR API KEY SHOULD:
- Start with 'sk-proj-'
- Be about 50+ characters long
- Come from: https://platform.openai.com/api-keys

EXAMPLE:
OPENAI_API_KEY=sk-proj-1234567890abcdef1234567890abcdef1234567890abcdef
""")

def create_test_script():
    """Create a test script."""
    test_script = '''#!/usr/bin/env python3
"""Test script to verify the fix"""

import os
from dotenv import load_dotenv

def test_api_key():
    load_dotenv()
    api_key = os.getenv('OPENAI_API_KEY', '')
    
    if not api_key:
        print("ERROR: No API key found")
        return False
    
    if api_key == 'your_openai_api_key_here':
        print("ERROR: API key is still placeholder")
        return False
    
    if not api_key.startswith('sk-proj-'):
        print("WARNING: API key format looks wrong")
        return False
    
    print("SUCCESS: API key looks correct")
    return True

def test_api_call():
    try:
        from openai import OpenAI
        api_key = os.getenv('OPENAI_API_KEY', '')
        client = OpenAI(api_key=api_key)
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Test"}],
            max_tokens=5
        )
        
        print("SUCCESS: API call working!")
        return True
    except Exception as e:
        print(f"ERROR: API call failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing API Configuration")
    print("="*30)
    
    if test_api_key() and test_api_call():
        print("\\nSUCCESS: Everything is working!")
        print("Your system is ready to run competitions.")
    else:
        print("\\nERROR: Configuration needs to be fixed")
        print("Please update your .env file with your actual API key")
'''
    
    with open('test_fix.py', 'w') as f:
        f.write(test_script)
    
    print("Created test_fix.py")

def main():
    """Main function."""
    print("AI COMPETITION QUIZ STUCK - SIMPLE FIX")
    print("="*50)
    
    # Check current status
    if check_env_file():
        print("\nSUCCESS: .env file looks correct")
        print("Run: python test_fix.py")
        return True
    
    # Provide manual fix
    provide_manual_fix()
    
    # Create test script
    create_test_script()
    
    print("\n" + "="*60)
    print("NEXT STEPS:")
    print("1. Update your .env file with your actual API key")
    print("2. Run: python test_fix.py")
    print("3. If successful, try running the competition")
    print("="*60)
    
    return False

if __name__ == "__main__":
    main()
