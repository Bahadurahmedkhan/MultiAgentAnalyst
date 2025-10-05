#!/usr/bin/env python3
"""
Quick Start Script for AI Competition Backend Server
This script helps you start the backend server with proper error handling.
"""

import os
import sys
from dotenv import load_dotenv

def check_environment():
    """Check if the environment is properly configured."""
    print("🔍 Checking environment setup...")
    
    # Load environment variables
    load_dotenv()
    
    # Check OpenAI API key
    api_key = os.getenv('OPENAI_API_KEY', '')
    if not api_key or api_key == 'your_openai_api_key_here' or api_key == 'sk-proj-placeholder-replace-with-your-actual-key':
        print("❌ ERROR: OpenAI API key not configured!")
        print("   Please edit the .env file and add your OpenAI API key.")
        print("   Get your key from: https://platform.openai.com/api-keys")
        return False
    
    if not api_key.startswith('sk-proj-'):
        print("❌ ERROR: Invalid OpenAI API key format!")
        print("   Your key should start with 'sk-proj-'")
        return False
    
    print("✅ OpenAI API key configured")
    
    # Check email configuration (optional)
    email = os.getenv('EMAIL_ADDRESS', '')
    if not email or email == 'your_email@gmail.com':
        print("⚠️  WARNING: Email not configured (optional)")
        print("   Student notifications won't work without email setup")
    else:
        print("✅ Email configured")
    
    return True

def start_server():
    """Start the FastAPI server."""
    print("\n🚀 Starting AI Competition Backend Server...")
    print("=" * 50)
    
    try:
        # Import and run the server
        from api_server import app
        import uvicorn
        
        print("✅ Server starting on http://localhost:8000")
        print("📚 API Documentation: http://localhost:8000/docs")
        print("🔗 Health Check: http://localhost:8000")
        print("\n💡 Keep this terminal open while using the portal!")
        print("=" * 50)
        
        uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
        
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("   Make sure all dependencies are installed:")
        print("   pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Server Error: {e}")
        return False

def main():
    """Main function to start the server."""
    print("🤖 AI Competition Backend Server")
    print("=" * 50)
    
    # Check environment
    if not check_environment():
        print("\n❌ Setup incomplete. Please fix the issues above.")
        print("\n📖 For detailed setup instructions, see: BACKEND_SETUP_GUIDE.md")
        return False
    
    # Start server
    print("\n🎉 Environment looks good!")
    start_server()

if __name__ == "__main__":
    main()
