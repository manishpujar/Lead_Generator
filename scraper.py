import time
import requests
import random
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
import re
from config import (
    BASE_URL, SEARCH_PARAMS, DELAY_BETWEEN_REQUESTS, DELAY_BETWEEN_PAGES, 
    USER_AGENT, MAX_RETRIES, RANDOM_DELAY_RANGE, PAGE_LOAD_WAIT,
    MOUSE_MOVEMENT_ENABLED, SCROLL_ENABLED
)
from data_processor import DataProcessor

class Canada411Scraper:
    def __init__(self):
        # Initialize a single data processor for all postal codes
        self.data_processor = DataProcessor()
        self.driver = None
        self.setup_driver()
    
    def setup_driver(self):
        """Setup Chrome driver with appropriate options"""
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in background
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument(f"--user-agent={USER_AGENT}")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Additional anti-detection measures
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--allow-running-insecure-content")
        chrome_options.add_argument("--disable-features=VizDisplayCompositor")
        
        try:
            # Try to use webdriver-manager first
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
        except Exception as e:
            print(f"Error with webdriver-manager: {e}")
            try:
                # Fallback to system Chrome driver
                self.driver = webdriver.Chrome(options=chrome_options)
            except Exception as e2:
                print(f"Error with system Chrome driver: {e2}")
                print("Please install Chrome browser and try again")
                raise
        
        # Additional anti-detection JavaScript
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        self.driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
        self.driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})")
    
    def random_delay(self, min_seconds=None, max_seconds=None):
        """Add random delay to simulate human behavior"""
        if min_seconds is None:
            min_seconds = RANDOM_DELAY_RANGE[0]
        if max_seconds is None:
            max_seconds = RANDOM_DELAY_RANGE[1]
        
        delay = random.uniform(min_seconds, max_seconds)
        print(f"Random delay: {delay:.2f} seconds")
        time.sleep(delay)
    
    def simulate_human_behavior(self):
        """Simulate human-like behavior on the page"""
        if not MOUSE_MOVEMENT_ENABLED:
            return
            
        try:
            # Random mouse movements
            actions = ActionChains(self.driver)
            for _ in range(random.randint(1, 3)):
                x = random.randint(100, 800)
                y = random.randint(100, 600)
                actions.move_by_offset(x, y)
                actions.perform()
                time.sleep(random.uniform(0.1, 0.5))
            
            # Random scrolling
            if SCROLL_ENABLED:
                scroll_amount = random.randint(100, 500)
                self.driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
                time.sleep(random.uniform(0.5, 1.5))
                
        except Exception as e:
            print(f"Error simulating human behavior: {e}")
    
    def build_url(self, postal_code):
        """Build the search URL for a given postal code"""
        params = SEARCH_PARAMS.copy()
        params['where'] = postal_code
        url = f"{BASE_URL}?stype={params['stype']}&what={params['what']}&where={params['where']}"
        print(f"DEBUG - Building URL for postal code '{postal_code}': {url}")
        return url
    
    def extract_entries_from_page(self, soup):
        """Extract all entries from a single page"""
        entries = []
        
        # Debug: Print the page title to see if we're on the right page
        title = soup.find('title')
        if title:
            print(f"Page title: {title.get_text()}")
        
        # Look for the main content area with results
        # Try multiple selectors based on the actual website structure
        results_container = None
        
        # Try different container selectors
        selectors = [
            'div.results',
            'div.listing',
            'div.search-results',
            'main',
            'div[class*="result"]',
            'div[class*="listing"]',
            'div[class*="entry"]',
            'section',
            'article'
        ]
        
        for selector in selectors:
            results_container = soup.select_one(selector)
            if results_container:
                print(f"Found results container with selector: {selector}")
                break
        
        if not results_container:
            # Try to find any div with phone numbers
            phone_elements = soup.find_all(text=re.compile(r'\(\d{3}\)\s*\d{3}-\d{4}'))
            if phone_elements:
                print(f"Found {len(phone_elements)} phone numbers on page")
                # Use the parent elements of phone numbers as entries
                for phone_elem in phone_elements:
                    parent = phone_elem.parent
                    if parent:
                        entries.extend(self.extract_from_element(parent))
            else:
                print("Could not find results container or phone numbers")
                # Debug: Save page HTML for inspection
                with open('debug_page.html', 'w', encoding='utf-8') as f:
                    f.write(str(soup))
                print("Saved page HTML to debug_page.html for inspection")
            return entries
        
        # Find individual entries within the container
        entry_elements = results_container.find_all(['div', 'article', 'section'], recursive=True)
        
        for entry in entry_elements:
            entries.extend(self.extract_from_element(entry))
        
        return entries
    
    def extract_from_element(self, element):
        """Extract entry data from a single element"""
        entries = []
        
        try:
            # Extract name (look for headings or strong tags)
            name_elem = element.find(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'strong', 'b'])
            name = name_elem.get_text(strip=True) if name_elem else "N/A"
            
            # Extract phone number - look for phone pattern
            phone_pattern = r'\(\d{3}\)\s*\d{3}-\d{4}'
            element_text = element.get_text()
            phone_match = re.search(phone_pattern, element_text)
            phone = phone_match.group() if phone_match else "N/A"
            
            # Extract address - look for address text (usually in a separate element)
            # First try to find address in specific elements
            address_elem = element.find(['p', 'div', 'span'], string=re.compile(r'\d+\s+[A-Z]', re.IGNORECASE))
            if not address_elem:
                # Look for any text that contains a postal code
                address_elem = element.find(['p', 'div', 'span'], string=re.compile(r'[A-Z0-9]{3}\s*[A-Z0-9]{3}'))
            
            address = "N/A"
            if address_elem:
                address_text = address_elem.get_text(strip=True)
                # Clean up the address
                address = re.sub(r'\s+', ' ', address_text).strip()
                # Remove "Get directions" text if present
                address = re.sub(r'Get directions.*', '', address).strip()
            
            # If no address found in specific elements, try to extract from the full text
            if address == "N/A":
                # Look for postal code pattern and get text around it
                postal_match = re.search(r'[A-Z0-9]{3}\s*[A-Z0-9]{3}', element_text)
                if postal_match:
                    postal_code = postal_match.group()
                    postal_start = element_text.find(postal_code)
                    
                    # Get text before the postal code (up to 50 characters)
                    start_pos = max(0, postal_start - 50)
                    address_text = element_text[start_pos:postal_start + len(postal_code)]
                    address = re.sub(r'\s+', ' ', address_text).strip()
                    # Remove "Get directions" text
                    address = re.sub(r'Get directions.*', '', address).strip()
            
            # Debug: Print what we found
            if name != "N/A" or phone != "N/A":
                print(f"DEBUG - Found entry: Name='{name}', Phone='{phone}', Address='{address}'")
            
            # Only add if we have at least a name or phone and it's not a duplicate/invalid entry
            if (name != "N/A" or phone != "N/A") and len(name) > 2:
                # Filter out invalid entries
                if not any(invalid in name.lower() for invalid in ['results', 'page', 'next', 'previous']):
                    if phone != "N/A" and phone != "(000) 000-0000":
                        entry = {
                            'Name': name,
                            'Phone': phone,
                            'Address': address,
                            'Postal_Code': ''  # Will be filled by the calling function
                        }
                        entries.append(entry)
                        print(f"DEBUG - Added entry: {entry}")
                    else:
                        print(f"DEBUG - Skipping entry with invalid phone: {phone}")
                else:
                    print(f"DEBUG - Skipping invalid entry: {name}")
                
        except Exception as e:
            print(f"Error extracting from element: {e}")
        
        return entries
    
    def scrape_postal_code(self, postal_code):
        """Scrape all pages for a given postal code"""
        url = self.build_url(postal_code)
        print(f"Scraping postal code: {postal_code}")
        print(f"URL: {url}")
        
        all_entries = []
        page_num = 1
        # Use postal code specific existing phones to avoid cross-postal code deduplication
        existing_phones_for_postal = set()
        
        try:
            self.driver.get(url)
            # Use random delay instead of fixed delay
            self.random_delay()
            
            # Simulate human behavior on the page
            self.simulate_human_behavior()
            
            while True:
                print(f"Scraping page {page_num}...")
                
                # Wait for page to load with longer timeout
                WebDriverWait(self.driver, PAGE_LOAD_WAIT).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
                
                # Simulate human behavior on each page
                self.simulate_human_behavior()
                
                # Get page source and parse with BeautifulSoup
                soup = BeautifulSoup(self.driver.page_source, 'html.parser')
                
                # Extract entries from current page
                page_entries = self.extract_entries_from_page(soup)
                print(f"DEBUG - Extracted {len(page_entries)} entries from page {page_num}")
                
                # Filter out duplicates within this postal code only
                new_entries = []
                for entry in page_entries:
                    entry['Postal_Code'] = postal_code
                    # Check if this is a duplicate within this postal code only
                    if entry['Phone'] not in existing_phones_for_postal:
                        new_entries.append(entry)
                        existing_phones_for_postal.add(entry['Phone'])
                    else:
                        print(f"DEBUG - Duplicate phone found within {postal_code}: {entry['Phone']}")
                
                all_entries.extend(new_entries)
                print(f"Found {len(page_entries)} entries on page {page_num}, {len(new_entries)} new")
                print(f"DEBUG - Total entries so far for {postal_code}: {len(all_entries)}")
                
                # Check if there's a next page
                next_button = soup.find('a', string=re.compile(r'Next|next', re.IGNORECASE))
                if not next_button:
                    # Try alternative next page selectors
                    next_button = soup.find('a', {'rel': 'next'}) or soup.find('a', class_=re.compile(r'next'))
                
                if not next_button:
                    print("No more pages found")
                    break
                
                # Click next page
                try:
                    next_link = self.driver.find_element(By.XPATH, f"//a[contains(text(), 'Next') or contains(@class, 'next')]")
                    next_link.click()
                    # Use random delay between pages
                    self.random_delay(1, 4)  # Slightly shorter range for page transitions
                    page_num += 1
                except Exception as e:
                    print(f"Error navigating to next page: {e}")
                    break
        
        except Exception as e:
            print(f"Error scraping postal code {postal_code}: {e}")
        
        return all_entries
    
    def run_scraper(self, postal_codes):
        """Run the scraper for multiple postal codes"""
        print("Starting Canada411 Lead Scraper...")
        print(f"Will scrape {len(postal_codes)} postal codes: {postal_codes}")
        
        total_entries = 0
        
        for i, postal_code in enumerate(postal_codes, 1):
            print(f"\n{'='*50}")
            print(f"Processing postal code {i}/{len(postal_codes)}: {postal_code}")
            print(f"{'='*50}")
            
            try:
                entries = self.scrape_postal_code(postal_code)
                if entries:
                    self.data_processor.add_entries(entries)
                    total_entries += len(entries)
                    print(f"Completed {postal_code}: {len(entries)} entries found")
                else:
                    print(f"Completed {postal_code}: No entries found")
                
                # Add random delay between postal codes to avoid overwhelming the server
                if i < len(postal_codes):
                    print("Adding random delay before next postal code...")
                    self.random_delay(3, 8)  # Longer delay between postal codes
                    
            except Exception as e:
                print(f"Error processing postal code {postal_code}: {e}")
                continue
        
        # Print final statistics
        stats = self.data_processor.get_statistics()
        print(f"\n{'='*50}")
        print("SCRAPING COMPLETED!")
        print(f"{'='*50}")
        print(f"Total entries collected: {total_entries}")
        print(f"Statistics: {stats}")
        print(f"All data saved to: {self.data_processor.excel_filename}")
        print(f"{'='*50}")
    
    def close(self):
        """Close the web driver"""
        if self.driver:
            self.driver.quit() 