#!/usr/bin/env python3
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
        print("\nSUCCESS: Everything is working!")
        print("Your system is ready to run competitions.")
    else:
        print("\nERROR: Configuration needs to be fixed")
        print("Please update your .env file with your actual API key")
