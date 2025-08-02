#!/usr/bin/env python3
"""
Safe Instagram Bot Runner
Run the anti-detection version of the Instagram bot
"""

import logging
import json
from safe_bot import SafeInstagramBot
from config import Config

def setup_logging():
    """Set up logging"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('safe_bot.log'),
            logging.StreamHandler()
        ]
    )

def main():
    """Run the safe Instagram bot"""
    print("🛡️ Safe Instagram Bot - Anti-detection Version")
    print("=" * 50)
    
    # Check credentials
    if not Config.INSTAGRAM_USERNAME or not Config.INSTAGRAM_PASSWORD:
        print("❌ Error: Instagram credentials not found!")
        print("Please create a .env file with your Instagram credentials:")
        print("INSTAGRAM_USERNAME=your_username")
        print("INSTAGRAM_PASSWORD=your_password")
        return
    
    setup_logging()
    
    print(f"👤 Username: {Config.INSTAGRAM_USERNAME}")
    print(f"⏱️  Duration: 15 minutes (safe mode)")
    print(f"🎯 Action: Safe scrolling and occasional liking")
    print("-" * 50)
    
    bot = None
    try:
        # Create safe bot
        bot = SafeInstagramBot()
        
        # Run safe automation
        success = bot.run_safe_automation(duration_minutes=15)
        
        if success:
            # Get and display stats
            stats = bot.get_stats()
            print(f"\n✅ Safe automation completed successfully!")
            print(f"📊 Posts Liked: {stats['posts_liked']}")
            print(f"📊 Posts Scrolled: {stats['posts_scrolled']}")
            print(f"📊 Duration: {stats['duration']}")
            
            # Save stats
            with open('safe_bot_stats.json', 'w') as f:
                json.dump(stats, f, indent=2, default=str)
            print("📊 Statistics saved to safe_bot_stats.json")
            
        else:
            print("❌ Safe automation failed")
    
    except KeyboardInterrupt:
        print("\n⏹️  Automation stopped by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    finally:
        if bot:
            bot.close()
            print("🔒 Browser closed safely")

if __name__ == "__main__":
    main() 