"""
Environment setup script for the AI Competition System.
Creates a .env file with default values for testing.
"""

import os

def create_env_file():
    """Create .env file with default values."""
    env_content = """# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Email Configuration (for student outreach)
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password_here
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Competition Settings
DEMO_MODE=true
COMPETITION_NAME=AI Competition 2024

# Database Configuration
DATABASE_PATH=students.db
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ .env file created with default values")
    print("⚠️  Please update the .env file with your actual API keys and email credentials")

if __name__ == "__main__":
    create_env_file()
