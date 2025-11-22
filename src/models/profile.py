from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field, asdict
import json


@dataclass
class Experience:
    """Represents a work experience entry"""
    title: Optional[str] = None
    company: Optional[str] = None
    company_linkedin_url: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None
    start_date: Optional[Dict[str, int]] = None
    end_date: Optional[Dict[str, int]] = None
    duration: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class Education:
    """Represents an education entry"""
    school: Optional[str] = None
    degree: Optional[str] = None
    field_of_study: Optional[str] = None
    start_date: Optional[Dict[str, int]] = None
    end_date: Optional[Dict[str, int]] = None
    description: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class Profile:
    """Represents a LinkedIn profile with comprehensive data"""
    # Basic Information
    name: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    headline: Optional[str] = None
    summary: Optional[str] = None
    location: Optional[str] = None
    country: Optional[str] = None
    
    # Profile URLs and IDs
    profile_url: Optional[str] = None
    public_id: Optional[str] = None
    linkedin_id: Optional[str] = None
    
    # Professional Details
    occupation: Optional[str] = None
    industry: Optional[str] = None
    experiences: List[Experience] = field(default_factory=list)
    education: List[Education] = field(default_factory=list)
    
    # Skills and Endorsements
    skills: List[str] = field(default_factory=list)
    
    # Additional Information
    languages: List[str] = field(default_factory=list)
    certifications: List[Dict[str, Any]] = field(default_factory=list)
    volunteer_work: List[Dict[str, Any]] = field(default_factory=list)
    recommendations: List[Dict[str, Any]] = field(default_factory=list)
    
    # Profile Stats
    connections: Optional[int] = None
    followers: Optional[int] = None
    
    # Images
    profile_picture_url: Optional[str] = None
    background_image_url: Optional[str] = None

    def __repr__(self):
        return f"Profile(name={self.name}, headline={self.headline}, location={self.location})"

    def to_dict(self) -> Dict[str, Any]:
        """Convert profile to dictionary"""
        data = asdict(self)
        # Convert Experience and Education objects to dicts
        data['experiences'] = [exp if isinstance(exp, dict) else exp.to_dict() 
                              for exp in self.experiences]
        data['education'] = [edu if isinstance(edu, dict) else edu.to_dict() 
                            for edu in self.education]
        return data

    def to_json(self, indent: int = 2) -> str:
        """Convert profile to JSON string"""
        return json.dumps(self.to_dict(), indent=indent, ensure_ascii=False)

    def save_to_file(self, filepath: str) -> None:
        """Save profile data to a JSON file"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(self.to_json())
        print(f"Profile saved to {filepath}")

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Profile':
        """Create Profile instance from dictionary"""
        # Convert experience dicts to Experience objects
        if 'experiences' in data and data['experiences']:
            data['experiences'] = [
                Experience(**exp) if isinstance(exp, dict) else exp 
                for exp in data['experiences']
            ]
        
        # Convert education dicts to Education objects
        if 'education' in data and data['education']:
            data['education'] = [
                Education(**edu) if isinstance(edu, dict) else edu 
                for edu in data['education']
            ]
        
        return cls(**data)