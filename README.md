# LinkedIn Profile Scraper 🔍# LinkedIn Scraper

A powerful Python tool for scraping LinkedIn profile data using the unofficial `linkedin-api` library. Extract comprehensive profile information including experience, education, skills, and more.This project is a tool designed to scrape data from LinkedIn profiles using either the official LinkedIn API or Python libraries. It provides a structured way to extract relevant information from user profiles for analysis or research purposes.

## ✨ Features## Features

- **Dual Scraping Methods**: - Scrape LinkedIn profiles using profile URLs.

  - API method (recommended) - Uses `linkedin-api` library with LinkedIn credentials- Parse and extract relevant information such as name, headline, and experience.

  - Web scraping method (limited) - Basic HTML scraping (may be blocked by LinkedIn)- Interact with the LinkedIn API for authenticated data retrieval.

- **Comprehensive Data Extraction**:- Utility functions for logging and data formatting.

  - Basic info (name, headline, location, summary)

  - Work experience with dates and descriptions## Project Structure

  - Education history

  - Skills and endorsements```

  - Languages, certifications, and volunteer worklinkedin-scraper

  - Profile and background images├── src

- **Flexible Output**: Save to JSON files or display in terminal│ ├── main.py # Entry point for the application

- **Error Handling**: Robust error handling and retry logic│ ├── scraper

- **CLI Interface**: Easy-to-use command-line interface with multiple options│ │ ├── linkedin_scraper.py # Contains LinkedInScraper class

│ │ └── profile_parser.py # Contains ProfileParser class

## 📋 Requirements│ ├── api

│ │ └── linkedin_api.py # Contains LinkedInAPI class

- Python 3.8 or higher│ ├── utils

- LinkedIn account (for API method)│ │ ├── config.py # Configuration settings

- Required packages (see `requirements.txt`)│ │ └── helpers.py # Utility functions

│ └── models

## 🚀 Quick Start│ └── profile.py # Profile class definition

├── tests

### 1. Setup│ ├── test_scraper.py # Unit tests for scraper functionality

│ └── test_api.py # Unit tests for API interactions

Run the setup script to install dependencies:├── data

│ └── .gitkeep # Keeps the data directory in version control

````bash├── config

./setup.sh│   └── config.yaml              # Configuration settings in YAML format

```├── requirements.txt             # Project dependencies

├── .env.example                  # Example environment variables

Or manually:├── .gitignore                    # Files to ignore in version control

└── README.md                     # Project documentation

```bash```

# Create virtual environment

python3 -m venv venv## Installation

source venv/bin/activate  # On Windows: venv\Scripts\activate

1. Clone the repository:

# Install dependencies   ```

pip install -r requirements.txt   git clone <repository-url>

   cd linkedin-scraper

# Create .env file   ```

cp .env.example .env

```2. Install the required dependencies:

````

### 2. Configure Credentials pip install -r requirements.txt

````

Edit `.env` file and add your LinkedIn credentials:

3. Set up your environment variables by copying `.env.example` to `.env` and filling in the necessary values.

```bash

LINKEDIN_EMAIL=your_email@example.com## Usage

LINKEDIN_PASSWORD=your_password_here

```To run the scraper, execute the following command:

````

⚠️ **Security Note**: Keep your `.env` file secure and never commit it to version control.python src/main.py <LinkedIn Profile URL>

````

### 3. Run the Scraper

Replace `<LinkedIn Profile URL>` with the actual URL of the LinkedIn profile you wish to scrape.

```bash

# Activate virtual environment## Contributing

source venv/bin/activate

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

# Scrape a profile

python src/main.py https://www.linkedin.com/in/example-profile/## License

````

This project is licensed under the MIT License. See the LICENSE file for more details.

## 📖 Usage Examples

### Basic Usage

```bash
# Interactive mode (prompts for URL)
python src/main.py

# With URL argument
python src/main.py https://www.linkedin.com/in/john-doe/
```

### Advanced Options

```bash
# Specify scraping method
python src/main.py https://www.linkedin.com/in/john-doe/ --method api

# Custom output file
python src/main.py https://www.linkedin.com/in/john-doe/ --output data/john_doe.json

# Don't save to file (console only)
python src/main.py https://www.linkedin.com/in/john-doe/ --no-save

# JSON format output
python src/main.py https://www.linkedin.com/in/john-doe/ --format json

# Provide credentials via command line
python src/main.py https://www.linkedin.com/in/john-doe/ \
  --email your_email@example.com \
  --password your_password
```

### Command Line Options

```
positional arguments:
  url                   LinkedIn profile URL

optional arguments:
  -h, --help            Show help message
  --method {api,web,auto}
                        Scraping method (default: auto)
  --output, -o OUTPUT   Output file path
  --no-save             Don't save to file, only print to console
  --email EMAIL         LinkedIn email (overrides .env)
  --password PASSWORD   LinkedIn password (overrides .env)
  --format {json,pretty}
                        Output format for console (default: pretty)
```

## 📁 Project Structure

```
linkedin-scraper/
├── src/
│   ├── main.py                    # Entry point
│   ├── api/
│   │   └── linkedin_api.py        # API wrapper for linkedin-api library
│   ├── scraper/
│   │   ├── linkedin_scraper.py    # Web scraping implementation
│   │   └── profile_parser.py      # HTML parsing utilities
│   ├── models/
│   │   └── profile.py             # Profile, Experience, Education models
│   └── utils/
│       ├── config.py              # Configuration and environment variables
│       └── helpers.py             # Helper functions
├── tests/
│   ├── test_api.py                # API tests
│   └── test_scraper.py            # Scraper tests
├── data/                          # Output directory for scraped profiles
├── config/
│   └── config.yaml                # Configuration file
├── requirements.txt               # Python dependencies
├── setup.sh                       # Setup script
├── .env.example                   # Environment variables template
└── README.md                      # This file
```

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_api.py -v
```

## 📊 Output Format

The scraper saves profile data in JSON format:

```json
{
  "name": "John Doe",
  "headline": "Software Engineer at Tech Corp",
  "location": "San Francisco, CA",
  "summary": "Experienced software engineer...",
  "experiences": [
    {
      "title": "Software Engineer",
      "company": "Tech Corp",
      "location": "San Francisco, CA",
      "start_date": { "year": 2020, "month": 1 },
      "end_date": { "year": 2023, "month": 12 },
      "description": "Led development of..."
    }
  ],
  "education": [
    {
      "school": "University of Example",
      "degree": "Bachelor of Science",
      "field_of_study": "Computer Science",
      "start_date": { "year": 2015, "month": 9 },
      "end_date": { "year": 2019, "month": 5 }
    }
  ],
  "skills": ["Python", "JavaScript", "React"],
  "languages": ["English", "Spanish"]
}
```

## 🛠️ Programmatic Usage

You can also use the scraper as a library in your own Python code:

```python
from api.linkedin_api import LinkedInAPI
from models.profile import Profile

# Initialize API
api = LinkedInAPI(email="your_email@example.com", password="your_password")

# Fetch profile
profile = api.fetch_profile_data("https://www.linkedin.com/in/john-doe/")

# Access profile data
print(f"Name: {profile.name}")
print(f"Headline: {profile.headline}")
print(f"Experience: {len(profile.experiences)} positions")

# Save to file
profile.save_to_file("data/profile.json")

# Convert to dictionary
profile_dict = profile.to_dict()
```

## ⚠️ Important Notes

### Rate Limiting

- LinkedIn has rate limits to prevent abuse
- The scraper includes delays and retry logic
- Don't scrape too many profiles in quick succession

### Legal & Ethical Considerations

- Always respect LinkedIn's Terms of Service
- Only scrape publicly available information
- Don't use scraped data for spam or unauthorized purposes
- Consider using the official LinkedIn API for production use

### API Method vs Web Scraping

- **API Method (Recommended)**: More reliable, returns comprehensive data
- **Web Scraping**: Limited data, may be blocked by LinkedIn's anti-scraping measures

## 🔧 Configuration

Edit `config/config.yaml` to customize:

```yaml
api_key: YOUR_API_KEY
api_secret: YOUR_API_SECRET
scraping_options:
  user_agent: "Mozilla/5.0..."
  max_retries: 3
  timeout: 10
output_format: "json"
```

## 🐛 Troubleshooting

### Authentication Failed

- Double-check your email and password in `.env`
- Make sure you can log in to LinkedIn with these credentials
- Try disabling 2FA temporarily

### Profile Not Found

- Verify the URL is correct and public
- Some profiles may have restricted access

### Rate Limiting / Blocked

- Wait before trying again
- Consider using proxies or VPNs
- Switch to the API method if using web scraping

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [linkedin-api](https://github.com/tomquirk/linkedin-api) - Unofficial LinkedIn API wrapper
- BeautifulSoup4 - HTML parsing library
- All contributors to this project

## ⚡ Quick Reference

```bash
# Setup
./setup.sh

# Basic scraping
python src/main.py https://www.linkedin.com/in/profile-url/

# API method with custom output
python src/main.py <url> --method api --output data/profile.json

# Run tests
pytest -v

# Check what was scraped
ls -la data/
```

---

**Note**: This tool is for educational and research purposes. Always ensure compliance with LinkedIn's Terms of Service and applicable laws.
