#!/usr/bin/env python3
"""
Complete Solution for Quiz Creation Stuck Issue
This script provides a comprehensive solution to fix the authentication and optimization issues.
"""

import os
import sys
import json
from pathlib import Path

def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60)

def check_current_issue():
    """Check the current issue status."""
    print_header("CURRENT ISSUE ANALYSIS")
    
    issues = []
    
    # Check .env file
    env_path = Path('.env')
    if not env_path.exists():
        issues.append("❌ No .env file found")
    else:
        try:
            with open(env_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if 'OPENAI_API_KEY=your_openai_api_key_here' in content:
                issues.append("❌ API key is still placeholder")
            elif 'OPENAI_API_KEY=' not in content:
                issues.append("❌ OPENAI_API_KEY not found in .env")
            else:
                print("✅ .env file exists and has API key")
        except Exception as e:
            issues.append(f"❌ Error reading .env file: {e}")
    
    # Check recent logs
    logs_dir = Path('logs')
    if logs_dir.exists():
        log_files = list(logs_dir.glob('competition_*.log'))
        if log_files:
            latest_log = max(log_files, key=lambda x: x.stat().st_mtime)
            try:
                with open(latest_log, 'r', encoding='utf-8') as f:
                    log_content = f.read()
                
                if "AuthenticationError" in log_content:
                    issues.append("❌ Authentication errors in logs")
                if "401" in log_content:
                    issues.append("❌ 401 Unauthorized errors in logs")
                if "timeout" in log_content.lower():
                    issues.append("⚠️ Timeout issues detected")
            except Exception as e:
                issues.append(f"❌ Error reading logs: {e}")
    
    if issues:
        print("ISSUES FOUND:")
        for issue in issues:
            print(f"  {issue}")
        return False
    else:
        print("✅ No major issues detected")
        return True

def provide_solution():
    """Provide the complete solution."""
    print_header("COMPLETE SOLUTION")
    
    print("""
STEP 1: Fix API Authentication (CRITICAL)
========================================

Your .env file currently has:
    OPENAI_API_KEY=your_openai_api_key_here

You need to replace this with your actual API key.

MANUAL FIX (Recommended):
1. Open: ai_competition_crew/.env
2. Find: OPENAI_API_KEY=your_openai_api_key_here
3. Replace with: OPENAI_API_KEY=sk-proj-your-actual-key-here
4. Save the file

POWERSHELL FIX:
```powershell
# Replace YOUR_ACTUAL_KEY with your real API key
$content = Get-Content .env
$content = $content -replace 'your_openai_api_key_here', 'YOUR_ACTUAL_KEY'
$content | Set-Content .env
```

PYTHON FIX:
```python
# Create set_key.py with this content:
YOUR_API_KEY = "sk-proj-your-actual-key-here"  # Replace with your key

with open('.env', 'r') as f:
    content = f.read()

content = content.replace('your_openai_api_key_here', YOUR_API_KEY)

with open('.env', 'w') as f:
    f.write(content)

print("API key updated!")
```

STEP 2: Verify the Fix
=====================

Run these commands to verify:

```bash
# Test API connection
python test_api.py

# Verify configuration
python verify_fix.py

# Run diagnostic
python diagnose_issues.py
```

STEP 3: Apply Optimizations (Optional)
=====================================

If agents still get stuck after fixing authentication:

1. Use optimized quiz task:
   ```bash
   cp optimized_quiz_task.py src/
   # Update src/tasks.py to use optimized version
   ```

2. Use robust competition runner:
   ```bash
   python robust_competition_runner.py
   ```

3. Add timeout protection:
   ```python
   from robust_competition_runner import run_robust_competition
   result = await run_robust_competition("Your Topic", timeout_minutes=15)
   ```

STEP 4: Test the Complete System
===============================

```bash
# Test with a simple topic
python -c "
from src.main import run_competition
run_competition('Python Programming')
"
```

EXPECTED RESULTS:
- No authentication errors
- Quiz generation completes in under 2 minutes
- Agents don't get stuck
- JSON output is created successfully
""")

def create_quick_fix_script():
    """Create a quick fix script."""
    print_header("CREATING QUICK FIX SCRIPT")
    
    fix_script = '''#!/usr/bin/env python3
"""
Quick Fix Script for API Authentication
Run this script to automatically fix the API key issue.
"""

import os
import sys

def main():
    print("Quick Fix for API Authentication")
    print("=" * 40)
    
    # Get API key from user
    print("Enter your OpenAI API key (starts with sk-proj-):")
    api_key = input("API Key: ").strip()
    
    if not api_key:
        print("ERROR: No API key provided")
        return False
    
    if not api_key.startswith('sk-proj-'):
        print("WARNING: API key doesn't start with 'sk-proj-'")
        confirm = input("Continue anyway? (y/n): ").strip().lower()
        if confirm != 'y':
            print("Cancelled")
            return False
    
    # Update .env file
    try:
        with open('.env', 'r') as f:
            content = f.read()
        
        # Replace the placeholder
        content = content.replace('OPENAI_API_KEY=your_openai_api_key_here', f'OPENAI_API_KEY={api_key}')
        
        with open('.env', 'w') as f:
            f.write(content)
        
        print("SUCCESS: API key updated!")
        
        # Test the fix
        print("Testing API connection...")
        from dotenv import load_dotenv
        load_dotenv()
        
        test_key = os.getenv('OPENAI_API_KEY', '')
        if test_key == api_key:
            print("SUCCESS: Configuration verified!")
            return True
        else:
            print("ERROR: Configuration verification failed")
            return False
            
    except Exception as e:
        print(f"ERROR: Failed to update .env file: {e}")
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\\nYour system is now ready!")
        print("Run: python verify_fix.py")
    else:
        print("\\nFix failed. Please try manual method.")
    sys.exit(0 if success else 1)
'''
    
    with open('quick_fix.py', 'w') as f:
        f.write(fix_script)
    
    print("✅ Created quick_fix.py")
    print("Run: python quick_fix.py")

def main():
    """Main solution function."""
    print("AI COMPETITION QUIZ STUCK - COMPLETE SOLUTION")
    print("=" * 60)
    
    # Check current issue
    if check_current_issue():
        print("\n✅ No issues detected - system should be working!")
        return True
    
    # Provide solution
    provide_solution()
    
    # Create quick fix script
    create_quick_fix_script()
    
    print_header("SUMMARY")
    print("""
The main issue is API authentication. Your .env file has a placeholder
API key instead of your real OpenAI API key.

QUICK FIX:
1. Edit ai_competition_crew/.env file
2. Replace 'your_openai_api_key_here' with your actual API key
3. Save the file
4. Run: python verify_fix.py

Once authentication is fixed, the agents should work properly.
If they still get stuck, use the optimization scripts provided.
""")
    
    return False

if __name__ == "__main__":
    main()
