import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

import pytest
from unittest.mock import Mock, patch, MagicMock
from api.linkedin_api import LinkedInAPI
from models.profile import Profile


class TestLinkedInAPI:
    """Test cases for LinkedInAPI"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.email = "test@example.com"
        self.password = "test_password"
        self.api = LinkedInAPI(self.email, self.password)
    
    def test_api_initialization(self):
        """Test API initializes with credentials"""
        assert self.api.email == self.email
        assert self.api.password == self.password
        assert self.api._authenticated is False
        assert self.api.api is None
    
    def test_api_initialization_without_credentials(self):
        """Test API can be initialized without credentials"""
        api = LinkedInAPI()
        assert api.email is None
        assert api.password is None
    
    @patch('api.linkedin_api.Linkedin')
    def test_authenticate_success(self, mock_linkedin):
        """Test successful authentication"""
        # Mock the Linkedin class
        mock_linkedin.return_value = MagicMock()
        
        result = self.api.authenticate()
        
        assert result is True
        assert self.api._authenticated is True
        assert self.api.api is not None
        mock_linkedin.assert_called_once_with(self.email, self.password)
    
    def test_authenticate_no_credentials(self):
        """Test authentication fails without credentials"""
        api = LinkedInAPI()
        result = api.authenticate()
        
        assert result is False
        assert api._authenticated is False
    
    @patch('api.linkedin_api.Linkedin')
    def test_authenticate_failure(self, mock_linkedin):
        """Test authentication handles exceptions"""
        # Make authentication raise an exception
        mock_linkedin.side_effect = Exception("Authentication failed")
        
        result = self.api.authenticate()
        
        assert result is False
        assert self.api._authenticated is False
    
    @patch('api.linkedin_api.Linkedin')
    def test_fetch_profile_with_url(self, mock_linkedin):
        """Test fetching profile with URL"""
        # Setup mock
        mock_api_instance = MagicMock()
        mock_linkedin.return_value = mock_api_instance
        
        mock_profile_data = {
            'firstName': 'John',
            'lastName': 'Doe',
            'headline': 'Software Engineer',
            'locationName': 'San Francisco',
            'summary': 'Experienced developer',
            'experience': [],
            'education': [],
            'skills': []
        }
        mock_api_instance.get_profile.return_value = mock_profile_data
        
        # Authenticate first
        self.api.authenticate()
        
        # Fetch profile
        url = "https://www.linkedin.com/in/john-doe/"
        profile = self.api.fetch_profile_data(url)
        
        assert profile is not None
        assert isinstance(profile, Profile)
        assert profile.name == "John Doe"
        assert profile.headline == "Software Engineer"
        assert profile.public_id == "john-doe"
    
    @patch('api.linkedin_api.Linkedin')
    def test_fetch_profile_not_authenticated(self, mock_linkedin):
        """Test fetch profile attempts authentication if not authenticated"""
        mock_api_instance = MagicMock()
        mock_linkedin.return_value = mock_api_instance
        
        mock_profile_data = {
            'firstName': 'Jane',
            'lastName': 'Smith',
            'headline': 'Data Scientist'
        }
        mock_api_instance.get_profile.return_value = mock_profile_data
        
        # Don't authenticate first - should auto-authenticate
        profile = self.api.fetch_profile_data("jane-smith")
        
        # Should have attempted authentication
        mock_linkedin.assert_called_once()
    
    def test_parse_profile_data(self):
        """Test parsing raw profile data"""
        raw_data = {
            'firstName': 'Test',
            'lastName': 'User',
            'headline': 'Engineer',
            'summary': 'Test summary',
            'locationName': 'New York',
            'geoCountryName': 'USA',
            'entityUrn': 'urn:li:person:123',
            'industryName': 'Technology',
            'experience': [
                {
                    'title': 'Software Engineer',
                    'companyName': 'Tech Corp',
                    'locationName': 'Remote',
                    'timePeriod': {
                        'startDate': {'year': 2020, 'month': 1},
                        'endDate': {'year': 2023, 'month': 12}
                    }
                }
            ],
            'education': [
                {
                    'schoolName': 'University',
                    'degreeName': 'BS',
                    'fieldOfStudy': 'Computer Science'
                }
            ],
            'skills': [
                {'name': 'Python'},
                {'name': 'JavaScript'}
            ],
            'languages': [
                {'name': 'English'}
            ]
        }
        
        profile = self.api._parse_profile_data(raw_data, 'test-user')
        
        assert profile.name == "Test User"
        assert profile.first_name == "Test"
        assert profile.last_name == "User"
        assert profile.headline == "Engineer"
        assert profile.location == "New York"
        assert profile.country == "USA"
        assert len(profile.experiences) == 1
        assert profile.experiences[0].title == "Software Engineer"
        assert len(profile.education) == 1
        assert profile.education[0].school == "University"
        assert len(profile.skills) == 2
        assert 'Python' in profile.skills
        assert len(profile.languages) == 1


if __name__ == '__main__':
    pytest.main([__file__, '-v'])