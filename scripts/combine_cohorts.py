#!/usr/bin/env python3
"""
Script to analyze format consistency across 24 bladder cancer cohorts
and combine clinical and mutation data into master files if formats are compatible.
"""

import os
import pandas as pd
import glob
from pathlib import Path
import json

def analyze_cohort_formats():
    """Analyze the format consistency across all cohorts."""
    
    # Get all cohort directories
    base_dir = "cbioportal_bladder_data"
    cohort_dirs = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d)) and d != "__pycache__"]
    
    print(f"Found {len(cohort_dirs)} cohorts:")
    for cohort in sorted(cohort_dirs):
        print(f"  - {cohort}")
    
    # Analyze clinical data formats
    print("\n=== CLINICAL DATA FORMAT ANALYSIS ===")
    clinical_formats = {}
    clinical_files = []
    
    for cohort in cohort_dirs:
        clinical_file = os.path.join(base_dir, cohort, "clinical_data.csv")
        if os.path.exists(clinical_file):
            try:
                # Read just the header to get column names
                df = pd.read_csv(clinical_file, nrows=0)
                columns = tuple(df.columns.tolist())
                clinical_formats[cohort] = columns
                clinical_files.append(clinical_file)
                
                # Also get a sample of data to check data types
                sample_df = pd.read_csv(clinical_file, nrows=5)
                print(f"{cohort}: {len(sample_df)} columns - {columns}")
                
            except Exception as e:
                print(f"Error reading {cohort}: {e}")
    
    # Analyze mutation data formats
    print("\n=== MUTATION DATA FORMAT ANALYSIS ===")
    mutation_formats = {}
    mutation_files = []
    
    for cohort in cohort_dirs:
        mutation_file = os.path.join(base_dir, cohort, "mutations.csv")
        if os.path.exists(mutation_file):
            try:
                # Read just the header to get column names
                df = pd.read_csv(mutation_file, nrows=0)
                columns = tuple(df.columns.tolist())
                mutation_formats[cohort] = columns
                mutation_files.append(mutation_file)
                
                # Also get a sample of data to check data types
                sample_df = pd.read_csv(mutation_file, nrows=5)
                print(f"{cohort}: {len(sample_df)} columns - {columns}")
                
            except Exception as e:
                print(f"Error reading {cohort}: {e}")
    
    # Check format consistency
    print("\n=== FORMAT CONSISTENCY CHECK ===")
    
    # Clinical data consistency
    clinical_column_sets = set(clinical_formats.values())
    if len(clinical_column_sets) == 1:
        print("✓ CLINICAL DATA: All cohorts have the same column format")
        clinical_columns = list(clinical_column_sets)[0]
        print(f"  Columns: {clinical_columns}")
    else:
        print("✗ CLINICAL DATA: Inconsistent column formats detected")
        for i, columns in enumerate(clinical_column_sets):
            print(f"  Format {i+1}: {columns}")
    
    # Mutation data consistency
    mutation_column_sets = set(mutation_formats.values())
    if len(mutation_column_sets) == 1:
        print("✓ MUTATION DATA: All cohorts have the same column format")
        mutation_columns = list(mutation_column_sets)[0]
        print(f"  Columns: {mutation_columns}")
    else:
        print("✗ MUTATION DATA: Inconsistent column formats detected")
        for i, columns in enumerate(mutation_column_sets):
            print(f"  Format {i+1}: {columns}")
    
    return clinical_files, mutation_files, clinical_column_sets, mutation_column_sets

def combine_clinical_data(clinical_files, output_file="cbioportal_bladder_data/master_clinical_data.csv"):
    """Combine all clinical data files into one master file."""
    
    print(f"\n=== COMBINING CLINICAL DATA ===")
    print(f"Combining {len(clinical_files)} clinical data files...")
    
    combined_data = []
    total_rows = 0
    
    for file_path in clinical_files:
        cohort_name = os.path.basename(os.path.dirname(file_path))
        print(f"Processing {cohort_name}...")
        
        try:
            df = pd.read_csv(file_path)
            print(f"  - {len(df)} rows")
            combined_data.append(df)
            total_rows += len(df)
        except Exception as e:
            print(f"  - Error reading {file_path}: {e}")
    
    if combined_data:
        # Combine all dataframes
        master_clinical = pd.concat(combined_data, ignore_index=True)
        print(f"\nCombined clinical data: {len(master_clinical)} total rows")
        
        # Save to file
        master_clinical.to_csv(output_file, index=False)
        print(f"Saved to: {output_file}")
        
        # Print summary statistics
        print(f"\nClinical data summary:")
        print(f"  Total patients: {master_clinical['uniquePatientKey'].nunique()}")
        print(f"  Total studies: {master_clinical['studyId'].nunique()}")
        print(f"  Clinical attributes: {master_clinical['clinicalAttributeId'].nunique()}")
        
        return master_clinical
    else:
        print("No clinical data to combine")
        return None

def combine_mutation_data(mutation_files, output_file="cbioportal_bladder_data/master_mutations.csv"):
    """Combine all mutation data files into one master file."""
    
    print(f"\n=== COMBINING MUTATION DATA ===")
    print(f"Combining {len(mutation_files)} mutation data files...")
    
    combined_data = []
    total_rows = 0
    
    for file_path in mutation_files:
        cohort_name = os.path.basename(os.path.dirname(file_path))
        print(f"Processing {cohort_name}...")
        
        try:
            df = pd.read_csv(file_path)
            print(f"  - {len(df)} rows")
            combined_data.append(df)
            total_rows += len(df)
        except Exception as e:
            print(f"  - Error reading {file_path}: {e}")
    
    if combined_data:
        # Combine all dataframes
        master_mutations = pd.concat(combined_data, ignore_index=True)
        print(f"\nCombined mutation data: {len(master_mutations)} total rows")
        
        # Save to file
        master_mutations.to_csv(output_file, index=False)
        print(f"Saved to: {output_file}")
        
        # Print summary statistics
        print(f"\nMutation data summary:")
        print(f"  Total samples: {master_mutations['uniqueSampleKey'].nunique()}")
        print(f"  Total patients: {master_mutations['uniquePatientKey'].nunique()}")
        print(f"  Total studies: {master_mutations['studyId'].nunique()}")
        print(f"  Total genes: {master_mutations['entrezGeneId'].nunique()}")
        
        return master_mutations
    else:
        print("No mutation data to combine")
        return None

def main():
    """Main function to analyze and combine cohort data."""
    
    print("BLADDER CANCER COHORT DATA ANALYSIS AND COMBINATION")
    print("=" * 60)
    
    # Analyze formats
    clinical_files, mutation_files, clinical_formats, mutation_formats = analyze_cohort_formats()
    
    # Check if we can combine the data
    can_combine_clinical = len(clinical_formats) == 1
    can_combine_mutations = len(mutation_formats) == 1
    
    print(f"\n=== COMBINATION DECISION ===")
    print(f"Clinical data can be combined: {can_combine_clinical}")
    print(f"Mutation data can be combined: {can_combine_mutations}")
    
    # Combine data if formats are consistent
    if can_combine_clinical:
        master_clinical = combine_clinical_data(clinical_files)
    else:
        print("\nSkipping clinical data combination due to format inconsistencies")
        master_clinical = None
    
    if can_combine_mutations:
        master_mutations = combine_mutation_data(mutation_files)
    else:
        print("\nSkipping mutation data combination due to format inconsistencies")
        master_mutations = None
    
    # Generate summary report
    print(f"\n=== SUMMARY REPORT ===")
    print(f"Analysis completed successfully!")
    
    if master_clinical is not None:
        print(f"✓ Master clinical data created: {len(master_clinical)} rows")
    else:
        print(f"✗ Clinical data combination failed or skipped")
    
    if master_mutations is not None:
        print(f"✓ Master mutation data created: {len(master_mutations)} rows")
    else:
        print(f"✗ Mutation data combination failed or skipped")

if __name__ == "__main__":
    main()

