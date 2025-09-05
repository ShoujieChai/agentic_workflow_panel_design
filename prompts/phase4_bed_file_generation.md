# Phase 4: Target Region Selection and BED File Generation

## Objective
Generate production-ready BED files for hybrid capture panel design using the optimized 20-gene panel, ensuring compatibility with IDT xGen Hybridization Capture Panel Design Tool and hg19 reference genome.

## Task Description
Transform the optimized gene panel from Phase 3 into technical specifications for probe design. This includes canonical transcript selection, exon definition, splice site extensions, hotspot region inclusion, and generation of IDT xGen-compatible BED files ready for immediate manufacturing.

## Input Data
- **Primary Input**: Optimized 20-gene panel from Phase 3
- **Reference Genome**: hg19 (GRCh37)
- **Transcript Database**: Ensembl or RefSeq canonical transcripts
- **Hotspot Database**: Known cancer mutation hotspots (COSMIC, ClinVar)

## Technical Specifications

### BED File Format Requirements
- **Format**: Standard BED format (tab-delimited)
- **Columns**: chromosome, start, end, name, score, strand
- **Coordinates**: 0-based, half-open intervals (BED standard)
- **Reference**: hg19 (GRCh37) coordinates
- **Compatibility**: IDT xGen Hybridization Capture Panel Design Tool

### Target Region Definition

#### 1. Canonical Transcript Selection
- **Source**: Ensembl canonical transcripts (preferred) or RefSeq
- **Criteria**: Longest coding transcript with highest expression evidence
- **Validation**: Cross-reference with clinical databases (OncoKB, COSMIC)
- **Fallback**: Use most clinically relevant transcript if canonical unavailable

#### 2. Exon Inclusion Strategy
- **Scope**: All exons without merging
- **Coding Exons**: Include all coding exons (CDS)
- **Non-coding Exons**: Include 5' and 3' UTRs if clinically relevant
- **Intron Exclusion**: Exclude intronic regions unless containing known regulatory elements

#### 3. Splice Site Extensions
- **Extension Size**: 20-30 bp on both ends of each exon
- **Purpose**: Capture splice site mutations and regulatory elements
- **Strand Awareness**: Extensions respect biological transcription direction
- **Overlap Handling**: Merge overlapping regions to avoid redundancy

#### 4. Hotspot Region Inclusion
- **Hotspot Definition**: Known cancer mutation sites with clinical significance
- **Extension**: ±300 bp around variant sites
- **Sources**: COSMIC, ClinVar, OncoKB, literature curation
- **Prioritization**: Focus on driver mutations and therapeutic targets

## Implementation Workflow

### Step 1: Gene List Processing
```python
# Input: 20-gene panel from Phase 3
gene_list = [
    "TP53", "PIK3CA", "RB1", "FGFR3", "KDM6A",
    "ARID1A", "ERBB2", "TSC1", "CREBBP", "EP300",
    "STAG2", "KMT2D", "ATM", "BRCA1", "BRCA2",
    "PTEN", "APC", "KRAS", "NRAS", "BRAF"
]
```

### Step 2: Transcript Annotation
- **Database Query**: Retrieve canonical transcript information
- **Exon Coordinates**: Extract exon boundaries from annotation database
- **Strand Information**: Record transcription direction
- **Gene Symbols**: Validate official gene nomenclature

### Step 3: Target Region Generation

#### Exon Processing
```python
for gene in gene_list:
    canonical_transcript = get_canonical_transcript(gene)
    exons = get_exon_coordinates(canonical_transcript)
    
    for exon in exons:
        # Apply splice site extensions
        extended_start = max(0, exon.start - 25)
        extended_end = exon.end + 25
        
        # Create BED entry
        bed_entry = create_bed_entry(
            chromosome=exon.chromosome,
            start=extended_start,
            end=extended_end,
            name=f"{gene}_{exon.id}",
            strand=exon.strand
        )
```

#### Hotspot Processing
```python
for gene in gene_list:
    hotspots = get_hotspot_variants(gene)
    
    for hotspot in hotspots:
        # Apply ±300bp extension
        hotspot_start = max(0, hotspot.position - 300)
        hotspot_end = hotspot.position + 300
        
        # Create BED entry
        bed_entry = create_bed_entry(
            chromosome=hotspot.chromosome,
            start=hotspot_start,
            end=hotspot_end,
            name=f"{gene}_hotspot_{hotspot.id}",
            strand="+"
        )
```

### Step 4: Region Optimization

#### Overlap Resolution
- **Merge Overlapping Regions**: Combine adjacent or overlapping intervals
- **Remove Redundancy**: Eliminate duplicate coverage
- **Maintain Gene Identity**: Preserve gene-specific annotations

#### Quality Filtering
- **Remove Non-variant Exons**: Exclude exons with no known mutations
- **Size Limits**: Remove regions smaller than 50bp or larger than 10kb
- **Chromosome Validation**: Ensure all coordinates are on standard chromosomes

### Step 5: BED File Generation

#### File Structure
```bed
# BED file for 20-gene bladder cancer panel
# Generated for IDT xGen Hybridization Capture Panel Design Tool
# Reference: hg19 (GRCh37)
# Date: [timestamp]
# Total regions: [count]
# Total bases: [count]

chr17	7565097	7565332	TP53_exon_1	1000	+
chr17	7565332	7565400	TP53_exon_2	1000	+
chr17	7565400	7565600	TP53_exon_3	1000	+
...
```

#### Naming Convention
- **Exon Regions**: `{GENE}_exon_{NUMBER}`
- **Hotspot Regions**: `{GENE}_hotspot_{VARIANT_ID}`
- **Score Field**: Use 1000 for all regions (standard practice)
- **Strand**: Preserve biological strand orientation

## Quality Control

### Validation Checks
1. **Coordinate Validation**: Verify all coordinates are within chromosome bounds
2. **Format Compliance**: Ensure BED format compliance with IDT requirements
3. **Gene Coverage**: Confirm all 20 genes are represented
4. **Overlap Resolution**: Verify no redundant regions remain

### Coverage Analysis
- **Total Target Size**: Calculate total bases covered
- **Gene Distribution**: Verify balanced coverage across genes
- **Exon Coverage**: Confirm all relevant exons included
- **Hotspot Coverage**: Validate hotspot region inclusion

### IDT Compatibility
- **File Format**: Standard BED format with required columns
- **Coordinate System**: hg19 coordinates as required
- **Region Limits**: Ensure regions meet IDT size requirements
- **Naming Convention**: Use IDT-compatible naming scheme

## Expected Deliverables

### 1. Primary BED File
- **Filename**: `bladder_cancer_20gene_panel_hg19.bed`
- **Format**: Standard BED format
- **Content**: All target regions for 20-gene panel
- **Compatibility**: IDT xGen ready

### 2. Annotated BED File
- **Filename**: `bladder_cancer_20gene_panel_annotated_hg19.bed`
- **Format**: Extended BED format with additional columns
- **Content**: Target regions with gene and exon annotations
- **Purpose**: Documentation and quality control

### 3. Summary Report
- **Filename**: `bed_generation_summary.md`
- **Content**: 
  - Gene coverage summary
  - Total target size and region count
  - Quality control metrics
  - IDT compatibility confirmation

### 4. Gene Coverage Map
- **Filename**: `gene_coverage_visualization.png`
- **Content**: Visual representation of target regions per gene
- **Purpose**: Quality control and documentation

## File Specifications

### BED File Format
```
# Standard BED format (6 columns minimum)
chromosome    start    end    name    score    strand
chr17        7565097  7565332 TP53_exon_1    1000    +
chr17        7565332  7565400 TP53_exon_2    1000    +
...
```

### Annotated BED File Format
```
# Extended BED format with annotations
chromosome    start    end    name    score    strand    gene    exon_type    hotspot
chr17        7565097  7565332 TP53_exon_1    1000    +    TP53    coding    no
chr17        7565332  7565400 TP53_exon_2    1000    +    TP53    coding    no
...
```

## Success Criteria
- ✅ 20-gene panel converted to BED format
- ✅ All exons included with splice site extensions
- ✅ Hotspot regions included with ±300bp extensions
- ✅ IDT xGen compatibility confirmed
- ✅ Quality control validation passed
- ✅ Ready for probe evaluation (Phase 5)

## Reference Implementation
- **Replay Link**: https://app.getkepler.ai/replay/63277e71-3807-49ae-b995-94f25d98c2ed
- **Input**: Optimized 20-gene panel from Phase 3
- **Output**: Production-ready BED files for Phase 5 probe evaluation

## Next Phase
The generated BED files will be used in Phase 5 for technical probe evaluation, including coverage analysis, probe quality assessment, and manufacturing feasibility evaluation.
