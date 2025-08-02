"""
Advanced Instagram Bot with additional features
- Hashtag targeting
- User targeting
- Analytics and reporting
- Content scheduling
- Engagement rate calculation
"""

import time
import random
import json
import csv
import logging
from datetime import datetime, timedelta
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from instagram_bot import InstagramBot
from config import Config

class AdvancedInstagramBot(InstagramBot):
    def __init__(self):
        super().__init__()
        self.engagement_data = []
        self.targeted_users = set()
        self.hashtag_posts = {}
        
    def search_hashtag(self, hashtag):
        """Search for a specific hashtag"""
        try:
            search_url = f"https://www.instagram.com/explore/tags/{hashtag}/"
            self.driver.get(search_url)
            time.sleep(3)
            logging.info(f"Searching hashtag: #{hashtag}")
            return True
        except Exception as e:
            logging.error(f"Error searching hashtag {hashtag}: {e}")
            return False
    
    def like_hashtag_posts(self, hashtag, max_posts=20):
        """Like posts from a specific hashtag"""
        try:
            if not self.search_hashtag(hashtag):
                return False
            
            logging.info(f"Liking posts from hashtag #{hashtag}")
            
            # Find post containers
            posts = self.driver.find_elements(By.CSS_SELECTOR, "article a")
            posts_liked = 0
            
            for post in posts[:max_posts]:
                try:
                    # Click on post to open it
                    post.click()
                    time.sleep(2)
                    
                    # Like the post
                    like_button = self.driver.find_element(By.CSS_SELECTOR, Config.SELECTORS['like_button'])
                    if like_button:
                        like_button.click()
                        posts_liked += 1
                        logging.info(f"Liked post {posts_liked}/{max_posts} from #{hashtag}")
                        
                        # Record engagement data
                        self.record_engagement('hashtag_like', hashtag)
                        
                        time.sleep(random.uniform(1, 2))
                    
                    # Close post modal
                    close_button = self.driver.find_element(By.CSS_SELECTOR, "svg[aria-label='Close']")
                    close_button.click()
                    time.sleep(1)
                    
                except Exception as e:
                    logging.warning(f"Error liking hashtag post: {e}")
                    continue
            
            return True
            
        except Exception as e:
            logging.error(f"Error in like_hashtag_posts: {e}")
            return False
    
    def follow_hashtag_users(self, hashtag, max_follows=10):
        """Follow users who post with a specific hashtag"""
        try:
            if not self.search_hashtag(hashtag):
                return False
            
            logging.info(f"Following users from hashtag #{hashtag}")
            
            # Find user links in posts
            user_links = self.driver.find_elements(By.CSS_SELECTOR, "article a[href*='/p/']")
            follows_count = 0
            
            for link in user_links:
                if follows_count >= max_follows:
                    break
                
                try:
                    # Get user profile URL
                    post_url = link.get_attribute('href')
                    user_profile = post_url.split('/p/')[0]
                    
                    # Visit user profile
                    self.driver.get(user_profile)
                    time.sleep(2)
                    
                    # Find and click follow button
                    follow_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Follow')]")
                    if follow_button:
                        follow_button.click()
                        follows_count += 1
                        self.targeted_users.add(user_profile)
                        
                        logging.info(f"Followed user {follows_count}/{max_follows} from #{hashtag}")
                        self.record_engagement('hashtag_follow', hashtag)
                        
                        time.sleep(random.uniform(2, 4))
                    
                except Exception as e:
                    logging.warning(f"Error following hashtag user: {e}")
                    continue
            
            return True
            
        except Exception as e:
            logging.error(f"Error in follow_hashtag_users: {e}")
            return False
    
    def target_specific_users(self, usernames, action='follow'):
        """Target specific users for following or engagement"""
        try:
            logging.info(f"Targeting specific users: {usernames}")
            
            for username in usernames:
                try:
                    profile_url = f"https://www.instagram.com/{username}/"
                    self.driver.get(profile_url)
                    time.sleep(2)
                    
                    if action == 'follow':
                        follow_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Follow')]")
                        if follow_button:
                            follow_button.click()
                            self.targeted_users.add(profile_url)
                            logging.info(f"Followed user: {username}")
                            self.record_engagement('targeted_follow', username)
                    
                    elif action == 'like_posts':
                        # Like recent posts
                        posts = self.driver.find_elements(By.CSS_SELECTOR, "article a")[:3]
                        for post in posts:
                            post.click()
                            time.sleep(1)
                            
                            like_button = self.driver.find_element(By.CSS_SELECTOR, Config.SELECTORS['like_button'])
                            like_button.click()
                            time.sleep(1)
                            
                            # Close post
                            close_button = self.driver.find_element(By.CSS_SELECTOR, "svg[aria-label='Close']")
                            close_button.click()
                            time.sleep(1)
                        
                        logging.info(f"Liked posts from user: {username}")
                        self.record_engagement('targeted_like', username)
                    
                    time.sleep(random.uniform(2, 4))
                    
                except Exception as e:
                    logging.warning(f"Error targeting user {username}: {e}")
                    continue
            
            return True
            
        except Exception as e:
            logging.error(f"Error in target_specific_users: {e}")
            return False
    
    def record_engagement(self, action_type, target):
        """Record engagement data for analytics"""
        engagement = {
            'timestamp': datetime.now().isoformat(),
            'action': action_type,
            'target': target,
            'posts_liked': self.stats['posts_liked'],
            'posts_scrolled': self.stats['posts_scrolled']
        }
        self.engagement_data.append(engagement)
    
    def generate_analytics_report(self):
        """Generate a comprehensive analytics report"""
        try:
            report = {
                'generated_at': datetime.now().isoformat(),
                'session_duration': str(datetime.now() - self.stats['start_time']),
                'total_engagements': len(self.engagement_data),
                'posts_liked': self.stats['posts_liked'],
                'posts_scrolled': self.stats['posts_scrolled'],
                'errors': self.stats['errors'],
                'targeted_users': list(self.targeted_users),
                'engagement_breakdown': {},
                'hourly_activity': {},
                'top_targets': {}
            }
            
            # Analyze engagement breakdown
            for engagement in self.engagement_data:
                action = engagement.get('action', 'unknown')
                if action not in report['engagement_breakdown']:
                    report['engagement_breakdown'][action] = 0
                report['engagement_breakdown'][action] += 1
            
            # Analyze hourly activity
            for engagement in self.engagement_data:
                try:
                    # Use strptime for better compatibility
                    timestamp = datetime.strptime(engagement['timestamp'], '%Y-%m-%dT%H:%M:%S.%f')
                    hour = timestamp.hour
                    if hour not in report['hourly_activity']:
                        report['hourly_activity'][hour] = 0
                    report['hourly_activity'][hour] += 1
                except (ValueError, TypeError) as e:
                    logging.warning(f"Error parsing timestamp: {e}")
                    continue
            
            # Analyze top targets
            target_counts = {}
            for engagement in self.engagement_data:
                target = engagement.get('target', 'unknown')
                if target not in target_counts:
                    target_counts[target] = 0
                target_counts[target] += 1
            
            # Sort and get top 10 targets, handle empty case
            sorted_targets = sorted(target_counts.items(), key=lambda x: x[1], reverse=True)
            report['top_targets'] = dict(sorted_targets[:10]) if sorted_targets else {}
            
            # Save report
            with open('analytics_report.json', 'w') as f:
                json.dump(report, f, indent=2, default=str)
            
            # Generate CSV report
            with open('engagement_data.csv', 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['timestamp', 'action', 'target', 'posts_liked', 'posts_scrolled'])
                writer.writeheader()
                writer.writerows(self.engagement_data)
            
            logging.info("Analytics report generated successfully")
            return report
            
        except Exception as e:
            logging.error(f"Error generating analytics report: {e}")
            return None
    
    def run_advanced_automation(self, hashtags=None, target_users=None, duration_minutes=60):
        """Run advanced automation with hashtag targeting and user targeting"""
        try:
            if not self.login():
                return False
            
            start_time = time.time()
            end_time = start_time + (duration_minutes * 60)
            
            # Default hashtags if none provided
            if hashtags is None:
                hashtags = ['photography', 'travel', 'food', 'fitness', 'fashion']
            
            logging.info(f"Starting advanced automation for {duration_minutes} minutes")
            
            while time.time() < end_time:
                # Randomly choose action
                action = random.choice(['hashtag_like', 'hashtag_follow', 'scroll_like', 'target_users'])
                
                if action == 'hashtag_like':
                    hashtag = random.choice(hashtags)
                    self.like_hashtag_posts(hashtag, max_posts=random.randint(5, 15))
                
                elif action == 'hashtag_follow':
                    hashtag = random.choice(hashtags)
                    self.follow_hashtag_users(hashtag, max_follows=random.randint(3, 8))
                
                elif action == 'scroll_like':
                    self.scroll_feed()
                
                elif action == 'target_users' and target_users and len(target_users) > 0:
                    sample_size = min(3, len(target_users))
                    if sample_size > 0:
                        self.target_specific_users(random.sample(target_users, sample_size))
                
                # Random pause between actions
                time.sleep(random.uniform(30, 90))
            
            # Generate final report
            self.generate_analytics_report()
            return True
            
        except Exception as e:
            logging.error(f"Advanced automation failed: {e}")
            return False 