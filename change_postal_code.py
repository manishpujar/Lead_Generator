#!/usr/bin/env python3
"""
Simple script to change postal codes for the scraper
"""

def change_postal_codes():
    """Change postal codes in config.py"""
    
    print("=" * 50)
    print("Canada411 Postal Code Changer")
    print("=" * 50)
    
    print("\nCurrent postal codes in config.py:")
    with open('config.py', 'r') as f:
        content = f.read()
        # Find the POSTAL_CODES section
        start = content.find('POSTAL_CODES = [')
        end = content.find(']', start) + 1
        postal_section = content[start:end]
        print(postal_section)
    
    print("\nOptions:")
    print("1. Add a single postal code")
    print("2. Replace all postal codes")
    print("3. View current postal codes")
    print("4. Exit")
    
    choice = input("\nEnter your choice (1-4): ")
    
    if choice == '1':
        new_code = input("Enter the new postal code: ").strip().upper()
        if len(new_code) == 6:  # Canadian postal code format
            # Read current config
            with open('config.py', 'r') as f:
                lines = f.readlines()
            
            # Find and modify the POSTAL_CODES section
            for i, line in enumerate(lines):
                if 'POSTAL_CODES = [' in line:
                    # Find the closing bracket
                    for j in range(i, len(lines)):
                        if ']' in lines[j]:
                            # Add new postal code before the closing bracket
                            lines[j] = f"    '{new_code}',\n" + lines[j]
                            break
                    break
            
            # Write back to config
            with open('config.py', 'w') as f:
                f.writelines(lines)
            
            print(f"Added postal code: {new_code}")
        
        else:
            print("Invalid postal code format. Use format like 'M5V3A8'")
    
    elif choice == '2':
        print("Enter new postal codes (one per line, press Enter twice when done):")
        new_codes = []
        while True:
            code = input().strip().upper()
            if code == '':
                break
            if len(code) == 6:
                new_codes.append(code)
            else:
                print(f"Invalid postal code: {code}")
        
        if new_codes:
            # Read current config
            with open('config.py', 'r') as f:
                lines = f.readlines()
            
            # Find and replace the POSTAL_CODES section
            for i, line in enumerate(lines):
                if 'POSTAL_CODES = [' in line:
                    # Find the closing bracket
                    for j in range(i, len(lines)):
                        if ']' in lines[j]:
                            # Replace the entire section
                            new_section = ['POSTAL_CODES = [\n']
                            for code in new_codes:
                                new_section.append(f"    '{code}',\n")
                            new_section.append(']\n')
                            
                            lines[i:j+1] = new_section
                            break
                    break
            
            # Write back to config
            with open('config.py', 'w') as f:
                f.writelines(lines)
            
            print(f"Updated postal codes: {new_codes}")
    
    elif choice == '3':
        print("\nCurrent postal codes:")
        with open('config.py', 'r') as f:
            content = f.read()
            start = content.find('POSTAL_CODES = [')
            end = content.find(']', start) + 1
            print(content[start:end])
    
    elif choice == '4':
        print("Exiting...")
    
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    change_postal_codes() 