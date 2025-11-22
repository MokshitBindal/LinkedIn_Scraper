import re
import logging
from typing import Optional, Dict, Any
from datetime import datetime
from urllib.parse import urlparse, parse_qs

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def log_message(message: str, level: str = "info") -> None:
    """Log a message with the specified level"""
    if level.lower() == "error":
        logger.error(message)
    elif level.lower() == "warning":
        logger.warning(message)
    elif level.lower() == "debug":
        logger.debug(message)
    else:
        logger.info(message)


def format_data(data: Dict[str, Any]) -> Dict[str, str]:
    """Format data dictionary to string values"""
    return {key: str(value) for key, value in data.items()}


def validate_url(url: str) -> bool:
    """
    Validate if the URL is a valid LinkedIn profile URL
    Supports various LinkedIn URL formats:
    - https://www.linkedin.com/in/username/
    - https://linkedin.com/in/username
    - http://www.linkedin.com/in/username
    """
    pattern = r'^https?://(www\.)?linkedin\.com/in/[\w\-]+/?(\?.*)?$'
    return bool(re.match(pattern, url))


def extract_public_id_from_url(url: str) -> Optional[str]:
    """
    Extract the public identifier (username) from a LinkedIn profile URL
    Example: https://www.linkedin.com/in/john-doe/ -> john-doe
    """
    if not validate_url(url):
        return None
    
    pattern = r'linkedin\.com/in/([\w\-]+)'
    match = re.search(pattern, url)
    return match.group(1) if match else None


def handle_error(error: Exception, context: str = "") -> None:
    """Handle and log errors with context"""
    error_msg = f"{context}: {str(error)}" if context else str(error)
    logger.error(error_msg)


def sanitize_filename(filename: str) -> str:
    """
    Sanitize a string to be used as a filename
    Remove or replace invalid characters
    """
    # Remove invalid filename characters
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    # Replace spaces with underscores
    filename = filename.replace(' ', '_')
    # Limit length
    if len(filename) > 200:
        filename = filename[:200]
    return filename


def generate_output_filename(profile_name: str, format: str = "json") -> str:
    """Generate a timestamped filename for saving profile data"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = sanitize_filename(profile_name)
    return f"{safe_name}_{timestamp}.{format}"


def parse_linkedin_date(date_dict: Optional[Dict[str, int]]) -> Optional[str]:
    """
    Convert LinkedIn date dictionary to readable string
    Example: {'year': 2020, 'month': 1} -> "January 2020"
    """
    if not date_dict:
        return None
    
    year = date_dict.get('year')
    month = date_dict.get('month')
    
    if not year:
        return None
    
    if month:
        month_names = [
            'January', 'February', 'March', 'April', 'May', 'June',
            'July', 'August', 'September', 'October', 'November', 'December'
        ]
        month_name = month_names[month - 1] if 1 <= month <= 12 else ''
        return f"{month_name} {year}"
    
    return str(year)


def calculate_duration(start_date: Optional[Dict[str, int]], 
                       end_date: Optional[Dict[str, int]]) -> Optional[str]:
    """Calculate duration between two dates"""
    if not start_date:
        return None
    
    start_year = start_date.get('year', 0)
    start_month = start_date.get('month', 1)
    
    if end_date:
        end_year = end_date.get('year', 0)
        end_month = end_date.get('month', 1)
    else:
        # Still working - use current date
        now = datetime.now()
        end_year = now.year
        end_month = now.month
    
    total_months = (end_year - start_year) * 12 + (end_month - start_month)
    years = total_months // 12
    months = total_months % 12
    
    if years > 0 and months > 0:
        return f"{years} yr{'s' if years > 1 else ''} {months} mo{'s' if months > 1 else ''}"
    elif years > 0:
        return f"{years} yr{'s' if years > 1 else ''}"
    else:
        return f"{months} mo{'s' if months > 1 else ''}"