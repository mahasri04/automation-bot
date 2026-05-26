# Configuration file for API keys and settings

# Optional: Serper API for better Google search results
# Get your API key from: https://serper.dev
# Set this in Render environment variables as SERPER_API_KEY
SERPER_API_KEY = None  # Will be loaded from environment variable

# Optional: OpenAI API for AI-generated personalized emails
# Get your API key from: https://platform.openai.com
# Set this in Render environment variables as OPENAI_API_KEY
OPENAI_API_KEY = None  # Will be loaded from environment variable

# Optional: Telegram Bot for notifications
# Get your bot token from: https://t.me/BotFather
# Set this in Render environment variables as TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID
TELEGRAM_BOT_TOKEN = None  # Will be loaded from environment variable
TELEGRAM_CHAT_ID = None  # Will be loaded from environment variable

# Email sending configuration
MAX_EMAILS_PER_RUN = 20  # IMPORTANT: Start with 20 to avoid spam flags
DELAY_BETWEEN_EMAILS = 10  # Seconds to wait between sending emails (increased for safety)

# Scraping configuration
MAX_LINKS_PER_QUERY = 10  # Maximum links to check per search query
REQUEST_TIMEOUT = 10  # Seconds to wait for page response
DELAY_BETWEEN_REQUESTS = 5  # Seconds between page requests (increased to avoid blocking)
DELAY_BETWEEN_QUERIES = 5  # Seconds between search queries (increased to avoid blocking)

# Database configuration
DATABASE_NAME = "sent_jobs.db"

# Schedule configuration
SCHEDULE_TIME = "09:00"  # Time to run daily (24-hour format)

# Target locations for job search
TARGET_LOCATIONS = [
    "Bangalore",
    "Chennai",
    "Coimbatore",
    "Remote"
]

# Target roles for job search
TARGET_ROLES = [
    "AI Intern",
    "ML Intern",
    "Machine Learning Intern",
    "DevOps Intern",
    "Backend Developer Intern",
    "GenAI Intern",
    "Generative AI Intern",
    "Cloud Intern",
    "Python Developer Intern"
]

# Email filtering - blocked keywords
BLOCKED_KEYWORDS = [
    "noreply",
    "no-reply",
    "donotreply",
    "support",
    "help",
    "privacy",
    "terms",
    "legal",
    "media",
    "press",
    "marketing",
    "sales",
    "info",
    "hello",
    "contact",
    "admin",
    "webmaster",
    "postmaster"
]

# Logging configuration
LOG_FILE = "bot.log"
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL

# Load environment variables
import os

if os.getenv("SERPER_API_KEY"):
    SERPER_API_KEY = os.getenv("SERPER_API_KEY")

if os.getenv("OPENAI_API_KEY"):
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if os.getenv("TELEGRAM_BOT_TOKEN"):
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if os.getenv("TELEGRAM_CHAT_ID"):
    TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Made with Bob
