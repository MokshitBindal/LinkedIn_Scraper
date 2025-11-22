#!/bin/bash
# Quick start script for LinkedIn Scraper

echo "================================"
echo "LinkedIn Scraper - Setup"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "✓ Python 3 is installed"
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

echo "✓ Virtual environment activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✓ Dependencies installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ Created .env file from .env.example"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file and add your LinkedIn credentials"
    echo "   LINKEDIN_EMAIL=your_email@example.com"
    echo "   LINKEDIN_PASSWORD=your_password"
else
    echo "✓ .env file already exists"
fi

echo ""
echo "================================"
echo "Setup Complete!"
echo "================================"
echo ""
echo "To use the scraper:"
echo "1. Activate the virtual environment: source venv/bin/activate"
echo "2. Edit .env file with your LinkedIn credentials"
echo "3. Run: python src/main.py <linkedin_profile_url>"
echo ""
echo "Example:"
echo "  python src/main.py https://www.linkedin.com/in/example-profile/"
echo ""
