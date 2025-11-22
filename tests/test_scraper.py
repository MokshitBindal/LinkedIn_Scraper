import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

import pytest
from scraper.linkedin_scraper import LinkedInScraper
from scraper.profile_parser import ProfileParser
from utils.helpers import validate_url, extract_public_id_from_url
from models.profile import Profile, Experience, Education


class TestLinkedInScraper:
    """Test cases for LinkedInScraper"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.scraper = LinkedInScraper()
        self.parser = ProfileParser()
    
    def test_scraper_initialization(self):
        """Test scraper initializes correctly"""
        assert self.scraper is not None
        assert self.scraper.parser is not None
        assert self.scraper.headers is not None
    
    def test_validate_url_valid(self):
        """Test URL validation with valid URLs"""
        valid_urls = [
            "https://www.linkedin.com/in/john-doe/",
            "https://linkedin.com/in/jane-smith",
            "http://www.linkedin.com/in/test-user/",
        ]
        for url in valid_urls:
            assert validate_url(url), f"Valid URL failed: {url}"
    
    def test_validate_url_invalid(self):
        """Test URL validation with invalid URLs"""
        invalid_urls = [
            "https://google.com",
            "linkedin.com/in/user",
            "https://linkedin.com/company/test",
            "not a url",
        ]
        for url in invalid_urls:
            assert not validate_url(url), f"Invalid URL passed: {url}"
    
    def test_extract_public_id(self):
        """Test extracting public ID from URL"""
        url = "https://www.linkedin.com/in/john-doe/"
        public_id = extract_public_id_from_url(url)
        assert public_id == "john-doe"
        
        url2 = "https://linkedin.com/in/jane-smith"
        public_id2 = extract_public_id_from_url(url2)
        assert public_id2 == "jane-smith"
    
    def test_parse_profile_data(self):
        """Test profile data parsing"""
        sample_data = {
            'name': 'John Doe',
            'headline': 'Software Engineer',
            'experience': [],
            'education': [],
            'skills': ['Python', 'JavaScript'],
            'location': 'San Francisco, CA',
            'summary': 'Experienced developer'
        }
        parsed_data = self.parser.parse_profile(sample_data)
        
        assert parsed_data['name'] == 'John Doe'
        assert parsed_data['headline'] == 'Software Engineer'
        assert 'Python' in parsed_data['skills']
        assert parsed_data['location'] == 'San Francisco, CA'


class TestProfileParser:
    """Test cases for ProfileParser"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.parser = ProfileParser()
    
    def test_parser_initialization(self):
        """Test parser initializes correctly"""
        assert self.parser is not None
    
    def test_clean_text(self):
        """Test text cleaning functionality"""
        text = "  Multiple   spaces   "
        cleaned = self.parser.clean_text(text)
        assert cleaned == "Multiple spaces"
        
        assert self.parser.clean_text(None) is None
        assert self.parser.clean_text("") is None
        assert self.parser.clean_text("   ") is None


class TestProfileModel:
    """Test cases for Profile model"""
    
    def test_profile_creation(self):
        """Test creating a Profile instance"""
        profile = Profile(
            name="John Doe",
            headline="Software Engineer",
            location="San Francisco, CA"
        )
        
        assert profile.name == "John Doe"
        assert profile.headline == "Software Engineer"
        assert profile.location == "San Francisco, CA"
        assert isinstance(profile.experiences, list)
        assert isinstance(profile.education, list)
    
    def test_profile_to_dict(self):
        """Test converting Profile to dictionary"""
        profile = Profile(
            name="Jane Smith",
            headline="Data Scientist",
            skills=["Python", "ML", "Statistics"]
        )
        
        profile_dict = profile.to_dict()
        
        assert isinstance(profile_dict, dict)
        assert profile_dict['name'] == "Jane Smith"
        assert profile_dict['headline'] == "Data Scientist"
        assert len(profile_dict['skills']) == 3
    
    def test_profile_to_json(self):
        """Test converting Profile to JSON"""
        profile = Profile(
            name="Test User",
            headline="Engineer"
        )
        
        json_str = profile.to_json()
        
        assert isinstance(json_str, str)
        assert '"name": "Test User"' in json_str
        assert '"headline": "Engineer"' in json_str
    
    def test_experience_creation(self):
        """Test creating Experience instance"""
        exp = Experience(
            title="Software Engineer",
            company="Tech Corp",
            location="Remote",
            start_date={'year': 2020, 'month': 1}
        )
        
        assert exp.title == "Software Engineer"
        assert exp.company == "Tech Corp"
        assert exp.location == "Remote"
        assert exp.start_date['year'] == 2020
    
    def test_education_creation(self):
        """Test creating Education instance"""
        edu = Education(
            school="University of Example",
            degree="Bachelor of Science",
            field_of_study="Computer Science"
        )
        
        assert edu.school == "University of Example"
        assert edu.degree == "Bachelor of Science"
        assert edu.field_of_study == "Computer Science"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])