# Configuration for Canada411 Lead Scraper

# Base URL for Canada411
BASE_URL = "https://www.canada411.ca/search/"

# Search parameters
SEARCH_PARAMS = {
    'stype': 'si',
    'what': '',
    'where': ''  # Will be filled with postal code
}

# Scraping settings - INCREASED DELAYS FOR BETTER ANTI-DETECTION
DELAY_BETWEEN_REQUESTS = 5  # seconds (increased from 2)
DELAY_BETWEEN_PAGES = 3  # seconds (increased from 1)
MAX_RETRIES = 3

# Anti-detection settings
RANDOM_DELAY_RANGE = (2, 8)  # Random delay between requests (min, max seconds)
PAGE_LOAD_WAIT = 10  # seconds to wait for page to load
MOUSE_MOVEMENT_ENABLED = True  # Simulate mouse movements
SCROLL_ENABLED = True  # Simulate scrolling behavior

# Output settings
EXCEL_FILENAME = "leads_data.xlsx"  # Base filename - will be modified with timestamp
CSV_COLUMNS = ['Name', 'Phone', 'Address', 'Postal_Code']

# Data handling settings
# Set to True if you want to append to existing data, False to start fresh each time
APPEND_TO_EXISTING = False
# Set to True to create new files with timestamps, False to use fixed filename
CREATE_NEW_FILES = True

# Multiple postal codes to scrape (add as many as you want)
POSTAL_CODES = [
    



'P1L 2E1',
'P1L 0H4',
'P1L 0J2',

'P1L 1S3',
'P1L 2H6',

'P1L 1L1',
'P1L 2A4',

'P1L 2C1',
'P1L 1T1',
'P1L 0C1',

'P1L 2H5',

'P1L 0A1',

'P1L 1K5',

'P1L 1N2',

'P1L 1N3',

'P1L 1J5',

'P1L 1P8',
'P1L 1P5',
'P1L 1N6',

'P1L 1N5',
'P1L 1P1',

'P1L 1N8',

'P1L 1P4',

'P1L 1K9',

'P1L 1K7',

'P1L 1X1',

'P1L 1K8',
'P1L 1K2',

'P1L 0A9',

'P1L 1E1',

'P1L 1E3',
'P1L 1C8',

'P1L 1C2',

'P1L 1C4',

'P1L 0A4',
'P1L 1E7',

'P1L 0A7',

'P1L 0A3',

'P1L 0A5',  
'P1L 0B1',

'P1L 0C9',
'P1L 0B8',
'P1L 1E8',

'P1L 1Y4',
'P1L 1B8',

'P1L 1C7',

'P1L 1B6',
'P1L 1V5',
'P1L 0B2',

'P1L 2C6',


























































    
     
     

    
   
    # Add more postal codes here, for example:
    # 'K8A1A3',
    # 'K8A1A6',
    # 'K8A1A8',
    # 'N8M0B9',
]

# User agent to avoid being blocked
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36" 