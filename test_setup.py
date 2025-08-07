#!/usr/bin/env python3
"""
Simple test script to verify the meeting prep agent setup.
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test that all required modules can be imported."""
    print("🧪 Testing imports...")
    
    try:
        from agents import MeetingPreparationAgents
        print("✅ agents.py imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import agents: {e}")
        return False
    
    try:
        from tasks import MeetingPreparationTasks
        print("✅ tasks.py imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import tasks: {e}")
        return False
    
    try:
        from tools.search_tools import SearchTools
        print("✅ search_tools imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import search_tools: {e}")
        return False
    
    return True

def test_environment():
    """Test environment setup."""
    print("\n🔧 Testing environment...")
    
    # Check for .env.example
    if Path(".env.example").exists():
        print("✅ .env.example file found")
    else:
        print("❌ .env.example file missing")
        return False
    
    # Check for required files
    required_files = [
        "main.py",
        "agents.py", 
        "tasks.py",
        "requirements.txt",
        "README.md",
        "tools/search_tools.py"
    ]
    
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✅ {file_path} found")
        else:
            print(f"❌ {file_path} missing")
            return False
    
    return True

def test_dependencies():
    """Test that required dependencies are available."""
    print("\n📦 Testing dependencies...")
    
    required_packages = [
        "crewai",
        "langchain", 
        "requests",
        "python-dotenv"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == "python-dotenv":
                import dotenv
            else:
                __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} (missing)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("💡 Install with: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies available!")
        return True

def main():
    """Main test function."""
    print("🚀 Meeting Prep AI Agent - Setup Test")
    print("=" * 40)
    
    tests = [
        ("Environment", test_environment),
        ("Imports", test_imports),
        ("Dependencies", test_dependencies)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🧪 Running {test_name} test...")
        if test_func():
            passed += 1
            print(f"✅ {test_name} test passed")
        else:
            print(f"❌ {test_name} test failed")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The setup is ready.")
        print("\n💡 Next steps:")
        print("1. Copy .env.example to .env")
        print("2. Add your OpenAI and Serper API keys to .env")
        print("3. Run: python main.py")
        return 0
    else:
        print("❌ Some tests failed. Please check the setup.")
        return 1

if __name__ == "__main__":
    sys.exit(main())