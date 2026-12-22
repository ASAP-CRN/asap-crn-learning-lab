![ASAP logo](./docs/images/ASAP-CRN_logo.png)
# ASAP CRN Learning Lab

Reproducible tutorials and analysis examples for working with ASAP CRN data to spark new discoveries in Parkinson's disease.

[![Getting Started Guide](https://img.shields.io/badge/Getting_Started_Guide-Live-blue)](https://asap-crn.github.io/asap-crn-learning-lab/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)

## Overview

The ASAP CRN Learning Lab is designed to facilitate exploration and analysis of [ASAP CRN Cloud](https://cloud.parkinsonsroadmap.org/collections) data through reproducible exploratory and meta-analysis examples. Users may engage via workshops or start directly with the modules most relevant to their research.

## Prerequisite: Data Access

Before running any tutorials or case studies, users must request and receive approval for the relevant **ASAP-CRN data collections** via the [CRN Cloud Explorer](https://cloud.parkinsonsroadmap.org/collections). Once approved, datasets can be accessed within supported analysis environments, including Verily Workbench.

For detailed instructions, please see the [ASAP CRN Cloud User Manual](https://storage.googleapis.com/asap-public-assets/wayfinding/ASAP-CRN-Cloud-User-Manual.pdf).

Tutorials that use [GP2](https://gp2.org) data, such as [`GP2_CRN_Interoperability/`](tutorials/GP2_CRN_Interoperability/), also require approved GP2 Tier 2 access. Contact [pm@gp2.org](mailto:pm@gp2.org) for GP2 workspace access.

## Getting started

> **First time here?** Head to our [Getting Started guide](https://asap-crn.github.io/asap-crn-learning-lab/) for the full onboarding experience — including how to request data access, set up Verily Workbench, and run your first notebook.
> Also check out our [CRN Cloud Training Videos](https://www.youtube.com/playlist?list=PLeEVGoRrIvY-MgtNDlS8p2mQd0gqxKpEw) for an introduction to the CRN Cloud.

On the Learning Lab site you can also:

- **[Choose a notebook](https://asap-crn.github.io/asap-crn-learning-lab/analyze/)**: filter the tutorials below by topic, level, language, and app size
- **[Understand the data](https://asap-crn.github.io/asap-crn-learning-lab/data-guide/)**: find the right processing pipeline, explore metadata columns, and identify file paths
- **[Get help](https://asap-crn.github.io/asap-crn-learning-lab/troubleshooting/)**: fixes for Workbench setup, GitHub workflows, and common errors


## Tutorials
 
Hands-on modules for building core skills with CRN Cloud data. Tutorials with extra dependencies include their own `environment.yml`, and tutorial folders include a `README.md` with instructions.
 
| Notebook | Description |
|----------|-------------|
| [`01_getting_started.ipynb`](tutorials/Workshops/00_pilot_workshop_series/01_getting_started.ipynb) | Connect to CRN Cloud and load your first dataset |
| [`02_data_exploration.ipynb`](tutorials/Workshops/00_pilot_workshop_series/02_data_exploration.ipynb) | Explore metadata, visualize distributions, and inspect quality |
| [`03_downstream_analysis.ipynb`](tutorials/Workshops/00_pilot_workshop_series/03_downstream_analysis.ipynb) | Run differential expression and basic statistical analyses |
| [`Py3_Explore_ASAP_CRN_Data.ipynb`](tutorials/Sample_Notebooks/Py3_Explore_ASAP_CRN_Data.ipynb) | Introduction to working with CRN Data on Verily Workbench (Python) |
| [`R_Explore_ASAP_CRN_Data.ipynb`](tutorials/Sample_Notebooks/R_Explore_ASAP_CRN_Data.ipynb) | Introduction to working with CRN Data on Verily Workbench (R) |
| [`01_load_spatial_data_visium_geomx.ipynb`](tutorials/Spatial_RNAseq/01_load_spatial_data_visium_geomx.ipynb) | Load Visium and GeoMx datasets into AnnData and explore spatial metadata and coordinates |
| [`Rare_Celltype_Analysis/`](tutorials/Rare_Celltype_Analysis/) | Subset one brain region from the PMDBS sc/snRNA-seq cohort, recover full-gene counts, annotate with MapMyCells, and integrate with scVI/scANVI to resolve a rare cell population. Worked example: dopaminergic neurons in the substantia nigra. Two notebooks: CPU app, then GPU app |
| [`Metadata_Assembly/`](tutorials/Metadata_Assembly/) | Merge a cohort's SAMPLE, SUBJECT, CLINPATH, CONDITION, and ASSAY tables into one cleaned, sample-level metadata table, checking that each table has one row per key so no samples are added or lost. Built for the PMDBS sc/snRNA-seq collection |
| [`GP2_CRN_Interoperability/`](tutorials/GP2_CRN_Interoperability/) | Link CRN PMDBS sc/snRNA-seq samples to GP2 participants and add GP2 study, phenotype, and genetic data availability (NBA, WGS). Run `Metadata_Assembly/` first. Requires GP2 Tier 2 access |

## Case studies

Analysis examples with a specific biological objective. Each case study includes its own `environment.yml` and `README.md` with background and instructions.

| Case study | Description |
|------------|-------------|
| [`SN_CellType_Annotation/`](case_studies/SN_CellType_Annotation/) | Cell-type annotation and analysis in the substantia nigra. For a reusable version of this workflow that can target other regions and rare populations, see [`Rare_Celltype_Analysis/`](tutorials/Rare_Celltype_Analysis/) |


## Additional Resources

- **[ASAP Output Catalog: Datasets](https://parkinsonsroadmap.org/catalog/?_report_document_type=dataset)**: Browse datasets shared by ASAP-funded teams, with links to where each one is hosted. A good place to find related data to explore alongside CRN Cloud.
- **[CRN Cloud Data Dictionary](https://storage.googleapis.com/asap-public-assets/wayfinding/ASAP-CRN-Cloud-Data-Dictionary.pdf)**: Metadata tables and curated outputs in CRN Cloud.
- **[CRN Cloud Training Videos](https://www.youtube.com/playlist?list=PLeEVGoRrIvY-MgtNDlS8p2mQd0gqxKpEw)**: Walkthroughs, from finding data to sharing an analysis.
  
## Repository Structure

```plaintext
asap-crn-learning-lab/
│
├── docs/                          # Learning Lab site pages
├── hub/                           
├── hooks/
├── tutorials/                     # Learning resources and guided tutorials
│   ├── GP2_CRN_Interoperability/
│   │   ├── GP2_ASAPCRN_Interoperability.ipynb
│   │   └── README.md
│   ├── Metadata_Assembly/
│   │   ├── Assembling_CRN_Metadata.ipynb
│   │   └── README.md
│   ├── Rare_Celltype_Analysis/
│   │   ├── 01_cpu_subset_and_annotate.ipynb
│   │   ├── 02_gpu_integrate_and_export.ipynb
│   │   ├── environment.yml
│   │   └── readME.md
│   ├── Sample_Notebooks/
│   │   ├── Py3_Explore_ASAP_CRN_Data.ipynb
│   │   └── R_Explore_ASAP_CRN_Data.ipynb
│   ├── Spatial_RNAseq/
│   │   └── 01_load_spatial_data_visium_geomx.ipynb
│   └── Workshops/
│       └── 00_pilot_workshop_series/
│           ├── 01_getting_started.ipynb
│           ├── 02_data_exploration.ipynb
│           ├── 03_downstream_analysis.ipynb
│           └── environment.yml
├── case_studies/                  # Analyses with a biological objective
│   └── SN_CellType_Annotation/
│       ├── sn_celltyping__part01_setup.ipynb
│       ├── sn_celltyping__part02_processing.ipynb
│       ├── sn_celltyping__part03_mapmycells.ipynb
│       ├── environment.yml
│       └── README.md
├── scripts/                       # Reusable helper modules
├── .github/
├── mkdocs.yml
├── requirements-docs.txt
├── RELEASE_COMPATIBILITY.md     
├── changelog.md
├── LICENSE
└── README.md
```
---

## Contributing

We welcome contributions from the ASAP-CRN community and the broader research ecosystem.

- **Built an analysis with CRN Cloud data?** [Fill in the contribution form](https://github.com/ASAP-CRN/asap-crn-learning-lab/issues/new?template=contribute-analysis.yml) and we'll add it to the [community gallery](https://asap-crn.github.io/asap-crn-learning-lab/contribute/gallery/). No Git needed. Share code only, never data. See [Contribute an analysis](https://asap-crn.github.io/asap-crn-learning-lab/contribute/) first.
- **Found a typo, or comfortable with Git?** Submit a pull request. To change the site, see [`hub/README.md`](hub/README.md).
- **Have a dataset or tutorial idea?** [Open an issue](https://github.com/ASAP-CRN/asap-crn-learning-lab/issues).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
