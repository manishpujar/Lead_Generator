import pandas as pd
import os
import re
from datetime import datetime
from config import EXCEL_FILENAME, CSV_COLUMNS, APPEND_TO_EXISTING, CREATE_NEW_FILES

class DataProcessor:
    def __init__(self, postal_code=None):
        # Generate filename based on settings
        if CREATE_NEW_FILES:
            # Create filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            base_name = EXCEL_FILENAME.replace('.xlsx', '').replace('.csv', '')
            self.excel_filename = f"{base_name}_{timestamp}.xlsx"
            print(f"Creating new file: {self.excel_filename}")
        else:
            # Use the base filename
            self.excel_filename = EXCEL_FILENAME
        
        self.columns = CSV_COLUMNS
        self.existing_data = self.load_existing_data()
    
    def extract_street_name(self, address):
        """
        Extract street name from address format: Street number, Street Name, Unit number (optional), Place, ON, Zip code
        Returns the street name (e.g., 'Main Street', 'Oak Avenue')
        """
        if pd.isna(address) or not address:
            return "Unknown Street"
        
        # Remove extra whitespace and split by comma
        address_parts = [part.strip() for part in str(address).split(',')]
        
        if len(address_parts) < 2:
            return "Unknown Street"
        
        # The street name is typically the second part (after street number)
        # But we need to handle cases where there might be unit numbers
        street_part = address_parts[1]
        
        # Remove common unit indicators and clean up
        street_part = re.sub(r'\b(Unit|Apt|Suite|#)\s*\d+', '', street_part, flags=re.IGNORECASE)
        street_part = street_part.strip()
        
        # If street_part is empty or just whitespace, try the next part
        if not street_part and len(address_parts) > 2:
            street_part = address_parts[2]
            street_part = re.sub(r'\b(Unit|Apt|Suite|#)\s*\d+', '', street_part, flags=re.IGNORECASE)
            street_part = street_part.strip()
        
        # If still empty, return the first non-empty part
        if not street_part:
            for part in address_parts:
                cleaned_part = re.sub(r'\b(Unit|Apt|Suite|#)\s*\d+', '', part, flags=re.IGNORECASE).strip()
                if cleaned_part and cleaned_part not in ['ON', 'Ontario']:
                    street_part = cleaned_part
                    break
        
        return street_part if street_part else "Unknown Street"
    
    def group_by_street_name(self, df):
        """
        Group contacts by street name and sort them so all contacts from the same address are together
        """
        if df.empty:
            return df
        
        # Add a temporary street name column for sorting
        df_copy = df.copy()
        df_copy['_temp_street_name'] = df_copy['Address'].apply(self.extract_street_name)
        
        # Sort by street name first, then by address to keep similar addresses together
        df_sorted = df_copy.sort_values(['_temp_street_name', 'Address'])
        
        # Remove the temporary column
        df_sorted = df_sorted.drop('_temp_street_name', axis=1)
        
        return df_sorted
    
    def load_existing_data(self):
        """Load existing Excel data if it exists and APPEND_TO_EXISTING is True"""
        if APPEND_TO_EXISTING and os.path.exists(self.excel_filename):
            try:
                return pd.read_excel(self.excel_filename)
            except Exception as e:
                print(f"Error loading existing Excel file: {e}")
                return pd.DataFrame(columns=self.columns)
        else:
            # Start fresh - don't load existing data
            if APPEND_TO_EXISTING:
                print("Starting fresh - not loading existing data")
            else:
                print("APPEND_TO_EXISTING is False - starting fresh")
            return pd.DataFrame(columns=self.columns)
    
    def add_entries(self, new_entries):
        """Add new entries to the Excel file"""
        print(f"DEBUG - DataProcessor.add_entries called with {len(new_entries)} entries")
        print(f"DEBUG - First few entries: {new_entries[:3]}")
        
        if not new_entries:
            print("DEBUG - No new entries to add")
            return
        
        # Convert new entries to DataFrame
        new_df = pd.DataFrame(new_entries, columns=self.columns)
        print(f"DEBUG - Created DataFrame with {len(new_df)} rows")
        
        # Combine with existing data
        combined_df = pd.concat([self.existing_data, new_df], ignore_index=True)
        print(f"DEBUG - Combined DataFrame has {len(combined_df)} rows")
        
        # Remove duplicates based on phone number only, keep the first occurrence (original)
        combined_df = combined_df.drop_duplicates(subset=['Phone'], keep='first')
        print(f"DEBUG - After phone deduplication: {len(combined_df)} rows")
        
        # Update existing data
        self.existing_data = combined_df
        
        # Save to Excel
        self.save_to_excel()
        
        print(f"Added {len(new_entries)} new entries. Total entries: {len(self.existing_data)}")
    
    def save_to_excel(self):
        """Save data to Excel file, grouped by street name"""
        try:
            # Group contacts by street name before saving
            grouped_data = self.group_by_street_name(self.existing_data)
            
            # Save the grouped data to Excel only (single file)
            grouped_data.to_excel(self.excel_filename, index=False, engine='openpyxl')
            print(f"Data grouped by street name and saved to {self.excel_filename}")
            
        except Exception as e:
            print(f"Error saving Excel file: {e}")
            # Fallback to CSV if Excel fails
            csv_filename = self.excel_filename.replace('.xlsx', '.csv')
            try:
                grouped_data = self.group_by_street_name(self.existing_data)
                grouped_data.to_csv(csv_filename, index=False)
                print(f"Fallback: Data grouped by street name and saved to {csv_filename}")
            except Exception as csv_error:
                print(f"Error saving CSV file: {csv_error}")
    
    def get_existing_phones(self):
        """Get list of existing phone numbers for quick duplicate checking"""
        return set(self.existing_data['Phone'].dropna().tolist())
    
    def get_statistics(self):
        """Get statistics about the collected data"""
        if self.existing_data.empty:
            return "No data collected yet"
        
        # Group by street name for statistics
        street_names = self.existing_data['Address'].apply(self.extract_street_name)
        unique_streets = street_names.nunique()
        
        stats = {
            'total_entries': len(self.existing_data),
            'unique_phones': self.existing_data['Phone'].nunique(),
            'unique_names': self.existing_data['Name'].nunique(),
            'unique_streets': unique_streets,
            'postal_codes': self.existing_data['Postal_Code'].unique().tolist()
        }
        
        return stats
    
    def process_existing_csv_by_street_name(self, input_csv_path, output_csv_path=None):
        """
        Process an existing CSV file and group contacts by street name
        Useful for reorganizing already scraped data
        
        Args:
            input_csv_path (str): Path to the input CSV file
            output_csv_path (str): Path for the output CSV file (optional)
        """
        try:
            # Read the existing CSV
            print(f"Reading CSV file: {input_csv_path}")
            df = pd.read_csv(input_csv_path)
            
            if df.empty:
                print("CSV file is empty")
                return
            
            print(f"Original data: {len(df)} entries")
            
            # Check if Address column exists
            if 'Address' not in df.columns:
                print("Error: 'Address' column not found in CSV file")
                print(f"Available columns: {list(df.columns)}")
                return
            
            # Group by street name
            grouped_df = self.group_by_street_name(df)
            
            # Determine output path
            if output_csv_path is None:
                base_name = input_csv_path.replace('.csv', '').replace('.xlsx', '')
                output_csv_path = f"{base_name}_grouped_by_street.csv"
            
            # Save the grouped data
            grouped_df.to_csv(output_csv_path, index=False)
            print(f"Data grouped by street name and saved to: {output_csv_path}")
            
            # Print some statistics
            street_names = df['Address'].apply(self.extract_street_name)
            unique_streets = street_names.nunique()
            print(f"Total entries: {len(df)}")
            print(f"Unique street names: {unique_streets}")
            
            # Show some examples of grouping
            print("\nExample of street name grouping:")
            for i, (street_name, group) in enumerate(grouped_df.groupby(street_names)):
                if i < 5:  # Show first 5 streets
                    print(f"  {street_name}: {len(group)} contacts")
                else:
                    break
            
            return output_csv_path
            
        except Exception as e:
            print(f"Error processing CSV file: {e}")
            return None 