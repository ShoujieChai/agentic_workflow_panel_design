# Phase 1: cBioPortal Data Download and Integration

## Objective
Download mutation and clinical data for bladder/urothelial cancer studies from cBioPortal using the official Web API to create a comprehensive multi-cohort dataset for gene panel design.

## Task Description
Retrieve comprehensive genomic and clinical data from cBioPortal for bladder and upper tract urothelial cancer studies. This phase establishes the foundation for downstream analysis by providing harmonized, linked datasets across multiple cohorts.

## Technical Requirements

### Data Sources
- **Primary Source**: cBioPortal Web API (https://docs.cbioportal.org/web-api-and-clients/)
- **Reference Implementation**: Use existing `cbioportal_downloader.py` script as template
- **Target Studies**: All bladder/urothelial cancer studies available in cBioPortal

### Data Types to Retrieve

#### 1. Mutation Data (MAF-like format)
- Sample IDs (preserve for linking)
- Gene symbols and identifiers
- Mutation type (SNV, indel, CNV, etc.)
- Coding change (amino acid changes)
- Genomic coordinates (chromosome, position)
- Variant classification (driver, passenger, etc.)
- Allele frequency information
- Validation status

#### 2. Clinical Data (Patient-level)
- Patient demographics (age, gender, race/ethnicity)
- Tumor characteristics (stage, grade, histology)
- Treatment information (surgery, chemotherapy, immunotherapy)
- Clinical outcomes (survival, recurrence, response)
- Sample collection metadata

### API Implementation Guidelines

#### Endpoints to Use
```
GET /studies - List all available studies
GET /studies/{studyId} - Get study metadata
GET /studies/{studyId}/clinical-data - Download clinical data
GET /studies/{studyId}/mutations - Download mutation data
GET /studies/{studyId}/samples - Get sample information
```

#### Data Quality Requirements
- **Sample ID Preservation**: Maintain exact sample identifiers for linking mutation and clinical data
- **Data Validation**: Verify data completeness and format consistency
- **Error Handling**: Implement robust error handling for API failures
- **Rate Limiting**: Respect API rate limits and implement appropriate delays

### Output Structure

#### Individual Study Files
```
cbioportal_bladder_data/
├── {study_id}/
│   ├── clinical_data.csv
│   ├── mutations.csv
│   ├── study_info.json
│   └── download_summary.json
```

#### Master Files
- `master_clinical_data.csv` - Combined clinical data across all studies
- `master_mutations.csv` - Combined mutation data across all studies
- `download_summary_all_studies.json` - Comprehensive download metadata

### Data Processing Steps

1. **Study Discovery**
   - Query cBioPortal API for all bladder/urothelial cancer studies
   - Filter studies by cancer type and data availability
   - Generate study metadata summary

2. **Data Download**
   - Download clinical data for each study
   - Download mutation data for each study
   - Preserve sample IDs and study identifiers
   - Generate download logs and error reports

3. **Data Validation**
   - Verify data format consistency
   - Check for missing critical fields
   - Validate sample ID linking between clinical and mutation data
   - Generate data quality reports

4. **Data Integration**
   - Combine clinical data across studies
   - Combine mutation data across studies
   - Maintain study-level annotations
   - Generate master dataset summaries

### Quality Control Metrics

#### Clinical Data QC
- Total number of patients per study
- Number of clinical attributes per study
- Missing data rates for key variables
- Data format consistency across studies

#### Mutation Data QC
- Total number of mutations per study
- Number of unique genes per study
- Mutation type distribution
- Sample coverage (mutations per sample)

### Expected Deliverables

1. **Raw Data Files**
   - Individual study clinical and mutation data
   - Download logs and error reports
   - Study metadata and summaries

2. **Master Datasets**
   - `master_clinical_data.csv` - Unified clinical dataset
   - `master_mutations.csv` - Unified mutation dataset
   - Data combination summary report

3. **Documentation**
   - Download summary with study counts and data volumes
   - Data quality assessment report
   - API usage logs and error handling documentation

### Success Criteria
- ✅ All available bladder/urothelial cancer studies downloaded
- ✅ Sample IDs preserved and linkable between clinical and mutation data
- ✅ Master datasets created with consistent formatting
- ✅ Data quality validated and documented
- ✅ Ready for downstream cohort analysis and mutation prevalence studies

### Reference Implementation
- **Script**: `scripts/cbioportal_downloader.py`
- **Documentation**: cBioPortal Web API documentation
- **Replay Link**: https://app.getkepler.ai/replay/f7f15625-f6ea-4913-9c94-b2244e83445e

### Next Phase
Output from this phase feeds directly into Phase 2: Intelligent Mutation Analysis, where the master datasets will be used for cohort characterization and mutation pattern analysis.
