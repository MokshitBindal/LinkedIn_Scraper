#!/usr/bin/env python3
"""
Demo script showing how to use the LinkedIn scraper programmatically
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from api.linkedin_api import LinkedInAPI
from scraper.linkedin_scraper import LinkedInScraper
from utils.config import LINKEDIN_EMAIL, LINKEDIN_PASSWORD, DATA_DIR
from utils.helpers import log_message


def demo_api_scraper():
    """Demonstrate using the API scraper"""
    
    print("\n" + "="*60)
    print("Demo: LinkedIn API Scraper".center(60))
    print("="*60 + "\n")
    
    # Check credentials
    if not LINKEDIN_EMAIL or not LINKEDIN_PASSWORD:
        log_message("No LinkedIn credentials found in .env file", "error")
        log_message("Please add LINKEDIN_EMAIL and LINKEDIN_PASSWORD to .env", "info")
        return
    
    # Initialize API
    log_message("Initializing LinkedIn API...")
    api = LinkedInAPI(LINKEDIN_EMAIL, LINKEDIN_PASSWORD)
    
    # Example profiles to scrape (replace with real profiles)
    example_profiles = [
        "https://www.linkedin.com/in/williamhgates/",  # Bill Gates (public profile)
    ]
    
    for profile_url in example_profiles:
        log_message(f"\nScraping: {profile_url}")
        
        try:
            # Fetch profile
            profile = api.fetch_profile_data(profile_url)
            
            if profile:
                # Display basic info
                print(f"\n✓ Successfully scraped profile:")
                print(f"  Name: {profile.name}")
                print(f"  Headline: {profile.headline}")
                print(f"  Location: {profile.location}")
                
                if profile.experiences:
                    print(f"  Experience: {len(profile.experiences)} positions")
                    print(f"    Latest: {profile.experiences[0].title} at {profile.experiences[0].company}")
                
                if profile.education:
                    print(f"  Education: {len(profile.education)} institutions")
                
                if profile.skills:
                    print(f"  Skills: {len(profile.skills)} skills")
                    print(f"    Top 5: {', '.join(profile.skills[:5])}")
                
                # Save to file
                filename = f"{profile.public_id}_demo.json"
                filepath = DATA_DIR / filename
                profile.save_to_file(str(filepath))
                
                print(f"\n✓ Profile saved to: {filepath}")
            else:
                log_message("Failed to scrape profile", "error")
                
        except Exception as e:
            log_message(f"Error scraping profile: {str(e)}", "error")


def demo_web_scraper():
    """Demonstrate using the web scraper (limited functionality)"""
    
    print("\n" + "="*60)
    print("Demo: Web Scraper (Limited)".center(60))
    print("="*60 + "\n")
    
    log_message("Note: Web scraping has limited functionality and may be blocked", "warning")
    
    scraper = LinkedInScraper()
    
    profile_url = "https://www.linkedin.com/in/williamhgates/"
    
    log_message(f"Attempting to scrape: {profile_url}")
    profile = scraper.scrape_profile(profile_url)
    
    if profile:
        print(f"\n✓ Scraped limited data:")
        print(f"  Name: {profile.name}")
        print(f"  Headline: {profile.headline}")
        print(f"  Location: {profile.location}")
    else:
        log_message("Web scraping failed (this is expected)", "warning")
        log_message("Use the API method for better results", "info")


def demo_profile_operations():
    """Demonstrate profile data operations"""
    
    print("\n" + "="*60)
    print("Demo: Profile Data Operations".center(60))
    print("="*60 + "\n")
    
    from models.profile import Profile, Experience, Education
    
    # Create a sample profile
    profile = Profile(
        name="John Doe",
        headline="Senior Software Engineer",
        location="San Francisco, CA",
        summary="Experienced software engineer with a passion for building scalable systems",
        skills=["Python", "JavaScript", "React", "Node.js", "AWS"],
        languages=["English", "Spanish"]
    )
    
    # Add experience
    exp1 = Experience(
        title="Senior Software Engineer",
        company="Tech Corp",
        location="San Francisco, CA",
        start_date={'year': 2020, 'month': 1},
        description="Lead development of microservices architecture"
    )
    
    exp2 = Experience(
        title="Software Engineer",
        company="StartupCo",
        location="Remote",
        start_date={'year': 2018, 'month': 6},
        end_date={'year': 2019, 'month': 12},
        description="Full-stack development"
    )
    
    profile.experiences = [exp1, exp2]
    
    # Add education
    edu = Education(
        school="University of Example",
        degree="Bachelor of Science",
        field_of_study="Computer Science",
        start_date={'year': 2014, 'month': 9},
        end_date={'year': 2018, 'month': 5}
    )
    
    profile.education = [edu]
    
    # Display profile
    print("Created sample profile:")
    print(f"  Name: {profile.name}")
    print(f"  Headline: {profile.headline}")
    print(f"  Experience: {len(profile.experiences)} positions")
    print(f"  Education: {len(profile.education)} degrees")
    print(f"  Skills: {len(profile.skills)} skills")
    
    # Convert to dictionary
    profile_dict = profile.to_dict()
    print(f"\n✓ Converted to dictionary with {len(profile_dict)} keys")
    
    # Convert to JSON
    json_str = profile.to_json(indent=2)
    print(f"✓ Converted to JSON ({len(json_str)} characters)")
    
    # Save to file
    filepath = DATA_DIR / "sample_profile.json"
    profile.save_to_file(str(filepath))
    print(f"✓ Saved to: {filepath}")


def main():
    """Main demo function"""
    
    print("\n" + "="*60)
    print("LinkedIn Scraper - Demo Script".center(60))
    print("="*60)
    
    print("\nThis script demonstrates different ways to use the scraper:")
    print("1. API Scraper (recommended)")
    print("2. Web Scraper (limited)")
    print("3. Profile Data Operations")
    print("\nSelect a demo to run:")
    print("  1 - API Scraper")
    print("  2 - Web Scraper")
    print("  3 - Profile Operations")
    print("  4 - Run all demos")
    print("  q - Quit")
    
    choice = input("\nEnter your choice: ").strip()
    
    if choice == '1':
        demo_api_scraper()
    elif choice == '2':
        demo_web_scraper()
    elif choice == '3':
        demo_profile_operations()
    elif choice == '4':
        demo_profile_operations()
        demo_api_scraper()
        # demo_web_scraper()  # Commented out as it may fail
    elif choice.lower() == 'q':
        print("\nGoodbye!")
        return
    else:
        print("\nInvalid choice!")
        return
    
    print("\n" + "="*60)
    print("Demo completed!".center(60))
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
