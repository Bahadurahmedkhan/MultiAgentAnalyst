#!/usr/bin/env python3
"""
Test API Connection Script
This script tests the OpenAI API connection to verify the key works.
"""

import os
import sys
from dotenv import load_dotenv

def test_openai_connection():
    """Test OpenAI API connection."""
    print("Testing OpenAI API Connection")
    print("=" * 40)
    
    # Load environment
    load_dotenv()
    
    # Get API key
    api_key = os.getenv('OPENAI_API_KEY', '')
    
    if not api_key:
        print("ERROR: OPENAI_API_KEY not found in environment")
        return False
    
    if api_key == 'your_openai_api_key_here':
        print("ERROR: API key is still set to placeholder value")
        print("Please run: python update_api_key.py")
        return False
    
    print(f"API Key found: {api_key[:20]}...")
    
    try:
        # Test with OpenAI client
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        
        print("Making test API call...")
        
        # Simple test call
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Say 'API test successful' and nothing else."}
            ],
            max_tokens=10,
            temperature=0
        )
        
        result = response.choices[0].message.content.strip()
        print(f"API Response: {result}")
        
        if "successful" in result.lower():
            print("SUCCESS: OpenAI API connection working!")
            return True
        else:
            print("WARNING: Unexpected API response")
            return False
            
    except Exception as e:
        print(f"ERROR: API call failed: {e}")
        
        # Check for specific error types
        if "401" in str(e) or "unauthorized" in str(e).lower():
            print("This looks like an authentication error.")
            print("Please check your API key is correct.")
        elif "rate" in str(e).lower():
            print("This looks like a rate limit error.")
            print("Please wait a moment and try again.")
        elif "quota" in str(e).lower():
            print("This looks like a quota/billing error.")
            print("Please check your OpenAI account billing.")
        
        return False

def test_crewai_import():
    """Test if CrewAI can be imported with the API key."""
    print("\nTesting CrewAI Import")
    print("=" * 20)
    
    try:
        from crewai import Agent
        from langchain_openai import ChatOpenAI
        
        print("SUCCESS: CrewAI imports working")
        
        # Test creating an agent with the API key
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

if __name__ == "__main__":
    print("AI Competition System - API Test")
    print("=" * 50)
    
    # Test API connection
    api_ok = test_openai_connection()
    
    if api_ok:
        # Test CrewAI
        crewai_ok = test_crewai_import()
        
        if crewai_ok:
            print("\n" + "=" * 50)
            print("SUCCESS: All tests passed!")
            print("Your system is ready to run competitions.")
        else:
            print("\n" + "=" * 50)
            print("ERROR: CrewAI test failed")
            print("Please check your CrewAI installation.")
    else:
        print("\n" + "=" * 50)
        print("ERROR: API connection failed")
        print("Please check your OpenAI API key.")
