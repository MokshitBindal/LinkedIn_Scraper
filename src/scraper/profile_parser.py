from typing import Dict, Any, List, Optional
from bs4 import BeautifulSoup
from models.profile import Profile, Experience, Education
from utils.helpers import log_message
import re


class ProfileParser:
    """Parser for extracting profile data from HTML or API responses"""
    
    def parse_profile(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract relevant information from the scraped data
        
        Args:
            data: Raw profile data (can be from API or HTML parsing)
            
        Returns:
            Parsed profile information dictionary
        """
        profile_info = {}
        
        # Example parsing logic (to be customized based on actual data structure)
        profile_info['name'] = data.get('name')
        profile_info['headline'] = data.get('headline')
        profile_info['experience'] = data.get('experience', [])
        profile_info['education'] = data.get('education', [])
        profile_info['skills'] = data.get('skills', [])
        profile_info['location'] = data.get('location')
        profile_info['summary'] = data.get('summary')
        
        return profile_info
    
    def parse_html_profile(self, html_content: str) -> Optional[Profile]:
        """
        Parse LinkedIn profile from HTML content
        Note: This is limited due to LinkedIn's anti-scraping measures
        
        Args:
            html_content: Raw HTML content of the profile page
            
        Returns:
            Profile object or None if parsing fails
        """
        try:
            soup = BeautifulSoup(html_content, 'lxml')
            
            # Extract basic information (LinkedIn structure changes frequently)
            name = self._extract_name(soup)
            headline = self._extract_headline(soup)
            location = self._extract_location(soup)
            summary = self._extract_summary(soup)
            
            profile = Profile(
                name=name,
                headline=headline,
                location=location,
                summary=summary,
            )
            
            log_message("Successfully parsed HTML profile (limited data)")
            return profile
            
        except Exception as e:
            log_message(f"Failed to parse HTML profile: {str(e)}", "error")
            return None
    
    def _extract_name(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract name from HTML"""
        # Try different selectors that LinkedIn might use
        selectors = [
            'h1.text-heading-xlarge',
            'h1.inline.t-24.v-align-middle',
            'div.pv-text-details__left-panel h1',
        ]
        
        for selector in selectors:
            element = soup.select_one(selector)
            if element:
                return element.get_text(strip=True)
        
        return None
    
    def _extract_headline(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract headline from HTML"""
        selectors = [
            'div.text-body-medium',
            'div.pv-text-details__left-panel div.text-body-medium',
            'h2.mt1.t-18.t-black.t-normal',
        ]
        
        for selector in selectors:
            element = soup.select_one(selector)
            if element:
                return element.get_text(strip=True)
        
        return None
    
    def _extract_location(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract location from HTML"""
        selectors = [
            'span.text-body-small.inline.t-black--light',
            'span.pv-text-details__left-panel span.text-body-small',
        ]
        
        for selector in selectors:
            element = soup.select_one(selector)
            if element:
                return element.get_text(strip=True)
        
        return None
    
    def _extract_summary(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract about/summary section from HTML"""
        selectors = [
            'div.pv-about-section div.pv-about__summary-text',
            'section.artdeco-card div.display-flex.ph5.pv3',
        ]
        
        for selector in selectors:
            element = soup.select_one(selector)
            if element:
                return element.get_text(strip=True)
        
        return None
    
    def clean_text(self, text: Optional[str]) -> Optional[str]:
        """Clean and normalize text"""
        if not text:
            return None
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        text = text.strip()
        
        return text if text else None