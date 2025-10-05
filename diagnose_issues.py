#!/usr/bin/env python3
"""
Diagnostic Script for AI Competition System
This script helps identify and fix common issues that cause agents to get stuck.
"""

import os
import sys
import json
import logging
from datetime import datetime
from dotenv import load_dotenv

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger('diagnostic')

class CompetitionDiagnostic:
    """Diagnostic tool for the AI Competition system."""
    
    def __init__(self):
        self.issues = []
        self.fixes = []
        
    def check_environment(self):
        """Check environment configuration."""
        print("🔍 Checking environment configuration...")
        
        # Check .env file
        env_path = os.path.join(os.path.dirname(__file__), '.env')
        if not os.path.exists(env_path):
            self.issues.append("❌ No .env file found")
            self.fixes.append("Run: python fix_environment.py")
            return False
        
        # Load environment
        load_dotenv(env_path)
        
        # Check OpenAI API key
        api_key = os.getenv('OPENAI_API_KEY', '')
        if not api_key or api_key == 'your_openai_api_key_here':
            self.issues.append("❌ OpenAI API key not configured")
            self.fixes.append("Edit .env file and add your OpenAI API key")
            return False
        
        if not api_key.startswith('sk-proj-'):
            self.issues.append("❌ Invalid OpenAI API key format")
            self.fixes.append("Get a valid API key from https://platform.openai.com/api-keys")
            return False
        
        print("✅ Environment configuration OK")
        return True
    
    def check_dependencies(self):
        """Check if all dependencies are installed."""
        print("🔍 Checking dependencies...")
        
        required_packages = [
            'crewai', 'openai', 'langchain', 'fastapi', 
            'uvicorn', 'python-dotenv', 'youtube-transcript-api'
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package.replace('-', '_'))
            except ImportError:
                missing_packages.append(package)
        
        if missing_packages:
            self.issues.append(f"❌ Missing packages: {', '.join(missing_packages)}")
            self.fixes.append("Run: pip install -r requirements.txt")
            return False
        
        print("✅ All dependencies installed")
        return True
    
    def check_database(self):
        """Check database configuration."""
        print("🔍 Checking database...")
        
        db_path = os.path.join(os.path.dirname(__file__), 'students.db')
        if not os.path.exists(db_path):
            self.issues.append("❌ Database file not found")
            self.fixes.append("Run: python init_database.py")
            return False
        
        print("✅ Database exists")
        return True
    
    def check_logs(self):
        """Check recent logs for errors."""
        print("🔍 Checking recent logs...")
        
        logs_dir = os.path.join(os.path.dirname(__file__), 'logs')
        if not os.path.exists(logs_dir):
            print("⚠️  No logs directory found")
            return True
        
        # Get most recent log file
        log_files = [f for f in os.listdir(logs_dir) if f.startswith('competition_')]
        if not log_files:
            print("⚠️  No competition logs found")
            return True
        
        latest_log = sorted(log_files)[-1]
        log_path = os.path.join(logs_dir, latest_log)
        
        try:
            with open(log_path, 'r') as f:
                content = f.read()
                
            # Check for common errors
            if "AuthenticationError" in content:
                self.issues.append("❌ API authentication errors in logs")
                self.fixes.append("Fix OpenAI API key in .env file")
            
            if "timeout" in content.lower():
                self.issues.append("❌ Timeout errors detected")
                self.fixes.append("Consider using robust_competition_runner.py")
            
            if "ERROR" in content:
                error_count = content.count("ERROR")
                self.issues.append(f"❌ {error_count} errors found in latest log")
                self.fixes.append("Check logs for specific error details")
        
        except Exception as e:
            print(f"⚠️  Could not read log file: {e}")
        
        print("✅ Log analysis complete")
        return True
    
    def suggest_optimizations(self):
        """Suggest performance optimizations."""
        print("🔍 Analyzing system for optimizations...")
        
        suggestions = []
        
        # Check for complex task descriptions
        tasks_file = os.path.join(os.path.dirname(__file__), 'src', 'tasks.py')
        if os.path.exists(tasks_file):
            with open(tasks_file, 'r') as f:
                content = f.read()
                
            if len(content) > 10000:  # Large task file
                suggestions.append("📝 Consider simplifying task descriptions")
            
            if "async_execution=False" in content:
                suggestions.append("⚡ Consider enabling async execution for better performance")
        
        # Check agent configuration
        agents_file = os.path.join(os.path.dirname(__file__), 'src', 'agents.py')
        if os.path.exists(agents_file):
            with open(agents_file, 'r') as f:
                content = f.read()
                
            agent_count = content.count("Agent(")
            if agent_count > 5:
                suggestions.append(f"🤖 Consider reducing agent count (currently {agent_count})")
        
        if suggestions:
            print("💡 Optimization suggestions:")
            for suggestion in suggestions:
                print(f"   {suggestion}")
        
        return suggestions
    
    def run_full_diagnostic(self):
        """Run complete diagnostic."""
        print("🚀 AI Competition System Diagnostic")
        print("=" * 50)
        
        checks = [
            self.check_environment,
            self.check_dependencies,
            self.check_database,
            self.check_logs,
            self.suggest_optimizations
        ]
        
        for check in checks:
            try:
                check()
            except Exception as e:
                self.issues.append(f"❌ Diagnostic error in {check.__name__}: {e}")
        
        # Print results
        print("\n" + "=" * 50)
        print("📊 DIAGNOSTIC RESULTS")
        print("=" * 50)
        
        if self.issues:
            print("🚨 ISSUES FOUND:")
            for issue in self.issues:
                print(f"   {issue}")
            
            print("\n🔧 SUGGESTED FIXES:")
            for fix in self.fixes:
                print(f"   {fix}")
        else:
            print("✅ No major issues found!")
        
        return len(self.issues) == 0

def main():
    """Main diagnostic function."""
    diagnostic = CompetitionDiagnostic()
    success = diagnostic.run_full_diagnostic()
    
    if not success:
        print("\n🚨 System needs attention before running competitions")
        sys.exit(1)
    else:
        print("\n✅ System is ready for competitions!")

if __name__ == "__main__":
    main()
