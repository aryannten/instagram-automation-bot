# Instagram Social Media Automation Bot

A comprehensive Python-based Instagram automation tool that can scroll through posts, like them, follow users, comment, and perform other social media actions safely and ethically.

## ⚠️ Important Disclaimer

This tool is for educational purposes only. Please ensure you comply with Instagram's Terms of Service and use this responsibly. Over-automation can lead to account restrictions or bans. Use at your own risk.

## 🚀 Features

### Basic Features
- **Auto-scrolling**: Automatically scroll through Instagram feed
- **Auto-liking**: Like posts with configurable probability
- **Auto-following**: Follow users from feed or hashtags
- **Auto-commenting**: Comment on posts with customizable messages
- **Auto-saving**: Save posts to collections

### Advanced Features
- **Hashtag targeting**: Target specific hashtags for engagement
- **User targeting**: Target specific users for following/engagement
- **Analytics**: Comprehensive reporting and statistics
- **Human-like behavior**: Random delays and natural interaction patterns
- **Error handling**: Robust error handling and recovery

## 📋 Requirements

- Python 3.7+
- Chrome browser
- Instagram account
- Stable internet connection

## 🛠️ Installation

1. **Clone this repository**
   ```bash
   git clone https://github.com/yourusername/instagram-automation-bot.git
   cd instagram-automation-bot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your credentials**
   - Copy `env_example.txt` to `.env`
   - Add your Instagram credentials:
   ```
   INSTAGRAM_USERNAME=your_username
   INSTAGRAM_PASSWORD=your_password
   ```

## 🎯 Usage

### Basic Usage

```bash
# Run basic scroll and like automation
python main.py --action scroll_like --duration 30

# Follow users
python main.py --action follow --max-follows 20

# Comment on posts
python main.py --action comment --max-comments 10

# Run all actions
python main.py --action all --duration 60

# Run in headless mode
python main.py --action scroll_like --headless
```

### Advanced Usage

```python
from advanced_bot import AdvancedInstagramBot

# Create advanced bot instance
bot = AdvancedInstagramBot()

# Run hashtag targeting
hashtags = ['photography', 'travel', 'food']
bot.run_advanced_automation(
    hashtags=hashtags,
    target_users=['user1', 'user2', 'user3'],
    duration_minutes=60
)

# Generate analytics report
report = bot.generate_analytics_report()
```

### Command Line Options

- `--action`: Type of automation (scroll_like, follow, comment, save, all)
- `--max-follows`: Maximum number of users to follow
- `--max-comments`: Maximum number of comments to post
- `--max-saves`: Maximum number of posts to save
- `--duration`: Duration to run automation in minutes
- `--headless`: Run browser in headless mode

## ⚙️ Configuration

Edit `config.py` to customize:

- **Timing settings**: Delays between actions
- **Limits**: Maximum posts to like, scrolls, etc.
- **Probability**: Like probability (0.0 to 1.0)
- **Browser settings**: Headless mode, timeouts
- **Selectors**: CSS selectors for Instagram elements

## 📊 Analytics and Reporting

The bot generates several reports:

- **bot_stats.json**: Session statistics
- **analytics_report.json**: Detailed analytics (advanced bot)
- **engagement_data.csv**: Raw engagement data (advanced bot)
- **instagram_bot.log**: Detailed logs

## 🔧 Customization

### Adding Custom Comments

```python
# In instagram_bot.py, modify the comment_on_posts method
comments = [
    "Great post! 👍",
    "Amazing! 🔥", 
    "Love this! ❤️",
    "Awesome! 😍",
    "Your content is inspiring! ✨"
]
```

### Custom Hashtag Targeting

```python
# Define your target hashtags
target_hashtags = [
    'photography',
    'travel',
    'food',
    'fitness',
    'fashion',
    'art',
    'nature'
]
```

### Adjusting Timing

```python
# In config.py, modify timing settings
SCROLL_PAUSE_TIME = 2  # Seconds between scrolls
LIKE_PAUSE_TIME = 1    # Seconds after liking
BETWEEN_ACTIONS_PAUSE = 3  # Seconds between different actions
```

## 🛡️ Safety Features

- **Random delays**: Prevents detection as bot
- **Human-like behavior**: Natural interaction patterns
- **Error handling**: Graceful handling of failures
- **Rate limiting**: Configurable limits to prevent over-automation
- **User agent rotation**: Different browser signatures

## 📝 Logging

The bot provides comprehensive logging:

- **Console output**: Real-time status updates
- **Log file**: Detailed logs saved to `instagram_bot.log`
- **Statistics**: Session statistics saved to `bot_stats.json`

## 🚨 Troubleshooting

### Common Issues

1. **Login fails**
   - Check credentials in `.env` file
   - Ensure 2FA is disabled or handled properly
   - Try running without headless mode first

2. **Elements not found**
   - Instagram may have updated their HTML structure
   - Update selectors in `config.py`
   - Check for popup dialogs

3. **Browser issues**
   - Update Chrome browser
   - Clear browser cache and cookies
   - Check internet connection

4. **Rate limiting**
   - Reduce automation frequency
   - Increase delays between actions
   - Use fewer actions per session

### Debug Mode

Run with verbose logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📈 Best Practices

1. **Start slow**: Begin with low limits and gradually increase
2. **Monitor activity**: Check logs and statistics regularly
3. **Vary timing**: Use random delays to appear more human
4. **Respect limits**: Don't exceed Instagram's rate limits
5. **Regular breaks**: Give your account rest periods
6. **Quality over quantity**: Focus on meaningful engagement

## 🔄 Updates and Maintenance

- **Regular updates**: Instagram frequently changes their interface
- **Selector updates**: May need to update CSS selectors
- **Feature additions**: New features may be added over time
- **Bug fixes**: Report issues for fixes

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## ⚠️ Disclaimer

This project is for educational purposes only. Please ensure you comply with Instagram's Terms of Service and use this responsibly. Over-automation can lead to account restrictions or bans. Use at your own risk.

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

aryannyadav09@gmail.com

For issues and questions:

1. Check the troubleshooting section
2. Review the logs for error details
3. Create an issue with detailed information
4. Include your configuration and error messages

---

**Remember**: Use this tool responsibly and in compliance with Instagram's Terms of Service. Over-automation can lead to account restrictions. 