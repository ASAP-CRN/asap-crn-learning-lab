# Substantia Nigra Single-Cell Cell Typing Case Study

This case study demonstrates a practical workflow for extracting **Substantia Nigra (SN)** cells from a larger cohort, preprocessing the data, and performing **reference-based cell type annotation** using **MapMyCells**.

The workflow is organized into three modular notebooks designed to be run sequentially.

## Case Study Goals

By completing this workflow, users will learn how to:

- Subset a large cohort to a biologically relevant brain region
- Prepare single-cell data for downstream annotation
- Apply reference-based cell type mapping with MapMyCells
- Compare reference-based labels with the CRN pipeline's own labels
- Validate dopaminergic neuron labels using canonical markers
- Generate annotated outputs and per-sample pseudobulk matrices for downstream analysis


# Data

The case study uses the harmonized cohort dataset `cohort-pmdbs-sc-rnaseq` (workspace resource `pmdbs-sc-rnaseq-v4`) from CRN Cloud release v6.0.0, processed with pipeline release [`sc_rnaseq_analysis-v5.0.0`](https://github.com/ASAP-CRN/sc-rnaseq-wf/releases/tag/sc_rnaseq_analysis-v5.0.0). See the [pipeline guide](https://asap-crn.github.io/asap-crn-learning-lab/pipeline/) for how the curated files were produced.

Two things about this release matter for an SN analysis:

- **Reference spike-in cells.** Before integration, the pipeline adds Kamath et al. 2022 dopaminergic neurons and Siletti et al. 2023 midbrain cells to the cohort, flagged `is_spike_in = True`. They are not cohort samples, and because they are midbrain and dopaminergic cells they would inflate exactly the population this case study focuses on. Part 01 excludes them from the SN subset, and Part 02 checks again.
- **Pipeline cell type labels.** The curated data already has `cell_type` labels from MapMyCells against the Siletti whole-human-brain taxonomy (broad superclusters plus "Dopaminergic"), and scANVI predictions in `C_scANVI`. Part 01 keeps these under a `crn_` prefix, and Part 03 compares them with the region-matched HMBA Basal Ganglia labels.


# Notebook Modules

## Part 01 — Setup

📄 `sn_celltyping__part01_setup.ipynb`

Initial project configuration, data access, and the SN subset.

### Covers:

- Define paths and output directories
- Copy the curated cohort files into the workspace's `ws_files`
- Merge the SAMPLE, SUBJECT, CLINPATH, CONDITION, and ASSAY metadata tables and map them onto cells
- Review cohort structure and SN sample coverage, including SN samples with no cells
- Subset the cohort to SN cells, excluding reference spike-in cells
- Recover full-gene raw counts for those cells from the merged AnnData object
- Keep the pipeline's labels (`crn_*`) and embeddings (`_X_*`) for later comparison and clustering


## Part 02 — Processing

📄 `sn_celltyping__part02_processing.ipynb`

Preprocess the SN subset created in Part 01.

### Covers:

- Remove reference spike-in cells
- Preserve raw counts, then normalize and log-transform
- Select SN-specific highly variable genes (Pearson residuals, per sample)
- Cluster cells on the cohort scVI latent space
- Export the processed SN dataset, with raw counts in `.X` and Ensembl IDs for MapMyCells


## Part 03 — MapMyCells Annotation

📄 `sn_celltyping__part03_mapmycells.ipynb`

Perform reference-based cell type annotation using the Allen Institute Human and Mammalian Brain Atlas (HMBA) Basal Ganglia taxonomy.

### Covers:

- Run MapMyCells taxonomy mapping
- Standardize returned labels and confidence metrics
- Compare with the CRN pipeline's Siletti-based labels
- Validate dopaminergic labels using marker genes
- Refine annotations with marker and confidence thresholds
- Export annotated data and per-sample pseudobulk outputs

Reference taxonomy:
https://alleninstitute.github.io/abc_atlas_access/descriptions/HMBA-BG_dataset.html


# Primary Outputs

This workflow may generate:

- **Processed SN AnnData (`.h5ad`)**
- **Annotated AnnData with cell type labels**, including the pipeline's labels as `crn_*` columns
- **Pseudobulk matrices**: raw counts summed per refined cell type and sample, with `condition_id` and `n_cells` (all / case / control)
- **Cell type summary tables**
- **UMAP and QC figures**


# Environment

Recommended conda environment includes:

- `scanpy`
- `scvi-tools`
- `cell_type_mapper`
- `mygene`

## Example Setup

```bash
conda env create -f environment.yml
conda activate sn_celltyping
python -m ipykernel install --user --name=sn_celltyping --display-name "Python (sn_celltyping)"
```

# Suggested Compute Environment (based on Verily Workbench Resources)
| Resource     | Value         |
| ------------ | ------------- |
| Machine type | n1-highmem-16 |
| CPUs         | 16            |
| Memory       | 104 GB        |
| Disk         | 500 GB        |
| Autostop     | 1 hour        |


# Notes
- This workflow emphasizes reference-based annotation using MapMyCells.
- The MapMyCells confidence thresholds used here (`rho` ≥ 0.2, `prob` ≥ 0.5) are looser than the CRN pipeline's (0.5 for both). The marker-based refinement in Part 03 tightens the dopaminergic label; tune both for your dataset.
- Additional label transfer methods such as scANVI may be explored as optional extensions.
- Rare cell populations may require extra care during model-based label transfer.

# Additional Resources
Explore more workflows and tutorials in the ASAP-CRN Learning Lab:
[https://github.com/ASAP-CRN/asap-crn-learning-lab](https://github.com/ASAP-CRN/asap-crn-learning-lab)
