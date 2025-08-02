"""
Simple Instagram Bot - Alternative ChromeDriver Approach
Uses a simpler approach to avoid compatibility issues
"""

import time
import random
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
from config import Config

class SimpleInstagramBot:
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
        """Set up Chrome WebDriver with minimal options"""
        chrome_options = Options()
        
        # Minimal options to avoid issues
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        
        # Set user agent
        user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        chrome_options.add_argument(f'--user-agent={user_agent}')
        
        try:
            print("🔧 Setting up Chrome WebDriver...")
            
            # Try to use system ChromeDriver first
            try:
                self.driver = webdriver.Chrome(options=chrome_options)
                print("✅ Using system ChromeDriver")
            except Exception as e:
                print(f"⚠️ System ChromeDriver failed: {e}")
                print("🔧 Trying webdriver-manager...")
                
                # Fallback to webdriver-manager
                from webdriver_manager.chrome import ChromeDriverManager
                service = Service(ChromeDriverManager().install())
                self.driver = webdriver.Chrome(service=service, options=chrome_options)
                print("✅ Using webdriver-manager ChromeDriver")
            
            self.wait = WebDriverWait(self.driver, Config.BROWSER_TIMEOUT)
            print("✅ WebDriver setup completed successfully!")
            
        except Exception as e:
            print(f"❌ WebDriver setup failed: {e}")
            print("\n🔧 Manual ChromeDriver Setup:")
            print("1. Download ChromeDriver from: https://chromedriver.chromium.org/")
            print("2. Extract to a folder (e.g., C:\\chromedriver)")
            print("3. Add that folder to your PATH environment variable")
            print("4. Or place chromedriver.exe in your project folder")
            raise
    
    def login(self):
        """Log in to Instagram"""
        try:
            print("🔐 Attempting to log in to Instagram...")
            self.driver.get(Config.INSTAGRAM_LOGIN_URL)
            time.sleep(5)
            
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
            time.sleep(8)
            
            # Handle popups
            self.handle_popups()
            
            print("✅ Successfully logged in to Instagram")
            return True
            
        except Exception as e:
            print(f"❌ Login failed: {e}")
            return False
    
    def handle_popups(self):
        """Handle popup dialogs"""
        try:
            # Handle "Save Login Info" dialog
            try:
                save_info_button = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Not Now')]"))
                )
                save_info_button.click()
                time.sleep(2)
            except TimeoutException:
                pass
            
            # Handle "Turn on Notifications" dialog
            try:
                notifications_button = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Not Now')]"))
                )
                notifications_button.click()
                time.sleep(2)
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
                time.sleep(random.uniform(2, 4))
                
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
                    time.sleep(1)
                    
                    # Click the like button
                    button.click()
                    time.sleep(Config.LIKE_PAUSE_TIME)
                    
                    self.stats['posts_liked'] += 1
                    print(f"❤️ Liked post {self.stats['posts_liked']}/{Config.MAX_POSTS_TO_LIKE}")
                    
                    # Random pause between likes
                    time.sleep(random.uniform(2, 3))
                    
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