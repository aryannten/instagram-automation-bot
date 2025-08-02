#!/usr/bin/env python3
"""
Test Installation Script
Verifies that all dependencies are installed correctly and the bot can be imported
"""

import sys
import importlib

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    required_modules = [
        'selenium',
        'webdriver_manager',
        'dotenv',
        'requests',
        'bs4',
        'lxml',
        'PIL',
        'cv2',
        'numpy',
        'schedule'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module}")
        except ImportError as e:
            print(f"❌ {module}: {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {failed_imports}")
        print("Please install missing dependencies:")
        print("pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All required modules imported successfully!")
        return True

def test_bot_imports():
    """Test if bot modules can be imported"""
    print("\n🔍 Testing bot imports...")
    
    try:
        from config import Config
        print("✅ config.py")
    except ImportError as e:
        print(f"❌ config.py: {e}")
        return False
    
    try:
        from instagram_bot import InstagramBot
        print("✅ instagram_bot.py")
    except ImportError as e:
        print(f"❌ instagram_bot.py: {e}")
        return False
    
    try:
        from advanced_bot import AdvancedInstagramBot
        print("✅ advanced_bot.py")
    except ImportError as e:
        print(f"❌ advanced_bot.py: {e}")
        return False
    
    try:
        from scheduler import InstagramScheduler
        print("✅ scheduler.py")
    except ImportError as e:
        print(f"❌ scheduler.py: {e}")
        return False
    
    print("\n✅ All bot modules imported successfully!")
    return True

def test_config():
    """Test configuration loading"""
    print("\n🔍 Testing configuration...")
    
    try:
        from config import Config
        
        print(f"✅ Instagram URL: {Config.INSTAGRAM_LOGIN_URL}")
        print(f"✅ Max posts to like: {Config.MAX_POSTS_TO_LIKE}")
        print(f"✅ Like probability: {Config.LIKE_PROBABILITY}")
        print(f"✅ Headless mode: {Config.HEADLESS}")
        
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_webdriver():
    """Test webdriver setup (without actually launching browser)"""
    print("\n🔍 Testing webdriver setup...")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from webdriver_manager.chrome import ChromeDriverManager
        
        # Test ChromeDriverManager
        driver_path = ChromeDriverManager().install()
        print(f"✅ ChromeDriver path: {driver_path}")
        
        # Test Chrome options
        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        print("✅ Chrome options created successfully")
        
        return True
    except Exception as e:
        print(f"❌ WebDriver setup error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Instagram Bot Installation Test")
    print("="*50)
    
    tests = [
        ("Module Imports", test_imports),
        ("Bot Imports", test_bot_imports),
        ("Configuration", test_config),
        ("WebDriver Setup", test_webdriver)
    ]
    
    passed_tests = 0
    total_tests = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🎯 Running: {test_name}")
        try:
            if test_func():
                passed_tests += 1
                print(f"✅ {test_name} passed")
            else:
                print(f"❌ {test_name} failed")
        except Exception as e:
            print(f"❌ {test_name} failed with error: {e}")
    
    print("\n" + "="*50)
    print(f"📊 Test Results: {passed_tests}/{total_tests} tests passed")
    
    if passed_tests == total_tests:
        print("🎉 All tests passed! Installation is successful.")
        print("\n🚀 You can now run the bot:")
        print("   python main.py --action scroll_like")
        print("   python demo.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\n🔧 Troubleshooting:")
        print("   1. Install dependencies: pip install -r requirements.txt")
        print("   2. Make sure Chrome browser is installed")
        print("   3. Check your Python version (3.7+)")
        print("   4. Set up your .env file with Instagram credentials")

if __name__ == "__main__":
    main() 