#!/usr/bin/env python3
"""
Verification Script
This script verifies that the authentication fix worked.
"""

import os
import sys
from dotenv import load_dotenv

def verify_api_key():
    """Verify the API key is properly set."""
    print("Verifying API Key Configuration")
    print("=" * 40)
    
    # Load environment
    load_dotenv()
    
    api_key = os.getenv('OPENAI_API_KEY', '')
    
    if not api_key:
        print("ERROR: OPENAI_API_KEY not found")
        return False
    
    if api_key == 'your_openai_api_key_here':
        print("ERROR: API key is still placeholder")
        print("Please update your .env file with your actual API key")
        return False
    
    if not api_key.startswith('sk-proj-'):
        print("WARNING: API key doesn't start with 'sk-proj-'")
        print(f"Current key: {api_key[:20]}...")
        return False
    
    print(f"SUCCESS: API key found: {api_key[:20]}...")
    return True

def test_api_call():
    """Test a simple API call."""
    print("\nTesting API Call")
    print("=" * 20)
    
    try:
        from openai import OpenAI
        
        api_key = os.getenv('OPENAI_API_KEY', '')
        client = OpenAI(api_key=api_key)
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Say 'test successful'"}],
            max_tokens=10
        )
        
        result = response.choices[0].message.content.strip()
        print(f"API Response: {result}")
        
        if "successful" in result.lower():
            print("SUCCESS: API call working!")
            return True
        else:
            print("WARNING: Unexpected response")
            return False
            
    except Exception as e:
        print(f"ERROR: API call failed: {e}")
        return False

def test_crewai_import():
    """Test CrewAI imports."""
    print("\nTesting CrewAI Import")
    print("=" * 25)
    
    try:
        from crewai import Agent, Task, Crew
        from langchain_openai import ChatOpenAI
        
        print("SUCCESS: CrewAI imports working")
        
        # Test creating components
        llm = ChatOpenAI(model='gpt-3.5-turbo', temperature=0.1)
        agent = Agent(
            role='Test Agent',
            goal='Test goal',
            backstory='Test backstory',
            llm=llm,
            verbose=False
        )
        
        print("SUCCESS: Agent creation working")
        return True
        
    except Exception as e:
        print(f"ERROR: CrewAI import failed: {e}")
        return False

def main():
    """Main verification function."""
    print("AI Competition System - Fix Verification")
    print("=" * 50)
    
    # Check API key
    if not verify_api_key():
        print("\n" + "=" * 50)
        print("FAILED: API key not properly configured")
        print("Please update your .env file with your actual API key")
        return False
    
    # Test API call
    if not test_api_call():
        print("\n" + "=" * 50)
        print("FAILED: API call not working")
        print("Please check your API key and OpenAI account")
        return False
    
    # Test CrewAI
    if not test_crewai_import():
        print("\n" + "=" * 50)
        print("FAILED: CrewAI not working")
        print("Please check your CrewAI installation")
        return False
    
    print("\n" + "=" * 50)
    print("SUCCESS: All tests passed!")
    print("Your system is ready to run competitions.")
    print("\nNext steps:")
    print("1. Try running: python src/main.py")
    print("2. Or use the optimized version: python robust_competition_runner.py")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
