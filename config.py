import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Instagram credentials
    INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME', '')
    INSTAGRAM_PASSWORD = os.getenv('INSTAGRAM_PASSWORD', '')
    
    # URLs
    INSTAGRAM_LOGIN_URL = 'https://www.instagram.com/accounts/login/'
    INSTAGRAM_HOME_URL = 'https://www.instagram.com/'
    
    # Timing settings (in seconds) - More human-like
    SCROLL_PAUSE_TIME = 4  # Increased from 2
    LIKE_PAUSE_TIME = 2    # Increased from 1
    BETWEEN_ACTIONS_PAUSE = 5  # Increased from 3
    LOGIN_WAIT_TIME = 8    # Increased from 5
    
    # Automation limits - More conservative
    MAX_POSTS_TO_LIKE = 20  # Reduced from 50
    MAX_SCROLLS = 5         # Reduced from 10
    LIKE_PROBABILITY = 0.4  # Reduced from 0.7 (40% chance to like)
    
    # Browser settings
    HEADLESS = False  # Set to True for headless mode
    BROWSER_TIMEOUT = 10
    
    # Selectors (may need updates if Instagram changes their HTML)
    SELECTORS = {
        'username_input': 'input[name="username"]',
        'password_input': 'input[name="password"]',
        'login_button': 'button[type="submit"]',
        'like_button': 'svg[aria-label="Like"]',
        'unlike_button': 'svg[aria-label="Unlike"]',
        'post_container': 'article',
        'feed_container': 'main[role="main"]',
        'not_now_button': 'button:contains("Not Now")',
        'save_info_button': 'button:contains("Save Info")',
        'turn_on_notifications_button': 'button:contains("Turn On")',
    }
    
    # User agents to rotate - More realistic
    USER_AGENTS = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0',
    ] 