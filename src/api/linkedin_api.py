from typing import Optional, Dict, Any
from linkedin_api import Linkedin
from utils.helpers import log_message, handle_error, extract_public_id_from_url
from models.profile import Profile, Experience, Education


class LinkedInAPI:
    """
    Wrapper for the unofficial linkedin-api library
    This uses your LinkedIn credentials to access profile data
    """
    
    def __init__(self, email: str = None, password: str = None):
        """
        Initialize the LinkedIn API client
        
        Args:
            email: LinkedIn account email
            password: LinkedIn account password
        """
        self.email = email
        self.password = password
        self.api = None
        self._authenticated = False

    def authenticate(self) -> bool:
        """
        Authenticate with LinkedIn using credentials
        
        Returns:
            bool: True if authentication successful, False otherwise
        """
        if not self.email or not self.password:
            log_message("LinkedIn credentials not provided", "error")
            return False
        
        try:
            log_message("Authenticating with LinkedIn...")
            self.api = Linkedin(self.email, self.password)
            self._authenticated = True
            log_message("Successfully authenticated with LinkedIn")
            return True
        except Exception as e:
            handle_error(e, "Authentication failed")
            self._authenticated = False
            return False

    def fetch_profile_data(self, profile_url: str) -> Optional[Profile]:
        """
        Fetch profile data from LinkedIn using the API
        
        Args:
            profile_url: LinkedIn profile URL or public ID
            
        Returns:
            Profile object with the scraped data or None if failed
        """
        if not self._authenticated:
            if not self.authenticate():
                return None
        
        try:
            # Extract public ID from URL if URL provided
            public_id = extract_public_id_from_url(profile_url)
            if not public_id:
                public_id = profile_url  # Assume it's already a public ID
            
            log_message(f"Fetching profile data for: {public_id}")
            
            # Fetch profile data using linkedin-api
            try:
                profile_data = self.api.get_profile(public_id)
            except KeyError as e:
                # This is a known issue with linkedin-api library when profile is not accessible
                log_message("Profile could not be accessed", "error")
                log_message("The profile might be:", "info")
                log_message("  - Private or restricted", "info")
                log_message("  - Non-existent", "info")
                log_message("  - Blocked for your account", "info")
                log_message(f"  (Technical: linkedin-api library KeyError: {str(e)})", "debug")
                return None
            
            if not profile_data:
                log_message("No profile data returned", "error")
                return None
            
            # Debug: log the type and keys we got
            print(f"[DEBUG] Profile data type: {type(profile_data)}")
            if isinstance(profile_data, dict):
                print(f"[DEBUG] Profile data keys: {list(profile_data.keys())}")
            else:
                print(f"[DEBUG] Profile data: {str(profile_data)[:200]}")
            
            # Check if the response is an error
            if isinstance(profile_data, dict):
                if 'message' in profile_data and 'status' in profile_data:
                    # This is an error response
                    error_msg = profile_data.get('message', 'Unknown error')
                    status = profile_data.get('status', 'Unknown status')
                    log_message(f"API Error ({status}): {error_msg}", "error")
                    return None
                
                # Check for common error indicators
                if 'error' in profile_data or 'errorCode' in profile_data:
                    error_msg = profile_data.get('error', profile_data.get('errorCode', 'Unknown error'))
                    log_message(f"API returned error: {error_msg}", "error")
                    return None
                
                # Check if profile has required fields
                if not profile_data.get('firstName') and not profile_data.get('lastName'):
                    log_message("Profile data incomplete or profile not found", "error")
                    log_message("The profile might be private or doesn't exist", "warning")
                    log_message(f"Available fields: {', '.join(list(profile_data.keys())[:15])}", "info")
                    return None
            
            # Parse and convert to Profile object
            profile = self._parse_profile_data(profile_data, public_id)
            log_message("Successfully fetched profile data")
            
            return profile
            
        except KeyError as e:
            import traceback
            log_message(f"Missing expected field in profile data: {str(e)}", "error")
            log_message("The profile might have restricted access or unusual structure", "warning")
            log_message(f"Traceback: {traceback.format_exc()}", "debug")
            return None
        except Exception as e:
            import traceback
            handle_error(e, f"Failed to fetch profile data for {profile_url}")
            log_message(f"Exception traceback: {traceback.format_exc()}", "debug")
            log_message("This could be due to:", "info")
            log_message("  - Profile is private or restricted", "info")
            log_message("  - Invalid profile URL", "info")
            log_message("  - LinkedIn API rate limiting", "info")
            log_message("  - Network connectivity issues", "info")
            return None

    def _parse_profile_data(self, data: Dict[str, Any], public_id: str) -> Profile:
        """
        Parse raw API data into Profile object
        
        Args:
            data: Raw profile data from API
            public_id: LinkedIn public identifier
            
        Returns:
            Profile object
        """
        try:
            # Extract experiences
            experiences = []
            if 'experience' in data:
                for exp in data['experience']:
                    try:
                        time_period = exp.get('timePeriod', {})
                        experience = Experience(
                            title=exp.get('title'),
                            company=exp.get('companyName'),
                            company_linkedin_url=exp.get('companyUrn'),
                            location=exp.get('locationName'),
                            description=exp.get('description'),
                            start_date=time_period.get('startDate') if time_period else None,
                            end_date=time_period.get('endDate') if time_period else None,
                        )
                        experiences.append(experience)
                    except Exception as e:
                        log_message(f"Error parsing experience entry: {str(e)}", "warning")
                        continue
            
            # Extract education
            education_list = []
            if 'education' in data:
                for edu in data['education']:
                    try:
                        time_period = edu.get('timePeriod', {})
                        education = Education(
                            school=edu.get('schoolName'),
                            degree=edu.get('degreeName'),
                            field_of_study=edu.get('fieldOfStudy'),
                            start_date=time_period.get('startDate') if time_period else None,
                            end_date=time_period.get('endDate') if time_period else None,
                            description=edu.get('description'),
                        )
                        education_list.append(education)
                    except Exception as e:
                        log_message(f"Error parsing education entry: {str(e)}", "warning")
                        continue
            
            # Extract skills
            skills = []
            if 'skills' in data:
                try:
                    skills = [skill.get('name') for skill in data['skills'] if skill.get('name')]
                except Exception as e:
                    log_message(f"Error parsing skills: {str(e)}", "warning")
            
            # Extract languages
            languages = []
            if 'languages' in data:
                try:
                    languages = [lang.get('name') for lang in data['languages'] if lang.get('name')]
                except Exception as e:
                    log_message(f"Error parsing languages: {str(e)}", "warning")
            
            # Extract certifications
            certifications = []
            if 'certifications' in data:
                try:
                    for cert in data['certifications']:
                        time_period = cert.get('timePeriod', {})
                        certifications.append({
                            'name': cert.get('name'),
                            'authority': cert.get('authority'),
                            'start_date': time_period.get('startDate') if time_period else None,
                        })
                except Exception as e:
                    log_message(f"Error parsing certifications: {str(e)}", "warning")
            
            # Create Profile object
            profile = Profile(
                name=f"{data.get('firstName', '')} {data.get('lastName', '')}".strip(),
                first_name=data.get('firstName'),
                last_name=data.get('lastName'),
                headline=data.get('headline'),
                summary=data.get('summary'),
                location=data.get('locationName'),
                country=data.get('geoCountryName'),
                profile_url=f"https://www.linkedin.com/in/{public_id}/",
                public_id=public_id,
                linkedin_id=data.get('entityUrn'),
                occupation=data.get('headline'),
                industry=data.get('industryName'),
                experiences=experiences,
                education=education_list,
                skills=skills,
                languages=languages,
                certifications=certifications,
                profile_picture_url=data.get('displayPictureUrl'),
            )
            
            return profile
            
        except Exception as e:
            log_message(f"Error parsing profile data: {str(e)}", "error")
            raise

    def search_people(self, keywords: str, limit: int = 10) -> list:
        """
        Search for people on LinkedIn
        
        Args:
            keywords: Search keywords
            limit: Maximum number of results
            
        Returns:
            List of search results
        """
        if not self._authenticated:
            if not self.authenticate():
                return []
        
        try:
            log_message(f"Searching for: {keywords}")
            results = self.api.search_people(keywords=keywords, limit=limit)
            return results
        except Exception as e:
            handle_error(e, "Search failed")
            return []