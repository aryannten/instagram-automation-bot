"""
Safe Instagram Bot - Anti-detection version
Designed to avoid "are you offline?" and other detection issues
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
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from config import Config

class SafeInstagramBot:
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
        """Set up Chrome WebDriver with anti-detection measures"""
        chrome_options = Options()
        
        # Anti-detection measures
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--disable-web-security')
        chrome_options.add_argument('--allow-running-insecure-content')
        chrome_options.add_argument('--disable-features=VizDisplayCompositor')
        
        # Set realistic user agent
        user_agent = random.choice(Config.USER_AGENTS)
        chrome_options.add_argument(f'--user-agent={user_agent}')
        
        # Set realistic window size
        chrome_options.add_argument('--window-size=1920,1080')
        
        # Add language and timezone
        chrome_options.add_argument('--lang=en-US')
        chrome_options.add_argument('--timezone=America/New_York')
        
        try:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # Execute anti-detection scripts
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
            self.driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})")
            
            self.wait = WebDriverWait(self.driver, Config.BROWSER_TIMEOUT)
            logging.info("Safe WebDriver setup completed")
        except Exception as e:
            logging.error(f"Failed to setup WebDriver: {e}")
            raise
    
    def human_like_delay(self, min_seconds=2, max_seconds=5):
        """Add human-like random delays"""
        delay = random.uniform(min_seconds, max_seconds)
        time.sleep(delay)
    
    def human_like_scroll(self):
        """Scroll like a human would"""
        # Random scroll distance
        scroll_distance = random.randint(300, 800)
        self.driver.execute_script(f"window.scrollBy(0, {scroll_distance});")
        self.human_like_delay(1, 3)
    
    def login(self):
        """Log in to Instagram with human-like behavior"""
        try:
            logging.info("Attempting to log in to Instagram...")
            self.driver.get(Config.INSTAGRAM_LOGIN_URL)
            
            # Wait for page to load
            self.human_like_delay(3, 6)
            
            # Enter username with human-like typing
            username_input = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, Config.SELECTORS['username_input']))
            )
            username_input.clear()
            
            # Type username character by character
            for char in Config.INSTAGRAM_USERNAME:
                username_input.send_keys(char)
                time.sleep(random.uniform(0.1, 0.3))
            
            self.human_like_delay(1, 2)
            
            # Enter password with human-like typing
            password_input = self.driver.find_element(By.CSS_SELECTOR, Config.SELECTORS['password_input'])
            password_input.clear()
            
            # Type password character by character
            for char in Config.INSTAGRAM_PASSWORD:
                password_input.send_keys(char)
                time.sleep(random.uniform(0.1, 0.3))
            
            self.human_like_delay(1, 2)
            
            # Click login button
            login_button = self.driver.find_element(By.CSS_SELECTOR, Config.SELECTORS['login_button'])
            login_button.click()
            
            # Wait for login to complete
            self.human_like_delay(5, 10)
            
            # Handle popups
            self.handle_popups()
            
            logging.info("Successfully logged in to Instagram")
            return True
            
        except Exception as e:
            logging.error(f"Login failed: {e}")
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
                self.human_like_delay(1, 2)
            except TimeoutException:
                pass
            
            # Handle "Turn on Notifications" dialog
            try:
                notifications_button = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Not Now')]"))
                )
                notifications_button.click()
                self.human_like_delay(1, 2)
            except TimeoutException:
                pass
                
        except Exception as e:
            logging.warning(f"Error handling popups: {e}")
    
    def safe_scroll_feed(self):
        """Scroll through feed with human-like behavior"""
        try:
            logging.info("Starting safe scrolling through feed...")
            
            for scroll_count in range(Config.MAX_SCROLLS):
                # Check if we're still logged in
                if "instagram.com" not in self.driver.current_url:
                    logging.warning("Redirected away from Instagram, attempting to return...")
                    self.driver.get(Config.INSTAGRAM_HOME_URL)
                    self.human_like_delay(3, 5)
                
                # Human-like scroll
                self.human_like_scroll()
                
                # Occasionally like a post (lower probability)
                if random.random() < 0.3:  # 30% chance
                    self.safe_like_visible_posts()
                
                self.stats['posts_scrolled'] += 1
                logging.info(f"Safe scroll {scroll_count + 1}/{Config.MAX_SCROLLS} completed")
                
                # Longer pause between scrolls
                self.human_like_delay(3, 7)
                
        except Exception as e:
            logging.error(f"Error during safe scrolling: {e}")
    
    def safe_like_visible_posts(self):
        """Like posts safely with human-like behavior"""
        try:
            if self.stats['posts_liked'] >= Config.MAX_POSTS_TO_LIKE:
                return
            
            # Find like buttons
            like_buttons = self.driver.find_elements(By.CSS_SELECTOR, Config.SELECTORS['like_button'])
            
            for button in like_buttons[:2]:  # Only like 1-2 posts at a time
                if self.stats['posts_liked'] >= Config.MAX_POSTS_TO_LIKE:
                    break
                
                # Check if we should like this post
                if random.random() > Config.LIKE_PROBABILITY:
                    continue
                
                try:
                    # Scroll to button
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                    self.human_like_delay(1, 2)
                    
                    # Click like button
                    button.click()
                    self.human_like_delay(2, 4)
                    
                    self.stats['posts_liked'] += 1
                    logging.info(f"Safely liked post {self.stats['posts_liked']}/{Config.MAX_POSTS_TO_LIKE}")
                    
                    # Longer pause after liking
                    self.human_like_delay(3, 6)
                    
                except Exception as e:
                    logging.warning(f"Error liking post: {e}")
                    continue
                    
        except Exception as e:
            logging.error(f"Error in safe_like_visible_posts: {e}")
    
    def run_safe_automation(self, duration_minutes=15):
        """Run safe automation with anti-detection measures"""
        try:
            if not self.login():
                return False
            
            logging.info(f"Starting safe automation for {duration_minutes} minutes")
            
            start_time = time.time()
            end_time = start_time + (duration_minutes * 60)
            
            while time.time() < end_time:
                # Check if we're still on Instagram
                if "instagram.com" not in self.driver.current_url:
                    logging.warning("Redirected away from Instagram, returning...")
                    self.driver.get(Config.INSTAGRAM_HOME_URL)
                    self.human_like_delay(5, 10)
                
                # Perform safe actions
                self.safe_scroll_feed()
                
                # Long break between sessions
                self.human_like_delay(30, 60)
            
            logging.info("Safe automation completed successfully")
            return True
            
        except Exception as e:
            logging.error(f"Safe automation failed: {e}")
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
            logging.info("Browser closed safely") 