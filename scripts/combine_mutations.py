#!/usr/bin/env python3
"""
Script to combine mutation data with format standardization.
Handles the different column formats across cohorts by adding missing columns.
"""

import os
import pandas as pd
import glob
from pathlib import Path

def get_standard_mutation_columns():
    """Define the standard column order for mutation data."""
    return [
        'uniqueSampleKey', 'uniquePatientKey', 'molecularProfileId', 'sampleId', 
        'patientId', 'entrezGeneId', 'gene', 'studyId', 'center', 'mutationStatus', 
        'validationStatus', 'tumorAltCount', 'tumorRefCount', 'normalAltCount', 
        'normalRefCount', 'startPosition', 'endPosition', 'referenceAllele', 
        'proteinChange', 'mutationType', 'ncbiBuild', 'variantType', 'chr', 
        'variantAllele', 'refseqMrnaId', 'proteinPosStart', 'proteinPosEnd', 'keyword'
    ]

def standardize_mutation_dataframe(df, cohort_name):
    """Standardize a mutation dataframe by adding missing columns with default values."""
    
    standard_columns = get_standard_mutation_columns()
    current_columns = df.columns.tolist()
    
    print(f"  Standardizing {cohort_name}: {len(current_columns)} -> {len(standard_columns)} columns")
    
    # Add missing columns with default values
    for col in standard_columns:
        if col not in current_columns:
            if col in ['tumorAltCount', 'tumorRefCount', 'normalAltCount', 'normalRefCount']:
                df[col] = 0  # Default count values
            elif col in ['proteinPosStart', 'proteinPosEnd']:
                df[col] = -1  # Default position values
            else:
                df[col] = 'NA'  # Default string values
    
    # Reorder columns to match standard order
    df = df[standard_columns]
    
    return df

def combine_mutation_data_standardized():
    """Combine all mutation data files with format standardization."""
    
    print("=== COMBINING MUTATION DATA WITH STANDARDIZATION ===")
    
    base_dir = "cbioportal_bladder_data"
    cohort_dirs = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d)) and d != "__pycache__"]
    
    combined_data = []
    total_rows = 0
    
    for cohort in sorted(cohort_dirs):
        mutation_file = os.path.join(base_dir, cohort, "mutations.csv")
        
        if os.path.exists(mutation_file):
            print(f"Processing {cohort}...")
            
            try:
                df = pd.read_csv(mutation_file)
                print(f"  - Original: {len(df)} rows, {len(df.columns)} columns")
                
                # Standardize the dataframe
                df_standardized = standardize_mutation_dataframe(df, cohort)
                
                combined_data.append(df_standardized)
                total_rows += len(df)
                
                print(f"  - Standardized: {len(df_standardized)} rows, {len(df_standardized.columns)} columns")
                
            except Exception as e:
                print(f"  - Error processing {cohort}: {e}")
    
    if combined_data:
        # Combine all dataframes
        master_mutations = pd.concat(combined_data, ignore_index=True)
        print(f"\nCombined mutation data: {len(master_mutations)} total rows")
        
        # Save to file
        output_file = "cbioportal_bladder_data/master_mutations.csv"
        master_mutations.to_csv(output_file, index=False)
        print(f"Saved to: {output_file}")
        
        # Print summary statistics
        print(f"\nMutation data summary:")
        print(f"  Total samples: {master_mutations['uniqueSampleKey'].nunique()}")
        print(f"  Total patients: {master_mutations['uniquePatientKey'].nunique()}")
        print(f"  Total studies: {master_mutations['studyId'].nunique()}")
        print(f"  Total genes: {master_mutations['entrezGeneId'].nunique()}")
        print(f"  Total mutations: {len(master_mutations)}")
        
        # Print column information
        print(f"\nColumn information:")
        for col in master_mutations.columns:
            non_null_count = master_mutations[col].notna().sum()
            null_count = master_mutations[col].isna().sum()
            print(f"  {col}: {non_null_count} non-null, {null_count} null")
        
        return master_mutations
    else:
        print("No mutation data to combine")
        return None

def main():
    """Main function to combine mutation data with standardization."""
    
    print("MUTATION DATA COMBINATION WITH FORMAT STANDARDIZATION")
    print("=" * 60)
    
    master_mutations = combine_mutation_data_standardized()
    
    if master_mutations is not None:
        print(f"\n✓ Successfully created master mutation file with {len(master_mutations)} rows")
    else:
        print(f"\n✗ Failed to create master mutation file")

if __name__ == "__main__":
    main()

