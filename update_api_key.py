#!/usr/bin/env python3
"""
Update API Key Script
This script helps you update the OpenAI API key in the .env file.
"""

import os
import sys

def update_api_key():
    """Update the OpenAI API key in the .env file."""
    
    print("OpenAI API Key Updater")
    print("=" * 40)
    
    # Get the API key from user
    print("Please enter your OpenAI API key:")
    print("(Your key should start with 'sk-proj-')")
    api_key = input("API Key: ").strip()
    
    if not api_key:
        print("ERROR: No API key provided")
        return False
    
    if not api_key.startswith('sk-proj-'):
        print("WARNING: API key doesn't start with 'sk-proj-'")
        print("Are you sure this is correct? (y/n)")
        confirm = input().strip().lower()
        if confirm != 'y':
            print("Cancelled")
            return False
    
    # Read current .env file
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    
    if not os.path.exists(env_path):
        print("ERROR: .env file not found")
        return False
    
    # Read and update the file
    try:
        with open(env_path, 'r') as f:
            lines = f.readlines()
        
        # Update the OPENAI_API_KEY line
        updated = False
        for i, line in enumerate(lines):
            if line.startswith('OPENAI_API_KEY='):
                lines[i] = f'OPENAI_API_KEY={api_key}\n'
                updated = True
                break
        
        if not updated:
            # Add the key if not found
            lines.append(f'OPENAI_API_KEY={api_key}\n')
        
        # Write back to file
        with open(env_path, 'w') as f:
            f.writelines(lines)
        
        print("SUCCESS: API key updated in .env file")
        
        # Test the configuration
        print("\nTesting configuration...")
        from dotenv import load_dotenv
        load_dotenv(env_path)
        
        test_key = os.getenv('OPENAI_API_KEY', '')
        if test_key == api_key:
            print("SUCCESS: Configuration verified")
            return True
        else:
            print("ERROR: Configuration verification failed")
            return False
            
    except Exception as e:
        print(f"ERROR: Failed to update .env file: {e}")
        return False

def test_api_connection():
    """Test the API connection with the current key."""
    print("\nTesting API connection...")
    
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        api_key = os.getenv('OPENAI_API_KEY', '')
        if not api_key or api_key == 'your_openai_api_key_here':
            print("ERROR: No valid API key found")
            return False
        
        # Test with a simple OpenAI call
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        
        # Make a simple test call
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=5
        )
        
        print("SUCCESS: API connection working!")
        print(f"Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"ERROR: API connection failed: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test_api_connection()
    else:
        if update_api_key():
            print("\nAPI key updated successfully!")
            print("You can now run the competition system.")
        else:
            print("\nFailed to update API key. Please try again.")
