#!/usr/bin/env python3
"""
Instagram Social Media Automation Bot
A comprehensive tool for automating Instagram interactions like scrolling, liking, following, and commenting.

Usage:
    python main.py --action scroll_like
    python main.py --action follow --max-follows 20
    python main.py --action comment --max-comments 10
    python main.py --action all --duration 30
"""

import argparse
import time
import sys
from instagram_bot import InstagramBot
from config import Config
import random

def main():
    parser = argparse.ArgumentParser(description='Instagram Social Media Automation Bot')
    parser.add_argument('--action', type=str, default='scroll_like',
                       choices=['scroll_like', 'follow', 'comment', 'save', 'all'],
                       help='Type of automation to run')
    parser.add_argument('--max-follows', type=int, default=10,
                       help='Maximum number of users to follow')
    parser.add_argument('--max-comments', type=int, default=5,
                       help='Maximum number of comments to post')
    parser.add_argument('--max-saves', type=int, default=10,
                       help='Maximum number of posts to save')
    parser.add_argument('--duration', type=int, default=60,
                       help='Duration to run automation in minutes')
    parser.add_argument('--headless', action='store_true',
                       help='Run browser in headless mode')
    
    args = parser.parse_args()
    
    # Check if credentials are set
    if not Config.INSTAGRAM_USERNAME or not Config.INSTAGRAM_PASSWORD:
        print("❌ Error: Instagram credentials not found!")
        print("Please create a .env file with your Instagram credentials:")
        print("INSTAGRAM_USERNAME=your_username")
        print("INSTAGRAM_PASSWORD=your_password")
        sys.exit(1)
    
    # Set headless mode if requested
    if args.headless:
        Config.HEADLESS = True
    
    print("🚀 Starting Instagram Social Media Automation Bot")
    print(f"📋 Action: {args.action}")
    print(f"⏱️  Duration: {args.duration} minutes")
    print(f"👤 Username: {Config.INSTAGRAM_USERNAME}")
    print("-" * 50)
    
    bot = None
    try:
        bot = InstagramBot()
        
        # Define actions based on command line argument
        if args.action == 'scroll_like':
            actions = ['scroll', 'like']
        elif args.action == 'follow':
            actions = ['follow']
        elif args.action == 'comment':
            actions = ['comment']
        elif args.action == 'save':
            actions = ['save']
        elif args.action == 'all':
            actions = ['scroll', 'like', 'follow', 'comment', 'save']
        else:
            actions = ['scroll', 'like']
        
        # Run automation for specified duration
        start_time = time.time()
        end_time = start_time + (args.duration * 60)
        
        while time.time() < end_time:
            print(f"\n🔄 Running automation cycle... ({time.strftime('%H:%M:%S')})")
            
            success = bot.run_automation(actions)
            
            if not success:
                print("❌ Automation cycle failed, retrying...")
                time.sleep(30)
                continue
            
            # Get and display stats
            stats = bot.get_stats()
            print(f"📊 Current Stats:")
            print(f"   Posts Liked: {stats['posts_liked']}")
            print(f"   Posts Scrolled: {stats['posts_scrolled']}")
            print(f"   Errors: {stats['errors']}")
            print(f"   Duration: {stats['duration']}")
            
            # Check if we should continue
            if time.time() < end_time:
                print(f"⏳ Waiting before next cycle...")
                time.sleep(random.uniform(60, 120))  # Wait 1-2 minutes between cycles
        
        print("\n✅ Automation completed successfully!")
        
    except KeyboardInterrupt:
        print("\n⏹️  Automation stopped by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    finally:
        if bot:
            # Save final stats
            bot.save_stats()
            print("📊 Final statistics saved to bot_stats.json")
            
            # Close browser
            bot.close()
            print("🔒 Browser closed")

if __name__ == "__main__":
    main() 