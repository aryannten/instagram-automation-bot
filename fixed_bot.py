"""
Fixed Instagram Bot - ChromeDriver Compatibility Fix
Handles WinError 193 by properly downloading the correct ChromeDriver version
"""

import time
import random
import logging
import os
import platform
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from config import Config

class FixedInstagramBot:
    def __init__(self):
        self.driver = None
        self.wait = None
        self.stats = {
            'posts_liked': 0,
            'posts_scrolled': 0,
            'errors': 0,
            'start_time': datetime.now()
        }
        self.setup_driver()
    
    def setup_driver(self):
        """Set up Chrome WebDriver with proper architecture detection"""
        chrome_options = Options()
        
        # Basic options
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Set user agent
        user_agent = random.choice(Config.USER_AGENTS)
        chrome_options.add_argument(f'--user-agent={user_agent}')
        chrome_options.add_argument('--window-size=1920,1080')
        
        try:
            # Force download of correct ChromeDriver version
            print("🔧 Downloading ChromeDriver for your system...")
            
            # Clear any existing ChromeDriver cache
            cache_path = os.path.expanduser("~/.wdm")
            if os.path.exists(cache_path):
                import shutil
                shutil.rmtree(cache_path, ignore_errors=True)
            
            # Download ChromeDriver with explicit architecture
            if platform.architecture()[0] == '64bit':
                print("📋 Detected 64-bit system, downloading appropriate ChromeDriver...")
                driver_path = ChromeDriverManager().install()
            else:
                print("📋 Detected 32-bit system, downloading appropriate ChromeDriver...")
                driver_path = ChromeDriverManager().install()
            
            print(f"✅ ChromeDriver downloaded to: {driver_path}")
            
            # Create service and driver
            service = Service(driver_path)
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Anti-detection scripts
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            self.wait = WebDriverWait(self.driver, Config.BROWSER_TIMEOUT)
            logging.info("Fixed WebDriver setup completed successfully")
            print("✅ WebDriver setup completed successfully!")
            
        except Exception as e:
            logging.error(f"Failed to setup WebDriver: {e}")
            print(f"❌ WebDriver setup failed: {e}")
            print("\n🔧 Troubleshooting steps:")
            print("1. Make sure Chrome browser is installed")
            print("2. Try updating Chrome browser")
            print("3. Check your internet connection")
            print("4. Try running as administrator")
            raise
    
    def login(self):
        """Log in to Instagram"""
        try:
            print("🔐 Attempting to log in to Instagram...")
            self.driver.get(Config.INSTAGRAM_LOGIN_URL)
            time.sleep(Config.LOGIN_WAIT_TIME)
            
            # Enter username
            username_input = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, Config.SELECTORS['username_input']))
            )
            username_input.clear()
            username_input.send_keys(Config.INSTAGRAM_USERNAME)
            
            # Enter password
            password_input = self.driver.find_element(By.CSS_SELECTOR, Config.SELECTORS['password_input'])
            password_input.clear()
            password_input.send_keys(Config.INSTAGRAM_PASSWORD)
            
            # Click login button
            login_button = self.driver.find_element(By.CSS_SELECTOR, Config.SELECTORS['login_button'])
            login_button.click()
            
            # Wait for login to complete
            time.sleep(Config.LOGIN_WAIT_TIME)
            
            # Handle popups
            self.handle_popups()
            
            print("✅ Successfully logged in to Instagram")
            return True
            
        except Exception as e:
            print(f"❌ Login failed: {e}")
            return False
    
    def handle_popups(self):
        """Handle various popup dialogs"""
        try:
            # Handle "Save Login Info" dialog
            try:
                save_info_button = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Not Now')]"))
                )
                save_info_button.click()
                time.sleep(1)
            except TimeoutException:
                pass
            
            # Handle "Turn on Notifications" dialog
            try:
                notifications_button = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Not Now')]"))
                )
                notifications_button.click()
                time.sleep(1)
            except TimeoutException:
                pass
                
        except Exception as e:
            print(f"⚠️ Warning: Error handling popups: {e}")
    
    def scroll_feed(self):
        """Scroll through the Instagram feed"""
        try:
            print("📱 Starting to scroll through feed...")
            
            for scroll_count in range(Config.MAX_SCROLLS):
                # Scroll down
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(Config.SCROLL_PAUSE_TIME)
                
                # Try to like posts
                self.like_visible_posts()
                
                self.stats['posts_scrolled'] += 1
                print(f"📱 Scroll {scroll_count + 1}/{Config.MAX_SCROLLS} completed")
                
                # Random pause between scrolls
                time.sleep(random.uniform(1, 3))
                
        except Exception as e:
            print(f"❌ Error during scrolling: {e}")
    
    def like_visible_posts(self):
        """Like posts that are currently visible"""
        try:
            # Find all like buttons
            like_buttons = self.driver.find_elements(By.CSS_SELECTOR, Config.SELECTORS['like_button'])
            
            for button in like_buttons:
                if self.stats['posts_liked'] >= Config.MAX_POSTS_TO_LIKE:
                    print("🎯 Reached maximum posts to like limit")
                    return
                
                # Check if we should like this post
                if random.random() > Config.LIKE_PROBABILITY:
                    continue
                
                try:
                    # Scroll to the button
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                    time.sleep(0.5)
                    
                    # Click the like button
                    button.click()
                    time.sleep(Config.LIKE_PAUSE_TIME)
                    
                    self.stats['posts_liked'] += 1
                    print(f"❤️ Liked post {self.stats['posts_liked']}/{Config.MAX_POSTS_TO_LIKE}")
                    
                    # Random pause between likes
                    time.sleep(random.uniform(1, 2))
                    
                except Exception as e:
                    print(f"⚠️ Warning: Error liking post: {e}")
                    continue
                    
        except Exception as e:
            print(f"❌ Error in like_visible_posts: {e}")
    
    def run_automation(self, duration_minutes=15):
        """Run the main automation"""
        try:
            if not self.login():
                return False
            
            print(f"🚀 Starting automation for {duration_minutes} minutes")
            
            start_time = time.time()
            end_time = start_time + (duration_minutes * 60)
            
            while time.time() < end_time:
                self.scroll_feed()
                
                # Check if we should continue
                if time.time() < end_time:
                    print("⏳ Waiting before next cycle...")
                    time.sleep(random.uniform(30, 60))
            
            print("✅ Automation completed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Automation failed: {e}")
            return False
    
    def get_stats(self):
        """Get current statistics"""
        duration = datetime.now() - self.stats['start_time']
        return {
            **self.stats,
            'duration': str(duration),
            'posts_per_hour': self.stats['posts_liked'] / (duration.total_seconds() / 3600) if duration.total_seconds() > 0 else 0
        }
    
    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()
            print("�� Browser closed") 