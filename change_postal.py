#!/usr/bin/env python3
"""
Simple script to change one postal code at a time
"""

def change_postal_code():
    """Change the single postal code in config.py"""
    
    print("=" * 50)
    print("Canada411 Single Postal Code Changer")
    print("=" * 50)
    
    # Read current postal code
    with open('config.py', 'r') as f:
        content = f.read()
        # Find the current postal code
        import re
        match = re.search(r"'([A-Z0-9]{6})'", content)
        if match:
            current_code = match.group(1)
            print(f"Current postal code: {current_code}")
        else:
            print("No postal code found in config.py")
            return
    
    print("\nPopular Canadian Postal Codes:")
    print("N0R1G0 - Harrow, ON")
    print("M5V3A8 - Toronto Downtown")
    print("V6B1A1 - Vancouver Downtown")
    print("H2Y1C6 - Montreal Downtown")
    print("T2P1J9 - Calgary Downtown")
    print("B3J1K9 - Halifax Downtown")
    print("K1P1J1 - Ottawa Downtown")
    
    new_code = input("\nEnter new postal code (or press Enter to keep current): ").strip().upper()
    
    if new_code == '':
        print("Keeping current postal code")
        return
    
    if len(new_code) != 6:
        print("Invalid postal code format. Use format like 'M5V3A8'")
        return
    
    # Update the config file
    with open('config.py', 'r') as f:
        content = f.read()
    
    # Replace the postal code
    new_content = re.sub(r"'([A-Z0-9]{6})'", f"'{new_code}'", content)
    
    with open('config.py', 'w') as f:
        f.write(new_content)
    
    print(f"Changed postal code from {current_code} to {new_code}")
    print("Now run: py main.py")

if __name__ == "__main__":
    change_postal_code() 