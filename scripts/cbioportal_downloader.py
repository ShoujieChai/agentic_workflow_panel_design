#!/usr/bin/env python3
"""
cBioPortal Bladder/Urothelial Cancer Data Downloader

This script downloads mutation and clinical data for 24 bladder/urothelial cancer studies
from cBioPortal using the official Web API.

Author: Generated for bladder cancer research
Date: 2025-08-19
"""

import requests
import pandas as pd
import json
import os
import time
import gc
from typing import Dict, List, Tuple, Optional
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('cbioportal_download.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class CBioPortalDownloader:
    """Class to download data from cBioPortal"""
    
    def __init__(self):
        self.base_url = "https://www.cbioportal.org/api"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (compatible; cBioPortal-Downloader/1.0)'
        })
    
    def get_molecular_profiles(self, study_id: str) -> List[Dict]:
        """Get molecular profiles for a study"""
        try:
            url = f"{self.base_url}/studies/{study_id}/molecular-profiles"
            response = self.session.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to get molecular profiles for {study_id}: {e}")
            return []
    
    def download_mutations_chunked(self, molecular_profile_id: str, study_id: str, output_file: Path) -> int:
        """Download mutations for a study - cBioPortal API doesn't support pagination for mutations"""
        url = f"{self.base_url}/molecular-profiles/{molecular_profile_id}/mutations"
        params = {
            'sampleListId': f"{study_id}_all",
            'projection': 'DETAILED'
        }
        
        try:
            logger.info(f"Downloading all mutations for {study_id} (no pagination)")
            response = self.session.get(url, params=params)
            response.raise_for_status()
            
            mutations = response.json()
            if not mutations:
                logger.warning(f"No mutations found for {study_id}")
                return 0
            
            # Convert to DataFrame and save
            df = pd.DataFrame(mutations)
            df.to_csv(output_file, index=False)
            
            total_mutations = len(mutations)
            logger.info(f"Downloaded {total_mutations} mutations for {study_id}")
            
            return total_mutations
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to download mutations for {study_id}: {e}")
            return 0
    
    def download_clinical_data_chunked(self, study_id: str, output_file: Path, data_type: str = "PATIENT") -> int:
        """Download clinical data for a study - cBioPortal API doesn't support pagination for clinical data"""
        url = f"{self.base_url}/studies/{study_id}/clinical-data"
        params = {
            'clinicalDataType': data_type
        }
        
        try:
            logger.info(f"Downloading all clinical data for {study_id} (no pagination)")
            response = self.session.get(url, params=params)
            response.raise_for_status()
            
            clinical_data = response.json()
            if not clinical_data:
                logger.warning(f"No clinical data found for {study_id}")
                return 0
            
            # Convert to DataFrame and save
            df = pd.DataFrame(clinical_data)
            df.to_csv(output_file, index=False)
            
            total_records = len(clinical_data)
            logger.info(f"Downloaded {total_records} clinical records for {study_id}")
            
            return total_records
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to download clinical data for {study_id}: {e}")
            return 0
    
    def download_study_data(self, study_id: str, output_dir: str) -> Dict:
        """Download all data for a study"""
        study_dir = Path(output_dir) / study_id
        study_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Starting download for study: {study_id}")
        
        # Get molecular profiles
        molecular_profiles = self.get_molecular_profiles(study_id)
        mutation_profile = None
        for profile in molecular_profiles:
            if 'mutations' in profile.get('molecularProfileId', '').lower():
                mutation_profile = profile
                break
        
        if not mutation_profile:
            logger.warning(f"No mutation profile found for {study_id}")
            return {
                'study_id': study_id,
                'status': 'failed',
                'error': 'No mutation profile found',
                'mutations': 0,
                'clinical_records': 0
            }
        
        # Download mutations
        mutations_file = study_dir / 'mutations.csv'
        mutation_count = self.download_mutations_chunked(
            mutation_profile['molecularProfileId'], 
            study_id,
            mutations_file
        )
        
        # Download clinical data
        clinical_file = study_dir / 'clinical_data.csv'
        clinical_count = self.download_clinical_data_chunked(study_id, clinical_file, "PATIENT")
        
        # Save study information
        study_info = {
            'study_id': study_id,
            'molecular_profiles': molecular_profiles,
            'mutation_profile': mutation_profile
        }
        
        with open(study_dir / 'study_info.json', 'w') as f:
            json.dump(study_info, f, indent=2)
        
        # Create download summary
        summary = {
            'study_id': study_id,
            'status': 'completed',
            'mutations': mutation_count,
            'clinical_records': clinical_count,
            'files': {
                'mutations': str(mutations_file),
                'clinical_data': str(clinical_file),
                'study_info': str(study_dir / 'study_info.json')
            }
        }
        
        with open(study_dir / 'download_summary.json', 'w') as f:
            json.dump(summary, f, indent=2)
        
        logger.info(f"Completed download for {study_id}: {mutation_count} mutations, {clinical_count} clinical records")
        return summary

def main():
    """Main function to download all studies"""
    
    # List of bladder/urothelial cancer studies - CORRECT STUDY IDs FROM CBIOPORTAL
    studies = [
        "paired_bladder_2022",           # Bladder Cancer (MSK, Cell Reports 2022) (1659 samples)
        "bladder_msk_2023",              # Bladder Cancer (MSK, Clin Cancer Res 2023) (526 samples)
        "blca_msk_tcga_2020",            # Bladder Cancer (MSK/TCGA, 2020) (476 samples)
        "blca_tcga_gdc",                 # Bladder Urothelial Carcinoma (TCGA, GDC) (413 samples)
        "blca_tcga",                     # Bladder Urothelial Carcinoma (TCGA, Firehose Legacy) (413 samples)
        "blca_tcga_pub_2017",            # Bladder Cancer (TCGA, Cell 2017) (413 samples)
        "blca_tcga_pan_can_atlas_2018",  # Bladder Urothelial Carcinoma (TCGA, PanCancer Atlas) (411 samples)
        "blca_msk_2025",                 # Bladder Cancer (MSK, Eur Urol Open Sci 2025) (308 samples)
        "blca_bcan_hcrn_2022",           # Urothelial Carcinoma (BCAN/HCRN, Nat Commun 2022) (192 samples)
        "blca_msk_2024",                 # Bladder Urothelial Carcinoma (MSKCC, JCO Precis Oncol 2024) (184 samples)
        "blca_tcga_pub",                 # Bladder Urothelial Carcinoma (TCGA, Nature 2014) (131 samples)
        "bladder_columbia_msk_2018",     # Bladder Cancer (Columbia University/MSK, Cell 2018) (130 samples)
        "utuc_msk_2019",                 # Upper Tract Urothelial Carcinoma (MSK, Nat Commun 2020) (119 samples)
        "blca_mskcc_solit_2014",         # Bladder Cancer (MSK, Eur Urol 2014) (109 samples)
        "blca_nmibc_2017",               # Nonmuscle Invasive Bladder Cancer (MSK Eur Urol 2017) (105 samples)
        "blca_bgi",                      # Bladder Urothelial Carcinoma (BGI, Nat Genet 2013) (99 samples)
        "blca_mskcc_solit_2012",         # Bladder Cancer (MSK, J Clin Onco 2013) (97 samples)
        "utuc_mskcc_2015",               # Upper Tract Urothelial Cancer (MSK, Eur Urol 2015) (85 samples)
        "utuc_pdx_msk_2019",             # Upper Tract Urothelial Carcinoma PDX (MSK, Nat Commun 2020) (78 samples)
        "blca_cornell_2016",             # Urothelial Carcinoma (Cornell/Trento, Nat Gen 2016) (72 samples)
        "blca_dfarber_mskcc_2014",       # Bladder Urothelial Carcinoma (DFCI/MSK, Cancer Discov 2014) (50 samples)
        "utuc_cornell_baylor_mdacc_2019", # Upper Tract Urothelial Carcinoma (Cornell/Baylor/MDACC, Nat Commun 2019) (47 samples)
        "blca_plasmacytoid_mskcc_2016",  # Bladder Cancer (MSK, Nat Genet 2016) (34 samples)
        "utuc_igbmc_2021"                # Upper Tract Urothelial Carcinoma (IGBMC, Genome Biology 2021) (30 samples)
    ]
    
    downloader = CBioPortalDownloader()
    output_dir = "cbioportal_bladder_data"
    
    # Create output directory
    Path(output_dir).mkdir(exist_ok=True)
    
    # Download each study
    results = []
    for study_id in studies:
        try:
            result = downloader.download_study_data(study_id, output_dir)
            results.append(result)
            
            # Add delay between studies to be respectful to the server
            time.sleep(1)
            
        except Exception as e:
            logger.error(f"Failed to download {study_id}: {e}")
            results.append({
                'study_id': study_id,
                'status': 'failed',
                'error': str(e),
                'mutations': 0,
                'clinical_records': 0
            })
    
    # Save overall summary
    overall_summary = {
        'total_studies': len(studies),
        'successful': len([r for r in results if r['status'] == 'completed']),
        'failed': len([r for r in results if r['status'] == 'failed']),
        'total_mutations': sum([r.get('mutations', 0) for r in results]),
        'total_clinical_records': sum([r.get('clinical_records', 0) for r in results]),
        'studies': results
    }
    
    with open(f"{output_dir}/download_summary_all_studies.json", 'w') as f:
        json.dump(overall_summary, f, indent=2)
    
    logger.info("=" * 60)
    logger.info("DOWNLOAD COMPLETE!")
    logger.info(f"Total studies: {overall_summary['total_studies']}")
    logger.info(f"Successful: {overall_summary['successful']}")
    logger.info(f"Failed: {overall_summary['failed']}")
    logger.info(f"Total mutations: {overall_summary['total_mutations']:,}")
    logger.info(f"Total clinical records: {overall_summary['total_clinical_records']:,}")

if __name__ == "__main__":
    main()
