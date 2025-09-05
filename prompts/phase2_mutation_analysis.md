# Phase 2: Intelligent Mutation Analysis and Cohort Characterization

## Objective
Perform comprehensive analysis of bladder and upper tract urothelial cancer cohorts using the master mutation and clinical datasets to identify mutation patterns, stratify by clinical subsets, and generate publication-ready visualizations.

## Task Description
Analyze the combined mutation and clinical data from Phase 1 to characterize mutation prevalence across different urothelial cancer subtypes, identify key genomic patterns, and create visualizations for downstream panel optimization.

## Input Data
- **Primary Input**: `master_mutations.csv` - Combined mutation data across all studies
- **Secondary Input**: `master_clinical_data.csv` - Combined clinical data across all studies
- **Data Source**: Output from Phase 1 cBioPortal data download

## Analysis Workflow

### Step 1: Cohort Summary Generation

#### Required Metrics per Study
- **Patient Count**: Total number of patients with clinical data
- **Gene Diversity**: Number of unique genes with mutations
- **Mutation Burden**: Median number of mutations per patient
- **Sample Coverage**: Number of samples with mutation data

#### Output Format
```csv
study_id,patient_count,unique_genes,median_mutations_per_patient,samples_with_mutations
blca_tcga,412,15432,45.2,412
bladder_msk_2023,89,8934,38.7,89
...
TOTALS,5364,18139,42.1,4949
```

### Step 2: Clinical Subgroup Assignment

#### Urothelial Cancer Subset Classification
Based on tumor stage information, classify patients into clinical subsets:

| Subset | Stage Criteria | Description |
|--------|----------------|-------------|
| `BLADDER_NMIBC` | Ta, T1, Tis | Bladder non-muscle invasive |
| `BLADDER_MIBC` | ≥T2 | Bladder muscle invasive |
| `UTUC_NMI` | Ta, T1 | Upper tract non-muscle invasive |
| `UTUC_MI` | ≥T2 | Upper tract muscle invasive |
| `UNKNOWN` | TX, missing, unreported | Unknown or missing stage |

#### Additional Flags
- **CIS Flag**: `cis_flag = 1` if Tis (carcinoma in situ) is present, otherwise `0`
- **Stage Validation**: Flag patients with conflicting or ambiguous stage information

#### Implementation Requirements
- Handle missing stage data appropriately
- Validate stage classifications against clinical guidelines
- Generate subset assignment summary with counts per category

### Step 3: Mutation Prevalence Analysis

#### Gene-Level Analysis
For each gene, calculate:
- **Overall Prevalence**: Mutation frequency across all patients
- **Subset-Specific Prevalence**: Mutation frequency within each clinical subset
- **Patient Counts**: Number of patients with mutations (overall and per subset)
- **Mutation Types**: Distribution of mutation types per gene

#### Stratification Rules
- **Overall Totals**: Include all patients (including UNKNOWN subset)
- **Subset-Specific**: Exclude UNKNOWN subset from individual subset calculations
- **Cross-Subset Comparison**: Enable comparison between BLADDER_NMIBC, BLADDER_MIBC, UTUC_NMI, UTUC_MI

#### Output Format
```csv
gene,overall_patients,overall_prevalence,bladder_nmibc_patients,bladder_nmibc_prevalence,bladder_mibc_patients,bladder_mibc_prevalence,utuc_nmi_patients,utuc_nmi_prevalence,utuc_mi_patients,utuc_mi_prevalence
TP53,2847,53.1,892,45.2,1234,67.8,234,38.9,487,72.1
...
```

### Step 4: Ranked Gene Table Generation

#### Ranking Criteria
1. **Overall Prevalence** (primary)
2. **Cross-Subset Consistency** (secondary)
3. **Clinical Relevance** (tertiary)

#### Table Structure
- **Gene Symbol**: Official gene name
- **Overall Metrics**: Patient count, prevalence percentage
- **Subset Metrics**: Patient counts and prevalence for each subset
- **Ranking Score**: Composite score for panel optimization
- **Clinical Notes**: Known cancer relevance and therapeutic implications

### Step 5: Visualization Generation

#### Required Visualizations

##### 1. Bar Plot: Most Prevalent Mutated Genes (Overall)
- **Top 20 genes** by overall mutation prevalence
- **X-axis**: Gene symbols
- **Y-axis**: Mutation prevalence percentage
- **Color coding**: By mutation type or clinical significance
- **Publication quality**: High resolution, clear labels, professional styling

##### 2. Bar Plot: Most Prevalent Genes by Subset
- **Top 15 genes** for each clinical subset
- **Faceted plot**: Separate panels for each subset
- **Consistent scaling**: Enable cross-subset comparison
- **Subset labels**: Clear identification of BLADDER_NMIBC, BLADDER_MIBC, UTUC_NMI, UTUC_MI

##### 3. Heatmap: Top Mutated Genes Across Subsets
- **Top 30 genes** by overall prevalence
- **Rows**: Genes (ranked by overall prevalence)
- **Columns**: Clinical subsets
- **Values**: Mutation prevalence percentages
- **Color scale**: Gradient from low (blue) to high (red) prevalence
- **Annotations**: Gene symbols and prevalence values

#### Visualization Requirements
- **Publication Quality**: 300 DPI minimum, vector formats preferred
- **Color Accessibility**: Colorblind-friendly palettes
- **Consistent Styling**: Professional appearance with clear legends
- **File Formats**: PNG, PDF, and SVG outputs
- **Dimensions**: Optimized for both print and digital publication

### Quality Control and Validation

#### Data Validation Checks
- **Sample ID Consistency**: Verify all mutation samples have corresponding clinical data
- **Stage Classification Accuracy**: Manual review of subset assignments
- **Prevalence Calculation**: Cross-validate with known literature values
- **Missing Data Handling**: Document and justify exclusion criteria

#### Statistical Validation
- **Prevalence Confidence Intervals**: Calculate 95% CI for key genes
- **Cross-Subset Comparisons**: Statistical tests for significant differences
- **Effect Size Calculations**: Cohen's d or similar for clinical relevance

### Expected Deliverables

#### 1. Analysis Results
- **Cohort Summary Table**: Study-level statistics and totals
- **Subset Assignment File**: Patient-level clinical subset classifications
- **Ranked Gene Table**: Comprehensive gene prevalence analysis
- **Mutation Prevalence Matrix**: Gene × subset prevalence data

#### 2. Visualizations
- **Overall Prevalence Bar Plot**: Top mutated genes across all patients
- **Subset-Specific Bar Plots**: Prevalence by clinical subset
- **Prevalence Heatmap**: Cross-subset gene mutation patterns
- **Summary Statistics Plots**: Distribution of mutation burden by subset

#### 3. Documentation
- **Analysis Report**: Detailed methodology and findings
- **Quality Control Summary**: Data validation results
- **Clinical Interpretation**: Biological and clinical significance of findings

### Success Criteria
- ✅ Comprehensive cohort characterization completed
- ✅ Clinical subsets accurately assigned and validated
- ✅ Mutation prevalence calculated for all genes across all subsets
- ✅ Publication-quality visualizations generated
- ✅ Results ready for gene panel optimization (Phase 3)

### Reference Implementation
- **Replay Link**: https://app.getkepler.ai/replay/db8ab866-cfa8-4955-a22b-780f21f0c2e6
- **Data Input**: Master files from Phase 1
- **Output**: Analysis results and visualizations for Phase 3 optimization

### Next Phase
Results from this analysis will inform the gene panel optimization in Phase 3, where prevalence data and subset-specific patterns will guide the selection of optimal gene combinations for different panel sizes.
