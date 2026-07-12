#!/usr/bin/env python3
"""
Helper script to easily add multiple postal codes to the config
"""

def add_postal_codes():
    """Interactive script to add postal codes to config.py"""
    print("=" * 50)
    print("Postal Code Configuration Helper")
    print("=" * 50)
    
    print("\nEnter postal codes one by one (press Enter without typing to finish):")
    postal_codes = []
    
    while True:
        postal_code = input(f"Enter postal code #{len(postal_codes) + 1} (or press Enter to finish): ").strip()
        
        if not postal_code:
            break
            
        # Validate postal code format (basic validation)
        if len(postal_code) == 6 and postal_code.isalnum():
            postal_codes.append(postal_code.upper())
            print(f"Added: {postal_code.upper()}")
        else:
            print("Invalid postal code format. Please enter a 6-character postal code.")
    
    if not postal_codes:
        print("No postal codes entered. Exiting.")
        return
    
    print(f"\nYou entered {len(postal_codes)} postal codes:")
    for i, code in enumerate(postal_codes, 1):
        print(f"{i}. {code}")
    
    # Update config.py
    update_config(postal_codes)
    
    print(f"\nConfig updated! You can now run the scraper with:")
    print("python main.py")

def update_config(postal_codes):
    """Update the config.py file with the new postal codes"""
    try:
        # Read current config
        with open('config.py', 'r') as f:
            content = f.read()
        
        # Find the POSTAL_CODES section and replace it
        import re
        
        # Create the new postal codes list
        postal_codes_str = ',\n    '.join([f"'{code}'" for code in postal_codes])
        
        # Replace the POSTAL_CODES section
        pattern = r'POSTAL_CODES = \[\s*.*?\s*\]'
        replacement = f'POSTAL_CODES = [\n    {postal_codes_str}\n]'
        
        new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)
        
        # Write back to config.py
        with open('config.py', 'w') as f:
            f.write(new_content)
        
        print(f"\nSuccessfully updated config.py with {len(postal_codes)} postal codes!")
        
    except Exception as e:
        print(f"Error updating config.py: {e}")
        print("Please manually update the POSTAL_CODES list in config.py")

if __name__ == "__main__":
    add_postal_codes() 