#!/usr/bin/env python3
"""
Canada411 Lead Scraper - Main Script
Scrapes lead information from Canada411 directory
"""

from scraper import Canada411Scraper
from config import POSTAL_CODES, CREATE_NEW_FILES
import sys

def main():
    """Main function to run the scraper"""
    print("=" * 50)
    print("Canada411 Lead Scraper - Multi Postal Code")
    print("=" * 50)
    
    if not POSTAL_CODES:
        print("Error: No postal codes configured in config.py")
        print("Please add postal codes to the POSTAL_CODES list")
        sys.exit(1)
    
    print(f"Configured postal codes to scrape: {POSTAL_CODES}")
    print(f"Total postal codes: {len(POSTAL_CODES)}")
    
    if CREATE_NEW_FILES:
        print("Mode: Creating new file with timestamp for each run")
    else:
        print("Mode: Using fixed filename (may overwrite existing data)")
    
    scraper = None
    try:
        # Initialize scraper
        scraper = Canada411Scraper()
        
        # Run the scraper for all postal codes
        scraper.run_scraper(POSTAL_CODES)
        
        print("\n" + "=" * 50)
        print("Scraping completed successfully!")
        if CREATE_NEW_FILES:
            print("Check the generated Excel file for the results")
        else:
            print("Check leads_data.xlsx for the results")
        print("=" * 50)
        
    except KeyboardInterrupt:
        print("\nScraping interrupted by user")
    except Exception as e:
        print(f"Error running scraper: {e}")
    finally:
        if scraper:
            scraper.close()

if __name__ == "__main__":
    main() 