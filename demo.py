#!/usr/bin/env python3
"""
Instagram Bot Demo Script
Demonstrates various features and usage patterns of the Instagram automation bot
"""

import time
import logging
from instagram_bot import InstagramBot
from advanced_bot import AdvancedInstagramBot
from scheduler import InstagramScheduler
from config import Config

def setup_logging():
    """Set up logging for the demo"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('demo.log'),
            logging.StreamHandler()
        ]
    )

def demo_basic_bot():
    """Demonstrate basic bot functionality"""
    print("\n" + "="*50)
    print("🚀 DEMO: Basic Instagram Bot")
    print("="*50)
    
    bot = InstagramBot()
    
    try:
        # Run basic automation
        success = bot.run_automation(['scroll', 'like'])
        
        if success:
            stats = bot.get_stats()
            print(f"✅ Basic automation completed!")
            print(f"📊 Posts liked: {stats['posts_liked']}")
            print(f"📊 Posts scrolled: {stats['posts_scrolled']}")
        else:
            print("❌ Basic automation failed")
    
    except Exception as e:
        print(f"❌ Error in basic demo: {e}")
    finally:
        bot.close()

def demo_advanced_bot():
    """Demonstrate advanced bot functionality"""
    print("\n" + "="*50)
    print("🚀 DEMO: Advanced Instagram Bot")
    print("="*50)
    
    bot = AdvancedInstagramBot()
    
    try:
        # Define target hashtags and users
        hashtags = ['photography', 'travel', 'food']
        target_users = ['natgeo', 'travelandleisure', 'foodnetwork']
        
        # Run advanced automation
        success = bot.run_advanced_automation(
            hashtags=hashtags,
            target_users=target_users,
            duration_minutes=30
        )
        
        if success:
            # Generate analytics report
            report = bot.generate_analytics_report()
            print(f"✅ Advanced automation completed!")
            print(f"📊 Total engagements: {report['total_engagements']}")
            print(f"📊 Engagement breakdown: {report['engagement_breakdown']}")
        else:
            print("❌ Advanced automation failed")
    
    except Exception as e:
        print(f"❌ Error in advanced demo: {e}")
    finally:
        bot.close()

def demo_hashtag_targeting():
    """Demonstrate hashtag targeting"""
    print("\n" + "="*50)
    print("🚀 DEMO: Hashtag Targeting")
    print("="*50)
    
    bot = AdvancedInstagramBot()
    
    try:
        hashtag = 'photography'
        print(f"🎯 Targeting hashtag: #{hashtag}")
        
        # Like posts from hashtag
        success = bot.like_hashtag_posts(hashtag, max_posts=10)
        if success:
            print(f"✅ Liked posts from #{hashtag}")
        
        # Follow users from hashtag
        success = bot.follow_hashtag_users(hashtag, max_follows=5)
        if success:
            print(f"✅ Followed users from #{hashtag}")
    
    except Exception as e:
        print(f"❌ Error in hashtag demo: {e}")
    finally:
        bot.close()

def demo_user_targeting():
    """Demonstrate user targeting"""
    print("\n" + "="*50)
    print("🚀 DEMO: User Targeting")
    print("="*50)
    
    bot = AdvancedInstagramBot()
    
    try:
        target_users = ['natgeo', 'travelandleisure']
        print(f"🎯 Targeting users: {target_users}")
        
        # Follow specific users
        success = bot.target_specific_users(target_users, action='follow')
        if success:
            print(f"✅ Followed target users")
        
        # Like posts from specific users
        success = bot.target_specific_users(target_users, action='like_posts')
        if success:
            print(f"✅ Liked posts from target users")
    
    except Exception as e:
        print(f"❌ Error in user targeting demo: {e}")
    finally:
        bot.close()

def demo_scheduler():
    """Demonstrate scheduler functionality"""
    print("\n" + "="*50)
    print("🚀 DEMO: Scheduler")
    print("="*50)
    
    scheduler = InstagramScheduler(use_advanced_bot=True)
    
    try:
        # Schedule a one-time job
        print("⏰ Running one-time hashtag campaign...")
        scheduler.run_once('hashtag_campaign', 
                          hashtags=['photography'], 
                          max_posts=5, 
                          max_follows=3)
        
        print("✅ One-time job completed")
    
    except Exception as e:
        print(f"❌ Error in scheduler demo: {e}")

def demo_custom_configuration():
    """Demonstrate custom configuration"""
    print("\n" + "="*50)
    print("🚀 DEMO: Custom Configuration")
    print("="*50)
    
    # Temporarily modify configuration
    original_like_prob = Config.LIKE_PROBABILITY
    original_max_posts = Config.MAX_POSTS_TO_LIKE
    
    try:
        # Set custom configuration
        Config.LIKE_PROBABILITY = 0.5  # 50% chance to like
        Config.MAX_POSTS_TO_LIKE = 10  # Limit to 10 posts
        
        print(f"⚙️  Custom configuration:")
        print(f"   Like probability: {Config.LIKE_PROBABILITY}")
        print(f"   Max posts to like: {Config.MAX_POSTS_TO_LIKE}")
        
        bot = InstagramBot()
        success = bot.run_automation(['scroll', 'like'])
        
        if success:
            stats = bot.get_stats()
            print(f"✅ Custom automation completed!")
            print(f"📊 Posts liked: {stats['posts_liked']}")
        else:
            print("❌ Custom automation failed")
        
        bot.close()
    
    except Exception as e:
        print(f"❌ Error in custom config demo: {e}")
    finally:
        # Restore original configuration
        Config.LIKE_PROBABILITY = original_like_prob
        Config.MAX_POSTS_TO_LIKE = original_max_posts

def demo_error_handling():
    """Demonstrate error handling"""
    print("\n" + "="*50)
    print("🚀 DEMO: Error Handling")
    print("="*50)
    
    bot = InstagramBot()
    
    try:
        # Try to run automation with invalid credentials
        print("🧪 Testing error handling with invalid credentials...")
        
        # Temporarily set invalid credentials
        original_username = Config.INSTAGRAM_USERNAME
        Config.INSTAGRAM_USERNAME = "invalid_username"
        
        success = bot.run_automation(['scroll', 'like'])
        
        if not success:
            print("✅ Error handling working correctly - login failed as expected")
        else:
            print("❌ Error handling failed - login succeeded unexpectedly")
    
    except Exception as e:
        print(f"✅ Error caught and handled: {e}")
    finally:
        # Restore original credentials
        Config.INSTAGRAM_USERNAME = original_username
        bot.close()

def main():
    """Run all demos"""
    print("🎬 Instagram Bot Demo Suite")
    print("This demo will showcase various features of the Instagram automation bot")
    print("Make sure you have set up your credentials in the .env file")
    print("\nPress Enter to continue...")
    input()
    
    setup_logging()
    
    # Check if credentials are set
    if not Config.INSTAGRAM_USERNAME or not Config.INSTAGRAM_PASSWORD:
        print("❌ Error: Instagram credentials not found!")
        print("Please create a .env file with your Instagram credentials:")
        print("INSTAGRAM_USERNAME=your_username")
        print("INSTAGRAM_PASSWORD=your_password")
        return
    
    demos = [
        ("Basic Bot", demo_basic_bot),
        ("Advanced Bot", demo_advanced_bot),
        ("Hashtag Targeting", demo_hashtag_targeting),
        ("User Targeting", demo_user_targeting),
        ("Scheduler", demo_scheduler),
        ("Custom Configuration", demo_custom_configuration),
        ("Error Handling", demo_error_handling)
    ]
    
    for demo_name, demo_func in demos:
        try:
            print(f"\n🎯 Running demo: {demo_name}")
            demo_func()
            print(f"✅ {demo_name} demo completed")
            
            # Ask user if they want to continue
            if demo_name != demos[-1][0]:  # Not the last demo
                print("\nPress Enter to continue to next demo, or 'q' to quit...")
                user_input = input().strip().lower()
                if user_input == 'q':
                    break
                
        except KeyboardInterrupt:
            print("\n⏹️  Demo interrupted by user")
            break
        except Exception as e:
            print(f"❌ Error in {demo_name} demo: {e}")
            continue
    
    print("\n🎉 Demo suite completed!")
    print("📊 Check the generated files:")
    print("   - bot_stats.json (session statistics)")
    print("   - analytics_report.json (detailed analytics)")
    print("   - engagement_data.csv (raw engagement data)")
    print("   - demo.log (demo execution logs)")

if __name__ == "__main__":
    main() 