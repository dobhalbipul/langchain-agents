#!/usr/bin/env python3
"""
Quick setup script for SQL Agent project.
Initializes the database and starts Jupyter notebook.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_env_file():
    """Check if .env file exists and has required variables."""
    env_file = Path('.env')
    if not env_file.exists():
        print("❌ .env file not found!")
        print("📝 Please create .env file with your Google API key:")
        print("   cp .env.template .env")
        print("   # Then edit .env and add your GOOGLE_API_KEY")
        return False
    
    with open(env_file) as f:
        content = f.read()
        if 'your_google_api_key_here' in content or 'GOOGLE_API_KEY=' not in content:
            print("❌ Please set your GOOGLE_API_KEY in .env file")
            return False
    
    print("✅ Environment file configured")
    return True

def install_dependencies():
    """Install required Python packages."""
    print("📦 Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True, capture_output=True)
        print("✅ Dependencies installed")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def setup_database():
    """Initialize the sample database."""
    print("🗄️ Setting up database...")
    try:
        subprocess.run([sys.executable, "setup_database.py"], check=True)
        print("✅ Database initialized")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to setup database")
        return False

def start_jupyter():
    """Start Jupyter notebook."""
    print("🚀 Starting Jupyter notebook...")
    try:
        subprocess.run([sys.executable, "-m", "jupyter", "notebook", "notebook/"], check=True)
    except subprocess.CalledProcessError:
        print("❌ Failed to start Jupyter")
    except KeyboardInterrupt:
        print("\n👋 Jupyter stopped")

def main():
    """Main setup and startup routine."""
    print("🤖 SQL Agent Setup & Startup")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not Path('config.py').exists():
        print("❌ Please run this script from the SqlAgent directory")
        sys.exit(1)
    
    # Run setup steps
    if not check_env_file():
        sys.exit(1)
    
    if not install_dependencies():
        sys.exit(1)
    
    if not setup_database():
        sys.exit(1)
    
    print("\n🎉 Setup complete! Starting Jupyter...")
    print("📓 Open one of these notebooks:")
    print("   • sql_agent_simple.ipynb - For natural language answers")
    print("   • sql_agent_dataframe.ipynb - For structured data analysis")
    print("\n")
    
    start_jupyter()

if __name__ == "__main__":
    main()
