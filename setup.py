#!/usr/bin/env python3
"""
Setup script for PostgreSQL Python Application
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    try:
        print("Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def create_env_file():
    """Create .env file from template if it doesn't exist"""
    if not os.path.exists('.env'):
        if os.path.exists('env.example'):
            try:
                with open('env.example', 'r') as src:
                    content = src.read()
                with open('.env', 'w') as dst:
                    dst.write(content)
                print("✅ Created .env file from template")
                print("⚠️  Please update .env with your actual database credentials")
                return True
            except Exception as e:
                print(f"❌ Error creating .env file: {e}")
                return False
        else:
            print("❌ env.example file not found")
            return False
    else:
        print("ℹ️  .env file already exists")
        return True

def main():
    """Main setup function"""
    print("🚀 Setting up PostgreSQL Python Application...")
    
    # Install dependencies
    if not install_requirements():
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        sys.exit(1)
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Update .env file with your PostgreSQL database credentials")
    print("2. Run: python main.py")
    print("\nFor more information, see README.md")

if __name__ == "__main__":
    main()
