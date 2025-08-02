"""
Instagram Bot Scheduler
Schedule automation tasks to run at specific times or intervals
"""

import schedule
import time
import logging
from datetime import datetime, timedelta
from instagram_bot import InstagramBot
from advanced_bot import AdvancedInstagramBot
from config import Config
import random

class InstagramScheduler:
    def __init__(self, use_advanced_bot=True):
        self.use_advanced_bot = use_advanced_bot
        self.bot = None
        self.scheduled_jobs = []
        
    def create_bot(self):
        """Create bot instance"""
        if self.use_advanced_bot:
            self.bot = AdvancedInstagramBot()
        else:
            self.bot = InstagramBot()
        return self.bot
    
    def schedule_daily_automation(self, time_str, actions=None, duration_minutes=30):
        """Schedule daily automation at specific time"""
        if actions is None:
            actions = ['scroll', 'like']
        
        def daily_job():
            try:
                logging.info(f"Starting scheduled daily automation at {time_str}")
                bot = self.create_bot()
                bot.run_automation(actions)
                bot.close()
                logging.info("Daily automation completed")
            except Exception as e:
                logging.error(f"Daily automation failed: {e}")
        
        schedule.every().day.at(time_str).do(daily_job)
        self.scheduled_jobs.append({
            'type': 'daily',
            'time': time_str,
            'actions': actions,
            'duration': duration_minutes
        })
        logging.info(f"Scheduled daily automation at {time_str}")
    
    def schedule_interval_automation(self, interval_minutes, actions=None, duration_minutes=30):
        """Schedule automation to run at regular intervals"""
        if actions is None:
            actions = ['scroll', 'like']
        
        def interval_job():
            try:
                logging.info(f"Starting scheduled interval automation (every {interval_minutes} minutes)")
                bot = self.create_bot()
                bot.run_automation(actions)
                bot.close()
                logging.info("Interval automation completed")
            except Exception as e:
                logging.error(f"Interval automation failed: {e}")
        
        schedule.every(interval_minutes).minutes.do(interval_job)
        self.scheduled_jobs.append({
            'type': 'interval',
            'interval': interval_minutes,
            'actions': actions,
            'duration': duration_minutes
        })
        logging.info(f"Scheduled interval automation every {interval_minutes} minutes")
    
    def schedule_hashtag_campaign(self, time_str, hashtags, max_posts=20, max_follows=10):
        """Schedule hashtag targeting campaign"""
        def hashtag_job():
            try:
                logging.info(f"Starting scheduled hashtag campaign at {time_str}")
                bot = AdvancedInstagramBot()
                
                for hashtag in hashtags:
                    bot.like_hashtag_posts(hashtag, max_posts)
                    bot.follow_hashtag_users(hashtag, max_follows)
                    time.sleep(random.uniform(60, 120))  # Random delay between hashtags
                
                bot.generate_analytics_report()
                bot.close()
                logging.info("Hashtag campaign completed")
            except Exception as e:
                logging.error(f"Hashtag campaign failed: {e}")
        
        schedule.every().day.at(time_str).do(hashtag_job)
        self.scheduled_jobs.append({
            'type': 'hashtag_campaign',
            'time': time_str,
            'hashtags': hashtags,
            'max_posts': max_posts,
            'max_follows': max_follows
        })
        logging.info(f"Scheduled hashtag campaign at {time_str}")
    
    def schedule_user_targeting(self, time_str, target_users, action='follow'):
        """Schedule user targeting campaign"""
        def user_targeting_job():
            try:
                logging.info(f"Starting scheduled user targeting at {time_str}")
                bot = AdvancedInstagramBot()
                bot.target_specific_users(target_users, action)
                bot.close()
                logging.info("User targeting completed")
            except Exception as e:
                logging.error(f"User targeting failed: {e}")
        
        schedule.every().day.at(time_str).do(user_targeting_job)
        self.scheduled_jobs.append({
            'type': 'user_targeting',
            'time': time_str,
            'target_users': target_users,
            'action': action
        })
        logging.info(f"Scheduled user targeting at {time_str}")
    
    def schedule_weekly_report(self, day_of_week, time_str):
        """Schedule weekly analytics report generation"""
        def weekly_report_job():
            try:
                logging.info(f"Generating weekly report at {time_str}")
                bot = AdvancedInstagramBot()
                report = bot.generate_analytics_report()
                
                # You can add email notification here
                logging.info("Weekly report generated successfully")
            except Exception as e:
                logging.error(f"Weekly report generation failed: {e}")
        
        getattr(schedule.every(), day_of_week.lower()).at(time_str).do(weekly_report_job)
        self.scheduled_jobs.append({
            'type': 'weekly_report',
            'day': day_of_week,
            'time': time_str
        })
        logging.info(f"Scheduled weekly report on {day_of_week} at {time_str}")
    
    def schedule_business_hours_automation(self, start_time="09:00", end_time="17:00", 
                                         interval_minutes=60, actions=None):
        """Schedule automation only during business hours"""
        if actions is None:
            actions = ['scroll', 'like']
        
        def business_hours_job():
            current_time = datetime.now().time()
            start = datetime.strptime(start_time, "%H:%M").time()
            end = datetime.strptime(end_time, "%H:%M").time()
            
            if start <= current_time <= end:
                try:
                    logging.info("Starting business hours automation")
                    bot = self.create_bot()
                    bot.run_automation(actions)
                    bot.close()
                    logging.info("Business hours automation completed")
                except Exception as e:
                    logging.error(f"Business hours automation failed: {e}")
            else:
                logging.info("Outside business hours, skipping automation")
        
        schedule.every(interval_minutes).minutes.do(business_hours_job)
        self.scheduled_jobs.append({
            'type': 'business_hours',
            'start_time': start_time,
            'end_time': end_time,
            'interval': interval_minutes,
            'actions': actions
        })
        logging.info(f"Scheduled business hours automation ({start_time}-{end_time})")
    
    def get_scheduled_jobs(self):
        """Get list of all scheduled jobs"""
        return self.scheduled_jobs
    
    def clear_all_jobs(self):
        """Clear all scheduled jobs"""
        schedule.clear()
        self.scheduled_jobs = []
        logging.info("All scheduled jobs cleared")
    
    def run_scheduler(self, run_forever=True):
        """Run the scheduler"""
        logging.info("Starting Instagram Bot Scheduler")
        logging.info(f"Active jobs: {len(self.scheduled_jobs)}")
        
        if run_forever:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        else:
            # Run for a limited time
            end_time = datetime.now() + timedelta(hours=24)
            while datetime.now() < end_time:
                schedule.run_pending()
                time.sleep(60)
    
    def run_once(self, job_type, **kwargs):
        """Run a single job immediately"""
        try:
            if job_type == 'basic_automation':
                bot = self.create_bot()
                actions = kwargs.get('actions', ['scroll', 'like'])
                bot.run_automation(actions)
                bot.close()
            
            elif job_type == 'hashtag_campaign':
                bot = AdvancedInstagramBot()
                hashtags = kwargs.get('hashtags', ['photography', 'travel'])
                max_posts = kwargs.get('max_posts', 20)
                max_follows = kwargs.get('max_follows', 10)
                
                for hashtag in hashtags:
                    bot.like_hashtag_posts(hashtag, max_posts)
                    bot.follow_hashtag_users(hashtag, max_follows)
                    time.sleep(random.uniform(60, 120))
                
                bot.generate_analytics_report()
                bot.close()
            
            elif job_type == 'user_targeting':
                bot = AdvancedInstagramBot()
                target_users = kwargs.get('target_users', [])
                action = kwargs.get('action', 'follow')
                bot.target_specific_users(target_users, action)
                bot.close()
            
            logging.info(f"One-time job '{job_type}' completed successfully")
            
        except Exception as e:
            logging.error(f"One-time job '{job_type}' failed: {e}")

# Example usage
if __name__ == "__main__":
    # Set up logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('scheduler.log'),
            logging.StreamHandler()
        ]
    )
    
    # Create scheduler
    scheduler = InstagramScheduler(use_advanced_bot=True)
    
    # Schedule various jobs
    scheduler.schedule_daily_automation("09:00", ['scroll', 'like'], 30)
    scheduler.schedule_daily_automation("14:00", ['follow'], 20)
    scheduler.schedule_daily_automation("18:00", ['comment'], 15)
    
    # Schedule hashtag campaign
    hashtags = ['photography', 'travel', 'food']
    scheduler.schedule_hashtag_campaign("10:00", hashtags, 15, 8)
    
    # Schedule user targeting
    target_users = ['user1', 'user2', 'user3']
    scheduler.schedule_user_targeting("16:00", target_users, 'follow')
    
    # Schedule weekly report
    scheduler.schedule_weekly_report("friday", "20:00")
    
    # Schedule business hours automation
    scheduler.schedule_business_hours_automation("09:00", "17:00", 90, ['scroll', 'like'])
    
    # Run scheduler
    try:
        scheduler.run_scheduler()
    except KeyboardInterrupt:
        logging.info("Scheduler stopped by user")
        scheduler.clear_all_jobs() 