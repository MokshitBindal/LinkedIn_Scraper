# LinkedIn Scraper - Quick Start Guide

## Installation

1. **Run the setup script:**

   ```bash
   ./setup.sh
   ```

2. **Activate the virtual environment:**

   ```bash
   source venv/bin/activate
   ```

3. **Configure your credentials:**
   Edit the `.env` file:
   ```bash
   LINKEDIN_EMAIL=your_email@example.com
   LINKEDIN_PASSWORD=your_password
   ```

## Basic Usage

### Command Line

```bash
# Scrape a profile (interactive mode)
python src/main.py

# Scrape with URL
python src/main.py https://www.linkedin.com/in/username/

# Specify API method
python src/main.py https://www.linkedin.com/in/username/ --method api

# Save to custom location
python src/main.py https://www.linkedin.com/in/username/ -o myprofile.json

# Display as JSON
python src/main.py https://www.linkedin.com/in/username/ --format json
```

### Python Code

```python
from api.linkedin_api import LinkedInAPI

# Initialize
api = LinkedInAPI(
    email="your_email@example.com",
    password="your_password"
)

# Scrape profile
profile = api.fetch_profile_data("https://www.linkedin.com/in/username/")

# Access data
print(profile.name)
print(profile.headline)
print(f"Experience: {len(profile.experiences)} positions")

# Save
profile.save_to_file("data/profile.json")
```

## Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=src tests/

# Verbose
pytest -v
```

## Demo Script

Run the demo to see examples:

```bash
python demo.py
```

## Common Issues

### Authentication Failed

- Check your credentials in `.env`
- Verify you can log in to LinkedIn with these credentials
- Disable 2FA temporarily if enabled

### Profile Not Found

- Verify the URL is correct
- Check if the profile is public
- Try the profile in your browser first

### Rate Limited

- LinkedIn limits how many profiles you can scrape
- Add delays between requests
- Use the tool responsibly

## Output

Scraped profiles are saved to `data/` directory by default:

```bash
ls -la data/
```

Example output structure:

```json
{
  "name": "John Doe",
  "headline": "Software Engineer",
  "experiences": [...],
  "education": [...],
  "skills": [...]
}
```

## Next Steps

1. Read the full README.md for detailed documentation
2. Check out the demo.py for usage examples
3. Look at tests/ for more code examples
4. Customize config/config.yaml for your needs
