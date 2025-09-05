# 🧬 AI-Accelerated Gene Panel Design for Precision Medicine

**From 18,000 Genes to Precision Medicine: How Kepler AI Accelerates Target Panel Design**

*A Case Study in AI-Accelerated Genomic Discovery* 

## Overview

In precision oncology, designing targeted gene panels traditionally requires weeks of manual curation, statistical analysis, panel optimization, and probe evaluation. This project demonstrates how this entire process can be compressed into just hours using AI automation, while maintaining the quality and reproducibility of results.

Starting with mutation data from thousands of cancer samples across multiple cBioPortal studies, we designed optimized gene panels that maximize diagnostic sensitivity while minimizing cost.

## The Challenge

Modern cancer genomics presents researchers with overwhelming complexity:
- **18,000+ potential gene candidates** to evaluate
- **Mutation data scattered** across multiple databases
- **Need to balance** clinical relevance with technical feasibility and cost constraints
- **Goal**: Transform this vast genomic landscape into precisely optimized panels of 20, 50, and 100 genes for cancer research applications



### Phase 1: Multi-Cohort Data Query and Integration 📊
- **Process**: Automated cBioPortal API queries, harmonizing mutation and clinical data from multiple cancer studies while preserving critical sample linkages
- **Innovation**: Eliminates weeks of manual data wrangling
- **Key Output**: Unified dataset with preserved clinical annotations
- **Replay**: [View Phase 1 Replay](https://app.getkepler.ai/replay/f7f15625-f6ea-4913-9c94-b2244e83445e)

### Phase 2: Intelligent Mutation Analysis 🔬
- **Process**: AI classifies clinical subtypes and stratifies mutation prevalence by cancer stage, revealing patterns difficult to detect through manual analysis
- **Innovation**: Comprehensive characterization provides crucial insights for optimizing panel sensitivity across different patient populations
- **Key Output**: Mutation patterns stratified by clinical subtype and stage
- **Replay**: [View Phase 2 Replay](https://app.getkepler.ai/replay/db8ab866-cfa8-4955-a22b-780f21f0c2e6)

### Phase 3: Smart Panel Optimization 🎯
- **Process**: Using set cover algorithms and prevalence-based scoring, the system selects genes that capture the maximum number of patients and present higher prevalence while balancing sensitivity against cost
- **Innovation**: Generates three panel sizes, each optimized for different use cases and budgets
- **Key Output**: From 18,000 candidates to optimized 20/50/100 gene panels
- **Replay**: [View Phase 3 Replay](https://app.getkepler.ai/replay/8ac15929-8a7d-4874-9d1c-c190a777f55f)

### Phase 4: Target Region Selection and BED Files Generation 🏭
- **Process**: Automatically translates gene selections into technical specifications: canonical transcript selection, splice site extensions (±20-30bp), hotspot region inclusion (±300bp), and generation of IDT xGen-compatible BED files
- **Innovation**: Ready for immediate manufacturing
- **Key Output**: Production-ready probe design specifications
- **Replay**: [View Phase 4 Replay](https://app.getkepler.ai/replay/63277e71-3807-49ae-b995-94f25d98c2ed)

### Phase 5: Technical Probe Evaluation ✅
- **Process**: Comprehensive quality control ensures manufacturing feasibility through target-level coverage and density metrics, probe sequence quality assessment, secondary structure prediction, and blacklist region filtering
- **Innovation**: End-to-end quality assurance
- **Key Output**: Manufacture-ready panel designs
- **Replay**: [View Phase 5 Replay](https://app.getkepler.ai/replay/28aaef22-eb7a-4596-b2fb-53997eb6a14a)

## Key Results & Innovations

This case study demonstrates several breakthrough achievements:

- **⚡ Speed**: Complete workflow in hours versus traditional weeks-long timelines
- **🎯 Optimization**: Data-driven selection from 18,000+ genes with quantified trade-offs
- **🏥 Clinical Relevance**: Subset-specific sensitivity modeling for tumor heterogeneity
- **🔄 End-to-End Automation**: From raw data directly to manufacturing specifications
- **🔍 Full Transparency**: Every step auditable through Kepler's replay functionality

## Data Overview

### Bladder Cancer Cohort Analysis
- **5 representative bladder cancer cohorts** from cBioPortal (selected for GitHub compatibility)
- **~1,200 patients** across selected studies
- **18,139 unique genes** with mutation data
- **~120,000 mutations** analyzed in selected cohorts
- **213 clinical attributes** harmonized

**Selected Cohorts:**
- `blca_tcga` - Main TCGA dataset (11MB)
- `bladder_msk_2023` - Recent MSK data (2.7MB)  
- `blca_tcga_pan_can_atlas_2018` - Pan-cancer atlas (41MB)
- `blca_cornell_2016` - Academic institution data (5.1MB)
- `utuc_msk_2019` - Upper tract urothelial carcinoma (820KB)

### Data Quality
- ✅ **Clinical Data**: Consistent format across all 24 cohorts
- ⚠️ **Mutation Data**: Standardized 5 different column formats
- ✅ **Master Files**: Successfully combined into unified datasets

## Project Structure

```
panel_design/
├── cbioportal_bladder_data/          # Raw and processed data
│   ├── blca_tcga/                    # Main TCGA dataset (11MB)
│   ├── bladder_msk_2023/             # Recent MSK data (2.7MB)
│   ├── blca_tcga_pan_can_atlas_2018/ # Pan-cancer atlas (41MB)
│   ├── blca_cornell_2016/            # Academic institution data (5.1MB)
│   ├── utuc_msk_2019/                # Upper tract urothelial carcinoma (820KB)
│   └── [19 additional cohorts]/      # Additional data (excluded from GitHub)
├── scripts/                          # Analysis scripts
│   ├── cbioportal_downloader.py      # Data download automation
│   ├── combine_cohorts.py            # Clinical data combination
│   └── combine_mutations.py          # Mutation data standardization
├── summary/                          # Analysis reports
│   ├── COHORT_COMBINATION_SUMMARY.md # Data combination results
│   └── detailed_qc_analysis.json     # Quality control metrics
└── README.md                         # Project documentation
```

## Impact for Precision Medicine

This case study represents more than technical achievement—it demonstrates how AI can democratize access to sophisticated genomic analysis. By automating workflows that previously required teams of bioinformaticians, platforms like Kepler AI enable researchers to focus on biological insights rather than computational implementation.

**For clinical researchers**: Faster translation of genomic discoveries into diagnostic tools  
**For patients**: More accessible and effective precision medicine approaches

## What Makes This Approach Powerful

The seamless integration of complex analyses that typically require different tools and expertise into a single, reproducible workflow:

1. **Automated Data Integration** - No more manual data wrangling
2. **AI-Driven Analysis** - Pattern recognition beyond human capability
3. **Optimized Selection** - Mathematical algorithms for gene prioritization
4. **Technical Translation** - Direct path to manufacturing specifications
5. **Quality Assurance** - Comprehensive validation at every step

## Getting Started

1. **Explore the Data**: Review the cohort combination summary in `summary/COHORT_COMBINATION_SUMMARY.md`
2. **Run the Scripts**: Use the Python scripts in `scripts/` to reproduce the analysis
3. **View Replays**: Follow the Kepler AI replay links to see the complete workflow
4. **Adapt for Your Research**: Modify the workflow for your specific genomic targets

## Technologies Used

- **Kepler AI Platform** - AI-driven workflow automation
- **cBioPortal API** - Cancer genomics data access
- **Python** - Data processing and analysis
- **Set Cover Algorithms** - Gene panel optimization
- **BED File Format** - Genomic coordinate specification

## Contact & Collaboration

This project demonstrates the application of AI-driven workflows in precision medicine research. For questions about the methodology or implementation, please refer to the technical documentation and replay links provided throughout this README.

---

*This project demonstrates the transformative power of AI in accelerating genomic discovery and bringing precision medicine closer to clinical reality.*
