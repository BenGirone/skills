#!/usr/bin/env python3
"""
CSV Processor Template
This template provides a boilerplate for common CSV operations.
Modify as needed for specific tasks.
"""

import pandas as pd
import sys
import os

# Configuration
INPUT_FILE = 'input.csv'  # Replace with actual filename
OUTPUT_FILE = INPUT_FILE   # Default: in-place editing (change if creating new file)
IN_PLACE = True            # Set to False to create new file

def load_csv(filename):
    """Load CSV file with error handling."""
    if not os.path.exists(filename):
        raise FileNotFoundError(f"File not found: {filename}")
    
    try:
        df = pd.read_csv(filename)
        print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
        print(f"Columns: {', '.join(df.columns.tolist())}")
        return df
    except Exception as e:
        raise Exception(f"Error loading CSV: {e}")

def process_data(df):
    """
    Main processing function.
    Modify this function to implement the desired operation.
    """
    # Example: Filter rows (replace with actual operation)
    # df = df[df['column'] > value]
    
    # Example: Add column (replace with actual operation)
    # df['new_column'] = df['column1'] + df['column2']
    
    # Example: Modify column (replace with actual operation)
    # df['column'] = df['column'].apply(lambda x: transformation(x))
    
    # Example: Remove column (replace with actual operation)
    # df = df.drop(columns=['column_to_remove'])
    
    return df

def save_csv(df, filename):
    """Save DataFrame to CSV with error handling."""
    try:
        df.to_csv(filename, index=False)
        print(f"Successfully saved {len(df)} rows to {filename}")
    except Exception as e:
        raise Exception(f"Error saving CSV: {e}")

def main():
    """Main execution function."""
    try:
        # Load data
        df = load_csv(INPUT_FILE)
        
        # Show initial state
        print(f"\nInitial shape: {df.shape}")
        print(f"Initial columns: {df.columns.tolist()}")
        
        # Process data
        df = process_data(df)
        
        # Show final state
        print(f"\nFinal shape: {df.shape}")
        print(f"Final columns: {df.columns.tolist()}")
        
        # Save result
        if IN_PLACE:
            save_csv(df, OUTPUT_FILE)
        else:
            save_csv(df, OUTPUT_FILE)
            print(f"Original file preserved: {INPUT_FILE}")
        
        print("\nOperation completed successfully!")
        
    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
