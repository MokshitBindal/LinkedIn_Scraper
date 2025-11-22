# filepath: /linkedin-scraper/linkedin-scraper/src/utils/config.py

import os
from pathlib import Path
import yaml
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent.parent

# Load config from YAML file
config_path = PROJECT_ROOT / "config" / "config.yaml"
config = {}
if config_path.exists():
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f) or {}

# LinkedIn Credentials (for linkedin-api library)
LINKEDIN_EMAIL = os.getenv('LINKEDIN_EMAIL', '')
LINKEDIN_PASSWORD = os.getenv('LINKEDIN_PASSWORD', '')

# Official API credentials (optional - for future use)
API_KEY = os.getenv('LINKEDIN_API_KEY', config.get('api_key', ''))
API_SECRET = os.getenv('LINKEDIN_API_SECRET', config.get('api_secret', ''))
LINKEDIN_API_URL = "https://api.linkedin.com/v2/"

# Scraping Configuration
SCRAPER_USER_AGENT = config.get('scraping_options', {}).get(
    'user_agent',
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
TIMEOUT = config.get('scraping_options', {}).get('timeout', 10)
MAX_RETRIES = config.get('scraping_options', {}).get('max_retries', 3)
OUTPUT_FORMAT = config.get('output_format', 'json')

# Data directory
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)