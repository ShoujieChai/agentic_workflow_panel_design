# Phase 5: Technical Probe Evaluation and Quality Control

## Objective
Perform comprehensive quality control and technical evaluation of the designed gene panel to ensure manufacturing feasibility, optimal probe performance, and production readiness for hybrid capture applications.

## Task Description
Evaluate the BED file targets from Phase 4 through target-level and probe-level metrics to assess coverage, probe tiling, sequence quality, and genomic context. This final phase ensures the panel meets technical specifications for successful manufacturing and optimal performance.

## Input Data
- **Primary Input**: BED file from Phase 4 (`bladder_cancer_20gene_panel_hg19.bed`)
- **Reference Genome**: hg19 (GRCh37) - download from UCSC if needed
- **Probe Sequences**: Generated probe sequences from IDT xGen design
- **Annotation Databases**: ENCODE blacklist, RepeatMasker, UCSC annotations

## Reference Genome Setup

### Genome Download
```bash
# Download hg19 reference genome from UCSC
wget https://hgdownload.soe.ucsc.edu/downloads.html
# Use appropriate hg19 fasta files for analysis
```

### Required Reference Files
- **Genome FASTA**: `hg19.fa` - Reference genome sequence
- **ENCODE Blacklist**: `hg19-blacklist.v2.bed` - Problematic regions
- **RepeatMasker**: `hg19-repeatmasker.bed` - Repetitive elements
- **Gene Annotations**: `hg19-refGene.gtf` - Gene structure annotations

## Target-Level Metrics

### Coverage Analysis

#### 1. Target Coverage Assessment
```bash
# Calculate coverage using bedtools
bedtools coverage -a probes.bed -b targets.bed -d > coverage_per_base.txt
```

#### Metrics to Calculate
- **Coverage Percentage**: Fraction of target bases covered by ≥1 probe
- **Coverage Depth**: Average number of probes per target base
- **Coverage Uniformity**: Coefficient of variation of coverage depth
- **Gap Analysis**: Identification of uncovered regions

#### Quality Thresholds
- **Excellent**: ≥95% coverage
- **Good**: ≥90% coverage
- **Acceptable**: ≥85% coverage
- **Poor**: <85% coverage (requires redesign)

#### Coverage Reporting
```csv
target_id,gene,chromosome,start,end,coverage_percentage,mean_depth,cv_depth,max_gap,quality_flag
TP53_exon_1,TP53,chr17,7565097,7565332,98.5,12.3,0.15,25,EXCELLENT
PIK3CA_exon_2,PIK3CA,chr3,178916876,178917045,92.1,8.7,0.28,45,GOOD
...
```

### 2. Probe Tiling Analysis

#### Probe Spacing Metrics
```python
# Calculate inter-probe distances
def analyze_probe_spacing(probes_bed):
    for target in targets:
        target_probes = filter_probes_by_target(probes_bed, target)
        sorted_probes = sort_probes_by_position(target_probes)
        
        distances = []
        for i in range(len(sorted_probes) - 1):
            distance = sorted_probes[i+1].start - sorted_probes[i].end
            distances.append(distance)
        
        return {
            'mean_spacing': np.mean(distances),
            'median_spacing': np.median(distances),
            'cv_spacing': np.std(distances) / np.mean(distances),
            'max_gap': np.max(distances)
        }
```

#### Spacing Quality Criteria
- **Optimal Spacing**: 50-150 bp between probe centers
- **Maximum Gap**: <200 bp between adjacent probes
- **Uniformity**: CV < 0.5 for consistent spacing
- **Overlap**: Minimal probe overlap (<20 bp)

## Probe-Level Metrics

### Sequence Quality Assessment

#### 1. Probe Specificity Analysis
```bash
# Align probes to reference genome using BWA-MEM
bwa mem -t 8 hg19.fa probes.fasta > probe_alignments.sam
samtools view -bS probe_alignments.sam | samtools sort - > probe_alignments.bam
```

#### Specificity Metrics
- **Primary Hits**: Number of unique genomic locations with perfect alignment
- **MAPQ Scores**: Mapping quality scores from aligner
- **Off-target Hits**: Alignments to non-target regions
- **Specificity Score**: Primary hits / total hits ratio

#### Quality Thresholds
- **Excellent**: 1 primary hit, MAPQ ≥ 30
- **Good**: 1-2 primary hits, MAPQ ≥ 20
- **Acceptable**: ≤5 primary hits, MAPQ ≥ 10
- **Poor**: >5 primary hits or MAPQ < 10

### 2. Genomic Context Analysis

#### Blacklist Region Overlap
```bash
# Check overlap with ENCODE blacklist regions
bedtools intersect -a probes.bed -b hg19-blacklist.v2.bed -f 0.5 > blacklist_overlaps.bed
```

#### RepeatMasker Overlap
```bash
# Check overlap with repetitive elements
bedtools intersect -a probes.bed -b hg19-repeatmasker.bed -f 0.5 > repeat_overlaps.bed
```

#### Context Quality Flags
- **Clean**: No overlap with blacklist or repeat regions
- **Warning**: <50% overlap with problematic regions
- **Flagged**: ≥50% overlap with blacklist or repeat regions
- **Excluded**: >80% overlap with problematic regions

### 3. Sequence-Based Features

#### GC Content Analysis
```python
def calculate_gc_content(sequence):
    gc_count = sequence.count('G') + sequence.count('C')
    total_count = len(sequence)
    return gc_count / total_count if total_count > 0 else 0

# Quality criteria
# Optimal: 40-60% GC content
# Acceptable: 30-70% GC content
# Poor: <30% or >70% GC content
```

#### Homopolymer Analysis
```python
def find_longest_homopolymer(sequence):
    max_length = 0
    current_length = 1
    current_base = sequence[0]
    
    for i in range(1, len(sequence)):
        if sequence[i] == current_base:
            current_length += 1
        else:
            max_length = max(max_length, current_length)
            current_length = 1
            current_base = sequence[i]
    
    return max(max_length, current_length)

# Quality criteria
# Excellent: ≤4 consecutive identical bases
# Good: ≤6 consecutive identical bases
# Poor: >6 consecutive identical bases
```

#### Secondary Structure Prediction
```python
# Use NUPACK or UNAFold for structure prediction
def predict_secondary_structure(sequence):
    # Predict hairpin formation
    hairpin_dg = predict_hairpin_delta_g(sequence)
    
    # Predict dimer formation
    dimer_dg = predict_dimer_delta_g(sequence)
    
    return {
        'hairpin_dg': hairpin_dg,
        'dimer_dg': dimer_dg,
        'structure_quality': assess_structure_quality(hairpin_dg, dimer_dg)
    }

# Quality criteria
# Excellent: ΔG > -5 kcal/mol (stable)
# Good: ΔG > -8 kcal/mol (moderately stable)
# Poor: ΔG ≤ -8 kcal/mol (unstable, prone to secondary structure)
```

## Comprehensive Quality Control

### Probe Quality Scoring
```python
def calculate_probe_quality_score(probe_metrics):
    score = 0
    
    # Specificity (40% weight)
    if probe_metrics['primary_hits'] == 1 and probe_metrics['mapq'] >= 30:
        score += 40
    elif probe_metrics['primary_hits'] <= 2 and probe_metrics['mapq'] >= 20:
        score += 30
    elif probe_metrics['primary_hits'] <= 5 and probe_metrics['mapq'] >= 10:
        score += 20
    
    # GC content (20% weight)
    if 0.4 <= probe_metrics['gc_content'] <= 0.6:
        score += 20
    elif 0.3 <= probe_metrics['gc_content'] <= 0.7:
        score += 15
    
    # Homopolymer (20% weight)
    if probe_metrics['max_homopolymer'] <= 4:
        score += 20
    elif probe_metrics['max_homopolymer'] <= 6:
        score += 15
    
    # Secondary structure (20% weight)
    if probe_metrics['hairpin_dg'] > -5 and probe_metrics['dimer_dg'] > -5:
        score += 20
    elif probe_metrics['hairpin_dg'] > -8 and probe_metrics['dimer_dg'] > -8:
        score += 15
    
    return score
```

### Quality Categories
- **Excellent**: 90-100 points
- **Good**: 80-89 points
- **Acceptable**: 70-79 points
- **Poor**: <70 points (requires redesign)

## Expected Deliverables

### 1. Target Coverage Report
- **Filename**: `target_coverage_analysis.csv`
- **Content**: Coverage metrics for each target region
- **Format**: CSV with coverage percentages, depth, and quality flags

### 2. Probe Quality Report
- **Filename**: `probe_quality_analysis.csv`
- **Content**: Comprehensive probe-level metrics
- **Format**: CSV with all quality scores and flags

### 3. Quality Control Summary
- **Filename**: `probe_evaluation_summary.md`
- **Content**: 
  - Overall panel quality assessment
  - Target coverage statistics
  - Probe quality distribution
  - Recommendations for improvement

### 4. Visualization Reports
- **Coverage Heatmap**: `target_coverage_heatmap.png`
- **Quality Distribution**: `probe_quality_distribution.png`
- **GC Content Plot**: `gc_content_analysis.png`
- **Secondary Structure Plot**: `structure_stability_plot.png`

### 5. Manufacturing Readiness Report
- **Filename**: `manufacturing_readiness_assessment.md`
- **Content**:
  - Overall panel feasibility
  - Identified issues and solutions
  - Manufacturing recommendations
  - Expected performance metrics

## Quality Control Workflow

### Step 1: Target Coverage Analysis
1. Generate probe sequences from BED file
2. Calculate coverage using bedtools
3. Identify coverage gaps and low-coverage regions
4. Flag targets requiring additional probes

### Step 2: Probe Sequence Analysis
1. Extract probe sequences from design
2. Align probes to reference genome
3. Calculate specificity and mapping quality
4. Identify off-target alignments

### Step 3: Genomic Context Evaluation
1. Check overlap with blacklist regions
2. Analyze repeat element overlap
3. Evaluate GC content and homopolymer runs
4. Predict secondary structure formation

### Step 4: Quality Scoring and Reporting
1. Calculate comprehensive quality scores
2. Categorize probes by quality level
3. Generate summary statistics
4. Provide improvement recommendations

## Success Criteria
- ✅ ≥90% of targets achieve ≥90% coverage
- ✅ ≥80% of probes achieve "Good" or "Excellent" quality scores
- ✅ <5% of probes overlap with blacklist regions
- ✅ Mean probe spacing within optimal range (50-150 bp)
- ✅ Manufacturing feasibility confirmed
- ✅ Panel ready for production

## Reference Implementation
- **Replay Link**: https://app.getkepler.ai/replay/28aaef22-eb7a-4596-b2fb-53997eb6a14a
- **Input**: BED file from Phase 4
- **Output**: Comprehensive quality control report and manufacturing readiness assessment

## Tools and Software Requirements
- **bedtools**: Coverage and intersection analysis
- **BWA-MEM**: Probe alignment and specificity analysis
- **samtools**: SAM/BAM file processing
- **NUPACK/UNAFold**: Secondary structure prediction
- **Python/R**: Statistical analysis and visualization
- **UCSC Genome Browser**: Reference genome and annotation access

## Final Output
A comprehensive technical evaluation report confirming the panel's readiness for manufacturing, with detailed quality metrics, identified issues, and recommendations for optimal performance in hybrid capture applications.
