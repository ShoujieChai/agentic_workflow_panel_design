# Phase 3: Smart Gene Panel Optimization

## Objective
Generate optimized gene panels of 20, 50, and 100 genes from ~18,000 candidates to maximize diagnostic sensitivity across all urothelial cancer subsets while minimizing panel size and cost.

## Task Description
Using mutation prevalence data from Phase 2, apply optimization algorithms to select gene combinations that provide maximum coverage across different clinical subsets. The goal is to balance sensitivity, specificity, and cost-effectiveness for different use cases and budgets.

## Input Data
- **Primary Input**: Ranked gene table with prevalence data from Phase 2
- **Clinical Subsets**: BLADDER_NMIBC, BLADDER_MIBC, UTUC_NMI, UTUC_MI
- **Gene Universe**: ~18,000 genes with mutation prevalence data
- **Target Panel Sizes**: 20, 50, and 100 genes

## Optimization Framework

### Core Objectives
1. **Maximize Overall Sensitivity**: Capture maximum number of patients across all subsets
2. **Maintain Subset Balance**: Ensure adequate coverage for each clinical subset
3. **Minimize Panel Size**: Achieve objectives with minimal gene count
4. **Cost Optimization**: Balance diagnostic value with manufacturing costs

### Optimization Approaches

#### 1. Set Cover Algorithm
- **Objective**: Select minimum number of genes to cover maximum number of patients
- **Implementation**: Greedy algorithm starting with highest prevalence genes
- **Constraint**: Ensure coverage across all clinical subsets

#### 2. Prevalence-Based Scoring
- **Weighted Scoring**: Combine overall prevalence with subset-specific importance
- **Subset Weights**: Assign importance scores to different clinical subsets
- **Gene Ranking**: Composite score incorporating multiple factors

#### 3. Greedy Optimization with Pre-filtering
- **Pre-filtering**: Select top ~200 genes based on prevalence and clinical relevance
- **Greedy Selection**: Iteratively add genes that maximize marginal benefit
- **Stopping Criteria**: Panel size limits and diminishing returns thresholds

## Optimization Metrics

### Sensitivity Metrics
- **Overall Sensitivity**: Percentage of patients with ≥1 mutation in panel
- **Subset Sensitivity**: Sensitivity within each clinical subset
- **Weighted Sensitivity**: Sensitivity weighted by subset importance

### Coverage Metrics
- **Patient Coverage**: Number of patients with mutations in panel
- **Gene Coverage**: Number of unique genes represented
- **Mutation Coverage**: Total number of mutations captured

### Cost Metrics
- **Panel Size**: Number of genes (directly proportional to cost)
- **Relative Cost**: Cost compared to baseline (e.g., 100-gene panel = 100% cost)
- **Cost per Patient**: Manufacturing cost divided by patients covered

## Optimization Process

### Step 1: Gene Pre-filtering and Ranking

#### Pre-filtering Criteria
1. **Minimum Prevalence**: Genes with ≥1% mutation frequency in any subset
2. **Clinical Relevance**: Known cancer genes from COSMIC, OncoKB, or similar databases
3. **Therapeutic Targets**: Genes with FDA-approved or investigational therapies
4. **Technical Feasibility**: Genes suitable for hybrid capture (avoiding repetitive regions)

#### Ranking Algorithm
```python
gene_score = (
    overall_prevalence * 0.4 +
    subset_balance_score * 0.3 +
    clinical_relevance_score * 0.2 +
    technical_feasibility_score * 0.1
)
```

### Step 2: Panel Size Optimization

#### 20-Gene Panel (High-Cost, High-Sensitivity)
- **Target**: Maximum sensitivity with premium cost
- **Strategy**: Select highest-impact genes with broad coverage
- **Use Case**: Research applications, comprehensive screening

#### 50-Gene Panel (Balanced)
- **Target**: Optimal balance of sensitivity and cost
- **Strategy**: Include high-prevalence genes plus subset-specific drivers
- **Use Case**: Clinical diagnostics, routine screening

#### 100-Gene Panel (Cost-Effective)
- **Target**: Maximum coverage with reasonable cost
- **Strategy**: Include all significant genes with good coverage
- **Use Case**: Population screening, epidemiological studies

### Step 3: Sensitivity Simulation

#### Gene Impact Analysis
For each candidate gene, simulate:
- **Inclusion Impact**: Sensitivity gain when gene is added to panel
- **Exclusion Impact**: Sensitivity loss when gene is removed from panel
- **Subset-Specific Impact**: Effect on individual clinical subsets

#### Trade-off Analysis
Generate detailed reports for each gene:
```
Gene: TP53
- Removing TP53 decreases panel cost by 15%
- Lowers overall sensitivity by 12%
- Reduces BLADDER_MIBC sensitivity by 18%
- Reduces UTUC_MI sensitivity by 16%
- Impact: CRITICAL - should remain in panel
```

### Step 4: Critical Gene Identification

#### Critical Gene Criteria
1. **High Impact**: Removing gene reduces sensitivity by >10%
2. **Subset-Specific**: Essential for specific clinical subsets
3. **Irreplaceable**: No other genes provide similar coverage
4. **Clinical Significance**: Known therapeutic or prognostic importance

#### Gene Classification
- **Essential**: Must be included in all panel sizes
- **Important**: High value, included in 50+ gene panels
- **Optional**: Beneficial but not critical, included in 100+ gene panels
- **Excluded**: Low impact or redundant coverage

## Output Specifications

### Panel Definitions
```csv
panel_size,gene_symbol,gene_rank,overall_sensitivity,subset_sensitivity_bladder_nmibc,subset_sensitivity_bladder_mibc,subset_sensitivity_utuc_nmi,subset_sensitivity_utuc_mi,cost_impact,clinical_notes
20,TP53,1,0.847,0.723,0.891,0.756,0.923,0.15,Essential tumor suppressor
20,PIK3CA,2,0.789,0.634,0.823,0.678,0.845,0.12,PI3K pathway driver
...
```

### Scoring Metrics
```csv
panel_size,overall_sensitivity,subset_sensitivity_weighted,patient_coverage,gene_count,relative_cost,cost_per_patient,optimization_score
20,0.847,0.823,4532,20,0.20,0.0044,0.891
50,0.923,0.901,4956,50,0.50,0.0101,0.912
100,0.967,0.945,5189,100,1.00,0.0193,0.856
```

### Trade-off Analysis
```csv
gene_symbol,panel_size,exclusion_cost_reduction,exclusion_sensitivity_loss,subset_impact_bladder_nmibc,subset_impact_bladder_mibc,subset_impact_utuc_nmi,subset_impact_utuc_mi,recommendation
TP53,20,0.15,0.12,0.08,0.18,0.12,0.16,KEEP
PIK3CA,20,0.12,0.09,0.11,0.15,0.08,0.13,KEEP
...
```

## Quality Assurance

### Validation Checks
1. **Sensitivity Validation**: Cross-validate with independent datasets
2. **Subset Balance**: Ensure adequate coverage across all clinical subsets
3. **Cost-Benefit Analysis**: Verify cost-effectiveness of panel selections
4. **Clinical Relevance**: Confirm biological and therapeutic significance

### Performance Metrics
- **Coverage Efficiency**: Patients covered per gene in panel
- **Subset Balance Index**: Coefficient of variation across subset sensitivities
- **Cost-Effectiveness Ratio**: Sensitivity gain per unit cost increase

## Expected Deliverables

### 1. Optimized Panel Definitions
- **20-Gene Panel**: High-sensitivity, premium cost
- **50-Gene Panel**: Balanced sensitivity and cost
- **100-Gene Panel**: Maximum coverage, cost-effective

### 2. Scoring and Metrics
- **Panel Performance Scores**: Comprehensive evaluation metrics
- **Sensitivity Analysis**: Overall and subset-specific coverage
- **Cost-Benefit Analysis**: Economic evaluation of panel options

### 3. Trade-off Documentation
- **Gene Impact Analysis**: Detailed inclusion/exclusion effects
- **Critical Gene List**: Essential genes for panel success
- **Optimization Rationale**: Justification for panel composition

### 4. Visualization
- **Sensitivity Comparison**: Bar plots comparing panel performance
- **Cost-Benefit Plots**: Sensitivity vs. cost analysis
- **Subset Coverage Heatmap**: Panel performance across clinical subsets

## Success Criteria
- ✅ Three optimized panels generated (20, 50, 100 genes)
- ✅ Comprehensive sensitivity analysis completed
- ✅ Cost-benefit trade-offs quantified
- ✅ Critical genes identified and documented
- ✅ Results ready for BED file generation (Phase 4)

## Reference Implementation
- **Replay Link**: https://app.getkepler.ai/replay/8ac15929-8a7d-4874-9d1c-c190a777f55f
- **Input**: Mutation prevalence data from Phase 2
- **Output**: Optimized gene panels for Phase 4 BED file generation

## Next Phase
The optimized 20-gene panel will be used in Phase 4 to generate target BED files for hybrid capture panel design with IDT xGen compatibility.
