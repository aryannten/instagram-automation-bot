#!/usr/bin/env python3
"""
Simple Instagram Bot Runner
Uses alternative ChromeDriver approaches
"""

import json
from simple_bot import SimpleInstagramBot
from config import Config

def main():
    """Run the simple Instagram bot"""
    print("🚀 Simple Instagram Bot - Alternative ChromeDriver Approach")
    print("=" * 60)
    
    # Check credentials
    if not Config.INSTAGRAM_USERNAME or not Config.INSTAGRAM_PASSWORD:
        print("❌ Error: Instagram credentials not found!")
        print("Please create a .env file with your Instagram credentials:")
        print("INSTAGRAM_USERNAME=your_username")
        print("INSTAGRAM_PASSWORD=your_password")
        return
    
    print(f"👤 Username: {Config.INSTAGRAM_USERNAME}")
    print(f"⏱️  Duration: 15 minutes")
    print(f"🎯 Action: Scroll and like posts")
    print("-" * 60)
    
    bot = None
    try:
        # Create simple bot
        bot = SimpleInstagramBot()
        
        # Run automation
        success = bot.run_automation(duration_minutes=15)
        
        if success:
            # Get and display stats
            stats = bot.get_stats()
            print(f"\n✅ Automation completed successfully!")
            print(f"📊 Posts Liked: {stats['posts_liked']}")
            print(f"📊 Posts Scrolled: {stats['posts_scrolled']}")
            print(f"📊 Duration: {stats['duration']}")
            
            # Save stats
            with open('simple_bot_stats.json', 'w') as f:
                json.dump(stats, f, indent=2, default=str)
            print("📊 Statistics saved to simple_bot_stats.json")
            
        else:
            print("❌ Automation failed")
    
    except KeyboardInterrupt:
        print("\n⏹️  Automation stopped by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    finally:
        if bot:
            bot.close()

if __name__ == "__main__":
    main() 