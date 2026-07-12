# Lead Generator

Automated web scraper for outbound telecom sales lead generation — built to eliminate manual prospect research for Cogeco, Bell Canada, and Ebox sales campaigns. Delivers 15,000+ validated leads/month at 95% serviceability accuracy. Ideated and built independently as a part time Business Analyst at Connect6 Group, Canada.

# Canada411 Lead Scraper - Multi Postal Code

A Python-based web scraper that extracts lead information (name, phone, address) from Canada411 directory for multiple postal codes simultaneously.

## Features

- **Multi-postal code scraping**: Scrapes leads from multiple postal codes in one run
- **Excel output**: Saves all data in a structured Excel format (.xlsx)
- **Street name grouping**: Automatically groups contacts by street name so all contacts from the same address are together
- **Multi-page scraping**: Automatically navigates through all pages for each postal code
- **Duplicate removal**: Eliminates duplicate entries across all postal codes
- **Resume capability**: Can continue from where it left off if interrupted
- **Rate limiting**: Built-in delays to avoid being blocked
- **Progress tracking**: Shows progress for each postal code being processed

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Chrome browser** (if not already installed)
   - The scraper uses Chrome WebDriver for automation

## Configuration

### Method 1: Edit config.py directly
Edit `config.py` to add multiple postal codes:

```python
# Multiple postal codes to scrape (add as many as you want)
POSTAL_CODES = [
    'K8A1B6',  # Example postal code
    'K8A1A3',  # Add more postal codes here
    'K8A1A6',
    'K8A1A8',
    'N8M0B9',
    # ... add as many as you need
]

# Data handling settings
APPEND_TO_EXISTING = False  # Set to True to append to existing data, False to start fresh
CREATE_NEW_FILES = True  # Set to True to create new files with timestamps, False to use fixed filename

### Method 2: Use the helper script
Run the interactive helper to easily add postal codes:

```bash
python add_postal_codes.py
```

This will prompt you to enter postal codes one by one and automatically update the config.

## Usage

1. **Configure postal codes** (see Configuration section above)
2. **Run the scraper:**
   ```bash
   python main.py
   ```

3. **Check results** in `leads_data.xlsx`

## Output Format

The scraper generates an Excel file with the following columns:
- **Name**: Person's name
- **Phone**: Phone number in (XXX) XXX-XXXX format
- **Address**: Full address
- **Postal_Code**: The postal code where this lead was found

## Street Name Grouping

The scraper automatically groups all contacts by street name, ensuring that contacts from the same address are grouped together. This makes it easy to:

- **Identify multi-unit buildings**: See all contacts from the same street address
- **Plan door-to-door campaigns**: Organize leads by physical location
- **Analyze geographic distribution**: Understand lead density by area

### How Street Name Extraction Works

The system extracts street names from addresses using this format:
```
Street Number, Street Name, Unit Number (optional), City, ON, Postal Code
```

Examples:
- `123, Main Street, Unit 5, Toronto, ON, M5V2H1` → Street: "Main Street"
- `456, Oak Avenue, Toronto, ON, M5V2H2` → Street: "Oak Avenue"
- `789, Queen Street West, Suite 100, Toronto, ON, M5V2H3` → Street: "Queen Street West"

### Processing Existing Data

If you have existing CSV files that you want to group by street name, use the utility script:

```bash
python group_by_street.py leads_data.csv
```

This will create a new file with contacts grouped by street name.

### Output Files

The system now creates **only one file** - an Excel file (.xlsx) with all contacts automatically grouped by street name. This ensures:
- **Single source of truth**: All data in one organized file
- **Automatic grouping**: Contacts from the same address are always together
- **Easy sharing**: One file to distribute or analyze

## Project Structure

```
Multiple Lead Scraper/
├── main.py                 # Main script to run the scraper
├── scraper.py              # Core scraping logic
├── data_processor.py       # Excel handling and deduplication
├── config.py              # Configuration settings
├── add_postal_codes.py    # Helper script to add postal codes
├── group_by_street.py     # Utility to group existing CSV files by street name
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── leads_data.xlsx       # Output file (generated)
```

## How It Works

1. **Multi-postal code processing**: Processes each postal code sequentially
2. **URL Construction**: Builds search URLs for each postal code
3. **Page Navigation**: Automatically finds and clicks "Next" buttons
4. **Data Extraction**: Parses HTML to extract name, phone, and address
5. **Cross-postal code deduplication**: Removes duplicates across all postal codes
6. **Excel Storage**: Saves clean data to Excel file

## Progress Display

The scraper shows detailed progress:
```
==================================================
Processing postal code 1/5: K8A1B6
==================================================
Scraping page 1...
Found 25 entries on page 1, 25 new
Completed K8A1B6: 125 entries found
Waiting 2 seconds before next postal code...

==================================================
Processing postal code 2/5: K8A1A3
==================================================
...
```

## Error Handling

- **Network issues**: Automatic retries with delays
- **Missing data**: Graceful handling of incomplete entries
- **Rate limiting**: Built-in delays to avoid being blocked
- **Browser automation**: Robust WebDriver setup
- **Individual postal code failures**: Continues with next postal code if one fails

## Data Handling

The scraper has multiple modes controlled by settings in `config.py`:

### File Creation Mode
- **New Files (CREATE_NEW_FILES = True)**: Each run creates a new file with timestamp (e.g., `leads_data_20241201_143022.xlsx`)
- **Fixed File (CREATE_NEW_FILES = False)**: Uses the same filename each time (may overwrite existing data)

### Data Accumulation Mode
- **Fresh Start (APPEND_TO_EXISTING = False)**: Each run starts with a clean slate. Previous data is ignored.
- **Append Mode (APPEND_TO_EXISTING = True)**: New data is added to existing data with deduplication.

### Recommended Settings
For your workflow (new batch each time):
```python
CREATE_NEW_FILES = True    # Creates new file each run
APPEND_TO_EXISTING = False # Starts fresh each time
ALLOW_CROSS_POSTAL_DUPLICATES = True  # Allows same phone in different postal codes
```

### Data Loss Prevention
The scraper now prevents data loss when scraping multiple postal codes together:
- **Individual postal code deduplication**: Removes duplicates within each postal code
- **Cross-postal code handling**: Allows same phone numbers in different postal codes (different people)
- **Configurable deduplication**: Control whether to allow cross-postal duplicates

## Notes

- The scraper runs in headless mode (no visible browser window)
- Respects website terms by using reasonable delays
- Can be interrupted with Ctrl+C and resumed later
- Duplicate entries are automatically filtered out across all postal codes
- All data is saved to a single Excel file for easy analysis

## Troubleshooting

- **Chrome driver issues**: The scraper automatically downloads the correct ChromeDriver
- **No results**: Check if the postal codes exist on Canada411
- **Blocked requests**: Increase delays in config.py
- **Missing data**: Some entries may have incomplete information
- **Excel file issues**: If Excel fails, the scraper falls back to CSV format

## Legal Notice

This scraper is for educational purposes. Please respect the website's terms of service and robots.txt file. Use responsibly and consider the impact on the target website.
