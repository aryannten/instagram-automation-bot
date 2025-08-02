import time
import random
import logging
import json
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from webdriver_manager.chrome import ChromeDriverManager
from config import Config

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('instagram_bot.log'),
        logging.StreamHandler()
    ]
)

class InstagramBot:
    def __init__(self):
        self.driver = None
        self.wait = None
        self.liked_posts = set()
        self.stats = {
            'posts_liked': 0,
            'posts_scrolled': 0,
            'errors': 0,
            'start_time': datetime.now()
        }
        self.setup_driver()
    
    def setup_driver(self):
        """Set up the Chrome WebDriver with appropriate options"""
        chrome_options = Options()
        
        if Config.HEADLESS:
            chrome_options.add_argument('--headless')
        
        # Add various options to make the bot more human-like
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Set a random user agent
        user_agent = random.choice(Config.USER_AGENTS)
        chrome_options.add_argument(f'--user-agent={user_agent}')
        
        # Set window size
        chrome_options.add_argument('--window-size=1920,1080')
        
        try:
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.wait = WebDriverWait(self.driver, Config.BROWSER_TIMEOUT)
            logging.info("WebDriver setup completed successfully")
        except Exception as e:
            logging.error(f"Failed to setup WebDriver: {e}")
            raise
    
    def login(self):
        """Log in to Instagram"""
        try:
            logging.info("Attempting to log in to Instagram...")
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
            
            # Handle popup dialogs
            self.handle_popups()
            
            logging.info("Successfully logged in to Instagram")
            return True
            
        except Exception as e:
            logging.error(f"Login failed: {e}")
            return False
    
    def handle_popups(self):
        """Handle various popup dialogs that appear after login"""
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
            logging.warning(f"Error handling popups: {e}")
    
    def scroll_feed(self):
        """Scroll through the Instagram feed"""
        try:
            logging.info("Starting to scroll through feed...")
            
            for scroll_count in range(Config.MAX_SCROLLS):
                # Scroll down
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(Config.SCROLL_PAUSE_TIME)
                
                # Try to like posts
                self.like_visible_posts()
                
                self.stats['posts_scrolled'] += 1
                logging.info(f"Scroll {scroll_count + 1}/{Config.MAX_SCROLLS} completed")
                
                # Random pause between scrolls
                time.sleep(random.uniform(1, 3))
                
        except Exception as e:
            logging.error(f"Error during scrolling: {e}")
    
    def like_visible_posts(self):
        """Like posts that are currently visible on the page"""
        try:
            # Find all like buttons
            like_buttons = self.driver.find_elements(By.CSS_SELECTOR, Config.SELECTORS['like_button'])
            
            for button in like_buttons:
                if self.stats['posts_liked'] >= Config.MAX_POSTS_TO_LIKE:
                    logging.info("Reached maximum posts to like limit")
                    return
                
                # Check if we should like this post (based on probability)
                if random.random() > Config.LIKE_PROBABILITY:
                    continue
                
                try:
                    # Scroll to the button to make it visible
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                    time.sleep(0.5)
                    
                    # Click the like button
                    button.click()
                    time.sleep(Config.LIKE_PAUSE_TIME)
                    
                    self.stats['posts_liked'] += 1
                    logging.info(f"Liked post {self.stats['posts_liked']}/{Config.MAX_POSTS_TO_LIKE}")
                    
                    # Random pause between likes
                    time.sleep(random.uniform(1, 2))
                    
                except ElementClickInterceptedException:
                    logging.warning("Like button was intercepted, skipping...")
                    continue
                except Exception as e:
                    logging.warning(f"Error liking post: {e}")
                    continue
                    
        except Exception as e:
            logging.error(f"Error in like_visible_posts: {e}")
    
    def follow_users(self, max_follows=10):
        """Follow users from the feed"""
        try:
            logging.info(f"Starting to follow users (max: {max_follows})")
            
            follow_buttons = self.driver.find_elements(By.XPATH, "//button[contains(text(), 'Follow')]")
            follows_count = 0
            
            for button in follow_buttons:
                if follows_count >= max_follows:
                    break
                
                try:
                    # Scroll to the button
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                    time.sleep(0.5)
                    
                    # Click follow button
                    button.click()
                    time.sleep(1)
                    
                    follows_count += 1
                    logging.info(f"Followed user {follows_count}/{max_follows}")
                    
                    # Random pause between follows
                    time.sleep(random.uniform(2, 4))
                    
                except Exception as e:
                    logging.warning(f"Error following user: {e}")
                    continue
                    
        except Exception as e:
            logging.error(f"Error in follow_users: {e}")
    
    def comment_on_posts(self, comments_list, max_comments=5):
        """Comment on posts"""
        try:
            logging.info(f"Starting to comment on posts (max: {max_comments})")
            
            comment_buttons = self.driver.find_elements(By.XPATH, "//svg[@aria-label='Comment']")
            comments_count = 0
            
            for button in comment_buttons:
                if comments_count >= max_comments:
                    break
                
                try:
                    # Click comment button
                    button.click()
                    time.sleep(1)
                    
                    # Find comment input
                    comment_input = self.driver.find_element(By.XPATH, "//textarea[@aria-label='Add a comment…']")
                    
                    # Select random comment
                    comment = random.choice(comments_list)
                    comment_input.send_keys(comment)
                    time.sleep(1)
                    
                    # Submit comment
                    post_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
                    post_button.click()
                    
                    comments_count += 1
                    logging.info(f"Commented on post {comments_count}/{max_comments}")
                    
                    # Random pause between comments
                    time.sleep(random.uniform(3, 5))
                    
                except Exception as e:
                    logging.warning(f"Error commenting on post: {e}")
                    continue
                    
        except Exception as e:
            logging.error(f"Error in comment_on_posts: {e}")
    
    def save_posts(self, max_saves=10):
        """Save posts to collections"""
        try:
            logging.info(f"Starting to save posts (max: {max_saves})")
            
            save_buttons = self.driver.find_elements(By.XPATH, "//svg[@aria-label='Save']")
            saves_count = 0
            
            for button in save_buttons:
                if saves_count >= max_saves:
                    break
                
                try:
                    # Click save button
                    button.click()
                    time.sleep(1)
                    
                    saves_count += 1
                    logging.info(f"Saved post {saves_count}/{max_saves}")
                    
                    # Random pause between saves
                    time.sleep(random.uniform(1, 2))
                    
                except Exception as e:
                    logging.warning(f"Error saving post: {e}")
                    continue
                    
        except Exception as e:
            logging.error(f"Error in save_posts: {e}")
    
    def get_stats(self):
        """Get current statistics"""
        duration = datetime.now() - self.stats['start_time']
        return {
            **self.stats,
            'duration': str(duration),
            'posts_per_hour': self.stats['posts_liked'] / (duration.total_seconds() / 3600) if duration.total_seconds() > 0 else 0
        }
    
    def save_stats(self):
        """Save statistics to a JSON file"""
        stats = self.get_stats()
        with open('bot_stats.json', 'w') as f:
            json.dump(stats, f, indent=2, default=str)
        logging.info("Statistics saved to bot_stats.json")
    
    def run_automation(self, actions=None):
        """Run the main automation sequence"""
        if actions is None:
            actions = ['scroll', 'like']
        
        try:
            if not self.login():
                logging.error("Failed to login. Exiting...")
                return False
            
            logging.info(f"Starting automation with actions: {actions}")
            
            for action in actions:
                if action == 'scroll':
                    self.scroll_feed()
                elif action == 'like':
                    self.like_visible_posts()
                elif action == 'follow':
                    self.follow_users()
                elif action == 'comment':
                    comments = ["Great post! 👍", "Amazing! 🔥", "Love this! ❤️", "Awesome! 😍"]
                    self.comment_on_posts(comments)
                elif action == 'save':
                    self.save_posts()
            
            self.save_stats()
            logging.info("Automation completed successfully")
            return True
            
        except Exception as e:
            logging.error(f"Automation failed: {e}")
            self.stats['errors'] += 1
            return False
    
    def close(self):
        """Close the browser and cleanup"""
        if self.driver:
            self.driver.quit()
            logging.info("Browser closed") 