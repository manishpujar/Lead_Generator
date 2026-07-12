#!/usr/bin/env python3
"""
Utility script to group existing CSV files by street name
This script can be used to reorganize already scraped data
"""

import os
import sys
from data_processor import DataProcessor

def main():
    """Main function to process CSV files by street name"""
    print("=" * 60)
    print("CSV Street Name Grouping Utility")
    print("=" * 60)
    
    if len(sys.argv) < 2:
        print("Usage: python group_by_street.py <input_csv_file> [output_csv_file]")
        print("\nExamples:")
        print("  python group_by_street.py leads_data.csv")
        print("  python group_by_street.py leads_data.csv grouped_leads.csv")
        print("\nThis will group all contacts by street name so contacts from the same address are together.")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found")
        sys.exit(1)
    
    # Check file extension
    if not input_file.lower().endswith(('.csv', '.xlsx')):
        print(f"Error: Input file must be CSV or Excel format")
        sys.exit(1)
    
    print(f"Processing file: {input_file}")
    if output_file:
        print(f"Output will be saved to: {output_file}")
    else:
        print("Output filename will be auto-generated")
    
    # Initialize data processor
    processor = DataProcessor()
    
    # Process the file
    result = processor.process_existing_csv_by_street_name(input_file, output_file)
    
    if result:
        print(f"\n✅ Success! Grouped data saved to: {result}")
        print("\nThe contacts are now organized by street name.")
        print("All contacts from the same address will be grouped together.")
    else:
        print("\n❌ Failed to process the file. Check the error messages above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
