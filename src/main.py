#!/usr/bin/env python3
"""
LinkedIn Profile Scraper
Main entry point for the application
"""

import sys
import argparse
from pathlib import Path

from api.linkedin_api import LinkedInAPI
from scraper.linkedin_scraper import LinkedInScraper
from utils.config import LINKEDIN_EMAIL, LINKEDIN_PASSWORD, DATA_DIR, OUTPUT_FORMAT
from utils.helpers import (
    log_message, 
    validate_url, 
    generate_output_filename,
    extract_public_id_from_url
)


def main():
    """Main function to run the LinkedIn scraper"""
    
    parser = argparse.ArgumentParser(
        description='Scrape LinkedIn profile data',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s https://www.linkedin.com/in/john-doe/
  %(prog)s https://www.linkedin.com/in/jane-smith/ --method api
  %(prog)s https://www.linkedin.com/in/john-doe/ --output data/john_doe.json
  %(prog)s https://www.linkedin.com/in/jane-smith/ --method web --no-save
        """
    )
    
    parser.add_argument(
        'url',
        nargs='?',
        help='LinkedIn profile URL (e.g., https://www.linkedin.com/in/username/)'
    )
    
    parser.add_argument(
        '--method',
        choices=['api', 'web', 'auto'],
        default='auto',
        help='Scraping method: api (requires credentials), web (limited), or auto (try API first)'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Output file path (default: auto-generated in data/ directory)'
    )
    
    parser.add_argument(
        '--no-save',
        action='store_true',
        help='Don\'t save to file, only print to console'
    )
    
    parser.add_argument(
        '--email',
        help='LinkedIn email (overrides .env file)'
    )
    
    parser.add_argument(
        '--password',
        help='LinkedIn password (overrides .env file)'
    )
    
    parser.add_argument(
        '--format',
        choices=['json', 'pretty'],
        default='pretty',
        help='Output format for console display'
    )
    
    args = parser.parse_args()
    
    # Interactive mode if no URL provided
    if not args.url:
        print("=" * 60)
        print("LinkedIn Profile Scraper".center(60))
        print("=" * 60)
        print()
        url = input("Enter LinkedIn profile URL: ").strip()
    else:
        url = args.url
    
    # Validate URL
    if not validate_url(url):
        log_message("Invalid LinkedIn URL. Please provide a valid profile URL.", "error")
        log_message("Example: https://www.linkedin.com/in/username/", "info")
        sys.exit(1)
    
    public_id = extract_public_id_from_url(url)
    log_message(f"Processing profile: {public_id}")
    
    # Determine method
    email = args.email or LINKEDIN_EMAIL
    password = args.password or LINKEDIN_PASSWORD
    
    profile = None
    
    # Try API method
    if args.method in ['api', 'auto']:
        if not email or not password:
            if args.method == 'api':
                log_message(
                    "API method requires LinkedIn credentials. "
                    "Set LINKEDIN_EMAIL and LINKEDIN_PASSWORD in .env file "
                    "or use --email and --password flags",
                    "error"
                )
                sys.exit(1)
            else:
                log_message("No credentials provided, skipping API method", "warning")
        else:
            log_message("Using API method (linkedin-api library)")
            api = LinkedInAPI(email, password)
            profile = api.fetch_profile_data(url)
            
            if profile and args.method == 'auto':
                log_message("Successfully scraped using API method", "info")
    
    # Try web scraping method if API failed or web method specified
    if not profile and args.method in ['web', 'auto']:
        log_message("Using web scraping method (limited data)")
        log_message(
            "Note: Web scraping may be blocked by LinkedIn. "
            "API method is recommended.",
            "warning"
        )
        scraper = LinkedInScraper()
        profile = scraper.scrape_profile(url)
    
    # Process results
    if not profile:
        log_message("Failed to scrape profile data", "error")
        log_message(
            "Try using the API method with valid LinkedIn credentials "
            "for better results",
            "info"
        )
        sys.exit(1)
    
    # Display results
    print("\n" + "=" * 60)
    print("Profile Data".center(60))
    print("=" * 60 + "\n")
    
    if args.format == 'json':
        print(profile.to_json())
    else:
        _print_profile_pretty(profile)
    
    # Save to file
    if not args.no_save:
        if args.output:
            output_path = Path(args.output)
        else:
            filename = generate_output_filename(
                profile.name or public_id or 'profile',
                'json'
            )
            output_path = DATA_DIR / filename
        
        try:
            profile.save_to_file(str(output_path))
            log_message(f"Profile saved to: {output_path}", "info")
        except Exception as e:
            log_message(f"Failed to save profile: {str(e)}", "error")
    
    print("\n" + "=" * 60)
    log_message("Scraping completed successfully!", "info")


def _print_profile_pretty(profile):
    """Print profile in a human-readable format"""
    
    if profile.name:
        print(f"Name: {profile.name}")
    if profile.headline:
        print(f"Headline: {profile.headline}")
    if profile.location:
        print(f"Location: {profile.location}")
    if profile.profile_url:
        print(f"Profile URL: {profile.profile_url}")
    
    if profile.summary:
        print(f"\nSummary:\n{profile.summary}")
    
    if profile.experiences:
        print(f"\nExperience ({len(profile.experiences)} positions):")
        for i, exp in enumerate(profile.experiences[:5], 1):  # Show first 5
            print(f"\n  {i}. {exp.title or 'N/A'}")
            if exp.company:
                print(f"     Company: {exp.company}")
            if exp.location:
                print(f"     Location: {exp.location}")
            if exp.start_date or exp.end_date:
                from utils.helpers import parse_linkedin_date
                start = parse_linkedin_date(exp.start_date) or 'N/A'
                end = parse_linkedin_date(exp.end_date) or 'Present'
                print(f"     Duration: {start} - {end}")
        
        if len(profile.experiences) > 5:
            print(f"\n  ... and {len(profile.experiences) - 5} more positions")
    
    if profile.education:
        print(f"\nEducation ({len(profile.education)} institutions):")
        for i, edu in enumerate(profile.education[:3], 1):  # Show first 3
            print(f"\n  {i}. {edu.school or 'N/A'}")
            if edu.degree:
                print(f"     Degree: {edu.degree}")
            if edu.field_of_study:
                print(f"     Field: {edu.field_of_study}")
    
    if profile.skills:
        print(f"\nSkills ({len(profile.skills)}):")
        skills_display = ', '.join(profile.skills[:10])  # Show first 10
        print(f"  {skills_display}")
        if len(profile.skills) > 10:
            print(f"  ... and {len(profile.skills) - 10} more")
    
    if profile.languages:
        print(f"\nLanguages: {', '.join(profile.languages)}")
    
    if profile.certifications:
        print(f"\nCertifications: {len(profile.certifications)}")


if __name__ == "__main__":
    main()