from typing import Optional
import requests
from bs4 import BeautifulSoup
import time
from utils.config import SCRAPER_USER_AGENT, TIMEOUT, MAX_RETRIES
from utils.helpers import log_message, handle_error, validate_url, extract_public_id_from_url
from models.profile import Profile
from scraper.profile_parser import ProfileParser


class LinkedInScraper:
    """
    Web scraper for LinkedIn profiles
    Note: LinkedIn has strong anti-scraping measures. This may not work without authentication.
    Recommended to use LinkedInAPI instead for better results.
    """
    
    def __init__(self, use_session: bool = True):
        """
        Initialize the scraper
        
        Args:
            use_session: Whether to use a requests session for connection pooling
        """
        self.session = requests.Session() if use_session else requests
        self.parser = ProfileParser()
        self.headers = {
            'User-Agent': SCRAPER_USER_AGENT,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }

    def scrape_profile(self, url: str) -> Optional[Profile]:
        """
        Scrape a LinkedIn profile
        
        Args:
            url: LinkedIn profile URL
            
        Returns:
            Profile object with scraped data or None if failed
        """
        # Validate URL
        if not validate_url(url):
            log_message(f"Invalid LinkedIn URL: {url}", "error")
            return None
        
        public_id = extract_public_id_from_url(url)
        log_message(f"Scraping profile: {public_id}")
        
        # Try to fetch the profile
        html_content = self._fetch_page(url)
        
        if not html_content:
            log_message("Failed to fetch profile page", "error")
            return None
        
        # Check if we're being blocked
        if self._is_blocked(html_content):
            log_message(
                "LinkedIn is blocking the scraper. Consider using the API method instead.",
                "warning"
            )
            return None
        
        # Parse the HTML
        profile = self.parser.parse_html_profile(html_content)
        
        if profile:
            profile.profile_url = url
            profile.public_id = public_id
        
        return profile

    def _fetch_page(self, url: str, retry_count: int = 0) -> Optional[str]:
        """
        Fetch a page with retry logic
        
        Args:
            url: URL to fetch
            retry_count: Current retry attempt
            
        Returns:
            HTML content or None if failed
        """
        try:
            log_message(f"Fetching: {url}")
            response = self.session.get(
                url,
                headers=self.headers,
                timeout=TIMEOUT,
                allow_redirects=True
            )
            
            # Check status code
            if response.status_code == 200:
                return response.text
            elif response.status_code == 429:  # Too many requests
                if retry_count < MAX_RETRIES:
                    wait_time = (retry_count + 1) * 5
                    log_message(f"Rate limited. Waiting {wait_time}s before retry...", "warning")
                    time.sleep(wait_time)
                    return self._fetch_page(url, retry_count + 1)
                else:
                    log_message("Max retries reached", "error")
                    return None
            elif response.status_code == 404:
                log_message("Profile not found (404)", "error")
                return None
            else:
                log_message(f"HTTP {response.status_code}: {response.reason}", "error")
                return None
                
        except requests.Timeout:
            if retry_count < MAX_RETRIES:
                log_message(f"Timeout. Retrying... ({retry_count + 1}/{MAX_RETRIES})", "warning")
                time.sleep(2)
                return self._fetch_page(url, retry_count + 1)
            else:
                log_message("Request timed out after max retries", "error")
                return None
                
        except requests.RequestException as e:
            handle_error(e, "Request failed")
            return None

    def _is_blocked(self, html_content: str) -> bool:
        """
        Check if we're being blocked by LinkedIn
        
        Args:
            html_content: HTML content to check
            
        Returns:
            True if blocked, False otherwise
        """
        # Check for common blocking indicators
        blocking_indicators = [
            'authwall',
            'checkpoint',
            'verify you\'re a human',
            'captcha',
            'security check',
        ]
        
        content_lower = html_content.lower()
        return any(indicator in content_lower for indicator in blocking_indicators)

    def authenticate(self, email: str, password: str) -> bool:
        """
        Authenticate with LinkedIn (basic implementation)
        Note: This is complex and may violate LinkedIn's TOS
        Consider using the linkedin-api library instead
        
        Args:
            email: LinkedIn email
            password: LinkedIn password
            
        Returns:
            True if successful, False otherwise
        """
        log_message(
            "Direct authentication not implemented. Use LinkedInAPI class instead.",
            "warning"
        )
        return False

    def handle_errors(self, error: Exception) -> None:
        """Handle scraping errors"""
        handle_error(error, "Scraping error")