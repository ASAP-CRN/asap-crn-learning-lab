# How single-cell RNA-seq data was processed

**CRN Release [[single_cell_release]]** · Pipeline [sc_rnaseq_analysis-[[single_cell_pipeline]]](https://github.com/ASAP-CRN/sc-rnaseq-wf/releases/tag/sc_rnaseq_analysis-[[single_cell_pipeline]])

This guide covers **single-cell and single-nucleus RNA-seq only**. Working with another data type? See [how other data types were processed](by-data-type.md).

## Overview

The ASAP CRN sc/snRNA-seq pipeline is designed to provide a harmonized, reproducible processing workflow for single-cell and single-nucleus RNA-seq datasets contributed by ASAP CRN teams.

The pipeline supports both:

- Human PMDBS sc/snRNA-seq data (workflow name `pmdbs_sc_rnaseq`)
- Mouse single-cell/single-nucleus RNA-seq data (workflow name `mouse_sc_rnaseq`). Some mouse files came from [an earlier pipeline version](by-data-type.md#single-cell-rna-seq-mouse)

For full workflow implementation details, see the [ASAP-CRN sc-rnaseq-wf repository](https://github.com/ASAP-CRN/sc-rnaseq-wf) (formerly `pmdbs-sc-rnaseq-wf` and `harmonized-wf-dev`).

!!! warning "Important disclaimer"
    The pipeline outputs are curated, standardized processing outputs. They are not intended to be finished science.

    These outputs should be treated as a harmonized starting point for research, not as a substitute for study-specific analysis decisions. Users should review the pipeline assumptions, quality control thresholds, cell type annotations, covariates, and cohort structure before using the outputs for biological interpretation, publication-ready analysis, or hypothesis testing.

    The pipeline is intended to make processing choices explicit and consistent across datasets. More nuanced biological decisions should be made by researchers based on their specific scientific question.

## Processing decisions at a glance

| Question | Answer |
| --- | --- |
| Which cells were removed? | Cells over 10% mitochondrial counts, with a doublet score of 0.2 or more, or outside the [count and gene limits](#filtering). Each removed cell is listed in `filtered_out_cells.csv` |
| Why do limits differ between samples? | Samples are sequenced to different depths, so each one also gets limits based on its own median |
| Where do cell type names come from? | Cells are [matched to an Allen Institute reference](#cell-type-annotation). Human data uses a whole-brain atlas (Siletti et al. 2023) |
| Why are some cells `Unknown`? | The match wasn't confident enough (a score below 0.5). `C_scANVI` has a predicted label for every cell |
| Why are there cells from other studies? | Two sets of [reference cells](#reference-spike-ins-optional-human-only) are added to human data, to identify dopaminergic subtypes and to test the predicted labels |
| Why are there only about 3,000 genes? | Integration uses the [most informative genes](#highly-variable-genes). All genes are in the merged file |
| Was batch corrected? | Yes, by team, dataset, and batch. [scVI](#scvi-integration) is used for clusters and UMAP, and [Harmony](#harmony-integration) is included for comparison |
| Was disease status used? | No. The pipeline does no case-control comparison, so that's yours to design |

## What changed since pipeline v4.0.0

Cell type labels, QC thresholds and cluster resolutions all differ from v4.0.0, so cell counts, labels and clusters are not directly comparable between the two.

| Area | v5.0.0 | What it means for users |
| --- | --- | --- |
| Alignment | Cell Ranger v10.1.0; human reference uses GENCODE v44/Ensembl110 | Gene annotations and counts differ from earlier human outputs |
| Alignment files | Cell Ranger BAM files are kept as outputs | Read-level analysis no longer requires realigning the FASTQ files |
| Human cell type reference | Siletti whole human brain taxonomy used for the curated data, in place of SEA-AD | Labels are superclusters plus "Dopaminergic", not GABAergic/Glutamatergic classes |
| QC filtering | Per-sample MAD thresholds added; maximums raised from 100,000 to 150,000 UMIs and from 10,000 to 15,000 genes; minimums unchanged (500 UMIs, 300 genes) | Cutoffs adapt to each sample's sequencing depth |
| Removed cells | Saved in `filtered_out_cells.csv` with the filters each cell failed | You can check which samples lost the most cells, and why |
| Reference spike-ins (human) | Kamath et al. 2022 dopaminergic neurons; Siletti et al. 2023 midbrain cells | Remove spike-in cells before analyzing the cohort |
| Gene selection (human) | 17 Kamath dopaminergic marker genes always kept | The human gene set can slightly exceed 3,000 |
| Clustering | Leiden resolutions 0.2, 0.5 and 1.0 | Column names change to `leiden_res_0.20`, `leiden_res_0.50`, `leiden_res_1.00` |
| Metadata | Brain region levels 1–3 added | Cells can be subset by region directly |
| Downsampling | Optional (`n_cells`) | All cells are kept by default |
| Compute | Neighbors, Leiden, UMAP and Harmony run on GPU with rapids-singlecell | Embeddings and cluster numbers will not match earlier runs |
| File format | AnnData outputs from cohort analysis use LZF compression | Python opens them as usual; R and other readers need the HDF5 LZF filter plugin |

## Pipeline structure

The workflow has two major stages:

1. Preprocessing
2. Cohort analysis

## Preprocessing

Preprocessing is run once per sample. This stage prepares individual sample-level data before samples are combined into a cohort-level analysis.

Typical preprocessing steps include:

- Alignment and initial count generation
- Technical artifact removal
- Conversion into AnnData format
- QC metric calculation
- Doublet score calculation
- Sample, dataset, team, batch, sex, and brain region metadata assignment

Preprocessing outputs are generally sample-level files and include both raw/intermediate objects and files copied into staging as final workflow outputs.

### Cell Ranger and count generation

The pipeline uses Cell Ranger reference data as an input for read alignment and count generation. The specific transcriptome reference should match the organism and genome build used for the dataset. This is the first stage of the [preprocessing workflow](https://github.com/ASAP-CRN/sc-rnaseq-wf/blob/sc_rnaseq_analysis-v5.0.0/workflows/preprocess/preprocess.wdl), run once per sample directly on the raw FASTQ files.

Cell Ranger v10.1.0 is used with the 10x Genomics 2024-A references:

| Organism | Genome | Annotations |
| --- | --- | --- |
| Human | GRCh38 | GENCODE v44/Ensembl110 |
| Mouse | GRCm39 | GENCODE vM33/Ensembl110 |

Parse Biosciences datasets are an exception: they are not aligned with Cell Ranger, so the Cell Ranger details and files in this guide do not apply to them. See [how Parse data was processed](by-data-type.md#single-cell-rna-seq-parse-biosciences).

### CellBender

CellBender (v0.3.0) is used to remove technical artifacts from the count matrix, including count correction for ambient RNA molecules and random barcode swapping. See the [CellBender documentation](https://cellbender.readthedocs.io/en/latest/introduction/index.html) for details. The workflow preserves CellBender outputs and reports so users can inspect sample-level behavior.

### QC metrics and doublet scores

The pipeline calculates standard single-cell QC metrics and doublet scores. QC metrics include:

- Total counts per cell (`total_counts`)
- Number of genes detected per cell (`n_genes_by_counts`)
- Percent mitochondrial counts (`pct_counts_mt`)
- Percent ribosomal counts (`pct_counts_rb`)

Doublet scores are calculated per sample with [Scrublet](https://scanpy.readthedocs.io/en/stable/api/generated/scanpy.pp.scrublet.html) through Scanpy. The pipeline keeps the continuous `doublet_score` value and drops the binary `predicted_doublet` field, so filtering is based on the score threshold rather than a pre-assigned binary label.

### Metadata added during preprocessing

| Field | Meaning |
| --- | --- |
| `sample` | Sample identifier, including the replicate |
| `batch` | Batch value provided in the sample metadata |
| `team` | ASAP team identifier |
| `dataset` | Dataset identifier |
| `batch_id` | Team, dataset and batch combined; the default batch key for integration |
| `sex` | Sex provided in the sample metadata; `NA` if not provided |
| `brain_region_level_1` | Most granular anatomical region (abbreviation); `NA` if not provided |
| `brain_region_level_2` | Intermediate anatomical region (abbreviation); `NA` if not provided |
| `brain_region_level_3` | Coarse anatomical region (abbreviation); `NA` if not provided |

## Cohort analysis

Cohort analysis is run on a set of samples, either at the project/team level or across the full cohort.

This step can be rerun with different sample subsets, but adding or removing samples requires rerunning the cohort analysis. Intermediate files from previous cohort runs are not reused. The steps are defined in the [cohort analysis workflow](https://github.com/ASAP-CRN/sc-rnaseq-wf/blob/sc_rnaseq_analysis-v5.0.0/workflows/cohort_analysis/cohort_analysis.wdl), with the key integration logic in the [clustering workflow](https://github.com/ASAP-CRN/sc-rnaseq-wf/blob/sc_rnaseq_analysis-v5.0.0/workflows/cohort_analysis/cluster_data/cluster_data.wdl).

Cohort analysis runs in this order:

1. Merging sample AnnData objects and plotting initial QC metrics (with optional downsampling)
2. Filtering cells
3. Running MapMyCells
4. Normalization, feature selection, and PCA
5. Assigning high-confidence cell type labels
6. Adding reference spike-in cells (optional; human only)
7. scVI integration
8. scANVI label transfer
9. Clustering and UMAP visualization
10. Harmony integration, with final metadata and AnnData export
11. Integration metrics and UMAP plots

### Filtering

Filtering occurs after all samples are merged, using the QC metrics and doublet scores calculated during preprocessing.

The default cell-level filters are:

| Metric | Fixed threshold | Per-sample threshold |
| --- | --- | --- |
| Mitochondrial gene percentage | `pct_counts_mt <= 10` | None |
| Doublet score | `doublet_score < 0.2` | None |
| Total counts | `500 <= total_counts <= 150000` | Within 3 MADs below and 5 MADs above the sample median |
| Genes detected per cell | `300 <= n_genes_by_counts <= 15000` | Within 3 MADs below and 5 MADs above the sample median |

Cells must pass all filters, fixed and per-sample, to remain in the analysis.

MAD is the median absolute deviation. The median and MAD are calculated on log-transformed values (log1p). Only barcodes within both fixed ranges (total counts and genes detected) are used, so empty droplets do not skew them. If a sample's MAD is zero, only the fixed thresholds apply to that metric.

Every removed cell is listed in `<cohort_id>.filtered_out_cells.csv` with its QC metrics and one column per filter it failed. Use this file to check whether filtering removed a disproportionate share of cells from any sample.

These thresholds are intentionally general. They are useful for standardized processing across many datasets, but they may not be optimal for every biological question, brain region, cell type, or sample quality profile.

### Cell type annotation

The pipeline uses a two-stage cell type annotation strategy: MapMyCells reference mapping, then scANVI label transfer.

#### MapMyCells reference mapping

MapMyCells is run before feature selection so the annotation step can use as many genes as possible. The reference is set by the required `mmc_taxonomy` input:

| Workflow | `mmc_taxonomy` | Reference |
| --- | --- | --- |
| Human PMDBS | `Siletti` | Allen Brain Cell Atlas 10x whole human brain taxonomy (Siletti et al. 2023) |
| Human PMDBS | `SEAAD` | Allen Brain Map SEA-AD taxonomy |
| Mouse | `ABC` | Allen Brain Cell Atlas 10x whole mouse brain taxonomy |

**The human curated data was mapped to the Siletti taxonomy.** SEA-AD remains available for users running the pipeline themselves.

The taxonomy used in a run appears in its MapMyCells output file names. MapMyCells produces mapping results with taxonomy labels and confidence-related metrics, including correlation coefficients and bootstrapping probabilities.

#### High-confidence cell type assignment

The pipeline creates high-confidence cell type labels from MapMyCells results. The label level depends on the taxonomy.

For human data mapped to Siletti:

- Cells are labeled with their supercluster (for example, "Astrocyte").
- Cells in cluster `Splat_395` are labeled "Dopaminergic", using cluster-level confidence scores. This cluster otherwise sits within the heterogeneous "Splatter" supercluster.

For human data mapped to SEA-AD:

- GABAergic neurons are labeled from the neuronal GABAergic class.
- Glutamatergic neurons are labeled from the neuronal glutamatergic class.
- Non-neuronal and non-neural cells use subclass-level labels.
- There is no dopaminergic class in this taxonomy.

For mouse data:

- GABAergic, glutamatergic, and serotonergic neurons are identified from class labels.
- Non-neuronal cells use subclass-level labels.

The pipeline marks lower-confidence mappings as `Unknown` in `cell_type`. The original call is kept in `phenotype`. A mapping is considered lower-confidence if either the correlation coefficient (`rho`) or the bootstrapping probability (`prob`) is below 0.5.

#### Reference spike-ins (optional; human only)

Reference cells can be added to the cohort before integration. The human curated data includes cells from both sources below. Each source has a different purpose:

| Source | Cells added | Purpose |
| --- | --- | --- |
| [Kamath et al. 2022](https://pubmed.ncbi.nlm.nih.gov/35513515/) | Dopaminergic neurons with subtype labels | Lets scANVI assign dopaminergic subtypes, such as `SOX6_AGTR1` |
| [Siletti et al. 2023](https://pubmed.ncbi.nlm.nih.gov/37824663/) | Midbrain cells, added without labels | Tests scANVI predictions against known labels; only meaningful with the Siletti taxonomy |

In spike-in runs, reference cells are marked `is_spike_in = True` in the final AnnData object. They are also included in the final metadata CSV, UMAPs and clusters. Remove them before analyzing the cohort.

The Siletti benchmark is saved as `<cohort_id>.spike_in_benchmark.csv`, with precision, recall and F1 for each cell type. Kamath subtype predictions are counted as "Dopaminergic" in this benchmark.

#### scANVI label transfer

scANVI is trained on the high-confidence labels and then predicts a label for every cell, including cells initially marked as `Unknown`. A cell's scANVI label can therefore differ from its MapMyCells label.

The outputs keep the two apart:

| Column | Contents |
| --- | --- |
| `cell_type` | Direct high-confidence MapMyCells label, or `Unknown` |
| `C_scANVI` | Model-predicted label for every cell |
| `scanvi_labels` | Labels scANVI was trained on; in human curated data, not mouse |

When Kamath cells are added, cohort cells that MapMyCells called "Dopaminergic" are set to `Unknown` in `scanvi_labels`, so scANVI can assign them a subtype. Their `cell_type` value stays "Dopaminergic".

Users should review confidence metrics and consider whether the provided labels are appropriate for their downstream question. Cell types that are rare or missing in the reference may be mislabeled or `Unknown`.

### Processing and integration

After filtering and reference mapping, the pipeline performs standard processing steps:

- Stores raw (CellBender-corrected) counts in a `counts` layer
- Normalizes total counts to 10,000 per cell
- Applies log transformation
- Scores cell cycle
- Selects highly variable genes
- Runs PCA (30 components)
- Runs scVI integration
- Runs scANVI label prediction
- Builds nearest-neighbor graph
- Runs Leiden clustering
- Computes UMAP
- Runs Harmony integration

#### Highly variable genes

The default number of highly variable genes is 3,000. They are selected using the [highly_variable_genes method from Pearson's residuals](https://scanpy.readthedocs.io/en/stable/generated/scanpy.experimental.pp.highly_variable_genes.html#scanpy.experimental.pp.highly_variable_genes), applied to the raw counts layer. The workflow uses the batch key during highly variable gene selection.

For human data, [17 dopaminergic neuron marker genes](https://github.com/ASAP-CRN/sc-rnaseq-wf/blob/sc_rnaseq_analysis-v5.0.0/docker/sc_tools/resources/da_marker_genes_kamath_hm.txt) from Kamath et al. 2022 are kept even if they are not among the top 3,000. This happens whether or not Kamath cells are spiked in.

#### scVI integration

The pipeline uses scVI to generate an integrated latent representation. This is intended to reduce technical or batch-associated variation while preserving meaningful biological structure. The default batch key is `batch_id`, and the default scVI latent key is `X_scVI`.

#### scANVI labeling

The pipeline uses scANVI for semi-supervised label transfer based on the high-confidence labels derived from MapMyCells, plus the Kamath subtype labels when those cells are added. The default scANVI latent key is `X_scANVI`, and the default prediction column is `C_scANVI`.

#### Harmony integration

Alongside scVI and scANVI, the final integrated AnnData object also includes Harmony-corrected principal components (`X_pca_harmony`), giving users more than one integration method to compare. Harmony corrects the PCA embedding directly and is independent of scVI and scANVI.

#### Clustering and UMAP

The pipeline computes neighbors from the scVI latent representation and runs Leiden clustering at multiple resolutions. The default resolutions are 0.2, 0.5 and 1.0.

UMAP is generated for visualization. UMAPs should be interpreted as visual summaries of the integrated latent space, not as direct proof of biological separation.

## Next

See [Single-cell RNA-seq output files](outputs.md) for what the pipeline produces and how to use it.

## Pipelines for other data types

- **Bulk RNA-seq:** [bulk-rnaseq-wf](https://github.com/ASAP-CRN/bulk-rnaseq-wf)
- **Spatial (Visium, GeoMx):** [spatial-transcriptomics-wf](https://github.com/ASAP-CRN/spatial-transcriptomics-wf)
- **Visium with single-cell:** [spatial-sc-rnaseq-integration-wf](https://github.com/ASAP-CRN/spatial-sc-rnaseq-integration-wf)
- **Single-nucleus ATAC-seq:** [sc-atacseq-wf](https://github.com/ASAP-CRN/sc-atacseq-wf)
- **Parse single-nucleus RNA-seq:** [split-pipe-wf](https://github.com/ASAP-CRN/split-pipe-wf)

[See what each one does, and what to watch for](by-data-type.md){ .hub-more }
