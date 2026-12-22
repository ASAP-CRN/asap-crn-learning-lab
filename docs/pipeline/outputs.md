# Single-cell RNA-seq output files

**CRN Release [[single_cell_release]]** · Pipeline [sc_rnaseq_analysis-[[single_cell_pipeline]]](https://github.com/ASAP-CRN/sc-rnaseq-wf/releases/tag/sc_rnaseq_analysis-[[single_cell_pipeline]])

These files and columns are for **single-cell and single-nucleus RNA-seq only**. Working with another data type? See [how other data types were processed](by-data-type.md).

The pipeline produces curated data at two levels: dataset-level data curated per ASAP team, and fully harmonized cohort-level data that integrates all contributing teams. Both levels have the same set of cohort analysis files. Sample-level preprocessing files are found at the dataset level only. Raw FASTQ data is also available separately for teams that need to start from the original sequencing files.

## Where the files are

| Level | Bucket |
| --- | --- |
| Dataset (human PMDBS) | `gs://asap-curated-<team_name>-pmdbs-<sc_dataset_name>` |
| Cohort (human PMDBS) | `gs://asap-curated-cohort-pmdbs-sc-rnaseq` |

Cohort analysis files are in the `cohort_analysis/` folder at both levels. Sample-level files are in the `preprocess/` folder at the dataset level. Each folder also has a `MANIFEST.tsv` listing every file with its md5 hash, timestamp, and workflow name, version and release.

## Preprocessing files (dataset level)

File names start with `<ASAP_dataset_id>.<ASAP_sample_id>_<replicate>.`, shown below as `<prefix>.`

| File | Type | Description | Location |
| --- | --- | --- | --- |
| Gene expression matrix (raw) | H5 | Raw gene expression matrix from Cell Ranger | `preprocess/<prefix>.raw_feature_bc_matrix.h5` |
| Gene expression matrix (filtered) | H5 | Filtered gene expression matrix from Cell Ranger | `preprocess/<prefix>.filtered_feature_bc_matrix.h5` |
| Molecule information | H5 | Detailed molecular data from Cell Ranger | `preprocess/<prefix>.molecule_info.h5` |
| Cell Ranger metrics | CSV | Metrics summary from Cell Ranger | `preprocess/<prefix>.metrics_summary.csv` |
| Aligned reads | BAM, BAI | Position-sorted alignments and index from Cell Ranger | `preprocess/<prefix>.possorted_genome_bam.bam` and `.bam.bai` |
| Cell Ranger outputs | TAR.GZ | Archive of the Cell Ranger output directory | `preprocess/<prefix>.cellranger_sc_rnaseq_outputs.tar.gz` |
| CellBender | H5 | Ambient RNA-removed counts, cell-containing barcodes only | `preprocess/<prefix>.cellbender_filtered.h5` |
| CellBender report | HTML | Sample-level CellBender report; metrics, log, plots and other CellBender files are alongside | `preprocess/<prefix>.cellbender_report.html` |
| Sample AnnData object | H5AD | CellBender-corrected counts with QC metrics, doublet scores and metadata; unfiltered | `preprocess/<prefix>.cleaned_unfiltered.h5ad` |

## Cohort analysis files (dataset and cohort levels)

`<cohort_id>` is the team ID for dataset-level data, or the cohort name for cohort-level data.

| Stage | File | Type | Description | Location |
| --- | --- | --- | --- | --- |
| Processed | Sample list | TSV | All samples contributing to the curated data | `cohort_analysis/<cohort_id>.sample_list.tsv` |
| Processed | Initial cell metadata | CSV | Cell metadata for merged samples, before filtering | `cohort_analysis/<cohort_id>.initial_metadata.csv` |
| Processed | Merged AnnData object | H5AD | All genes and all barcodes for merged samples, before filtering | `cohort_analysis/<cohort_id>.merged_cleaned_unfiltered.h5ad` |
| Processed | Filtered-out cells | CSV | Every removed cell and the filters it failed | `cohort_analysis/<cohort_id>.filtered_out_cells.csv` |
| Processed | MapMyCells results (human) | CSV, JSON, TXT | Full mapping results and log | `cohort_analysis/<cohort_id>.mmc_otf_mapping.<mmc_taxonomy>.*` |
| Processed | MapMyCells results (mouse) | CSV, JSON, TXT | Full mapping results and log | `cohort_analysis/<cohort_id>.mmc_markers_mapping.ABC.*` |
| Processed | MapMyCells cell types | Parquet | High-confidence labels, confidence scores and taxonomy names | `cohort_analysis/<cohort_id>.mmc_results.parquet` |
| Processed | Gene lists | CSV | All genes, and the selected genes | `cohort_analysis/<cohort_id>.all_genes.csv` and `.hvg_genes.csv` |
| Integrated | scVI model | TAR.GZ | Trained scVI model | `cohort_analysis/<cohort_id>.scvi_model.tar.gz` |
| Integrated | scANVI model | TAR.GZ | Trained scANVI model | `cohort_analysis/<cohort_id>.scanvi_model.tar.gz` |
| Integrated | scANVI cell types | Parquet | Predicted label for every cell | `cohort_analysis/<cohort_id>.scanvi_cell_types.parquet` |
| Final | Final full artifact | H5AD | Integrated AnnData object with annotations and all embeddings | `cohort_analysis/<cohort_id>.final.h5ad` |
| Final | Final metadata | CSV | Cell metadata, annotations, clusters and UMAP coordinates | `cohort_analysis/<cohort_id>.final_metadata.csv` |

## What is in the final AnnData object

**The final object contains only the selected genes** (about 3,000), in both `X` and the `counts` layer. For all genes, use the merged AnnData object.

| Location | Contents |
| --- | --- |
| `X` | Log-normalized expression for the selected genes |
| `layers["counts"]` | Raw (CellBender-corrected) counts for the selected genes |
| `obs["cell_type"]`, `obs["phenotype"]` | MapMyCells label after and before the confidence threshold |
| `obs["rho"]`, `obs["prob"]` | MapMyCells correlation and bootstrapping probability |
| `obs["C_scANVI"]` | scANVI label for every cell |
| `obs["leiden_res_*"]` | Leiden clusters at each resolution |
| `obsm["X_pca"]`, `obsm["X_umap"]` | PCA and UMAP |
| `obsm["X_scVI"]`, `obsm["X_scANVI"]`, `obsm["X_pca_harmony"]` | Integrated embeddings |
| `obs["is_spike_in"]`, `obs["spike_in_source"]` | Spike-in flag and source; human only |
| `obs["ground_truth_cell_type"]` | Reference label of spike-in cells; human only |

## QC and validation summaries

A family of plots illustrates the quality control (QC) statistics and gives an overall picture of the dataset. Violin plots show each QC metric before filtering. UMAP plots show metadata, cell types, clusters and QC metrics after filtering and integration.

| File | Type | Description | Location |
| --- | --- | --- | --- |
| Groups UMAP | PNG | UMAP labeled by sample, batch_id, cell_type, and Leiden clusters at each resolution | `cohort_analysis/<cohort_id>.groups.umap.png` |
| Features UMAP | PNG | UMAP labeled by n_genes_by_counts, total_counts, pct_counts_mt, pct_counts_rb, doublet_score, S_score, and G2M_score | `cohort_analysis/<cohort_id>.features.umap.png` |
| QC: N genes by count | PNG | Violin plot for n_genes_by_counts | `cohort_analysis/<cohort_id>.n_genes_by_counts.violin.png` |
| QC: total counts | PNG | Violin plot for total_counts | `cohort_analysis/<cohort_id>.total_counts.violin.png` |
| QC: percent mitochondrial | PNG | Violin plot for pct_counts_mt | `cohort_analysis/<cohort_id>.pct_counts_mt.violin.png` |
| QC: percent ribosomal | PNG | Violin plot for pct_counts_rb | `cohort_analysis/<cohort_id>.pct_counts_rb.violin.png` |
| QC: doublet scores | PNG | Violin plot for doublet_score | `cohort_analysis/<cohort_id>.doublet_score.violin.png` |
| Scib values table | CSV | scib-metrics validation of outputs | `cohort_analysis/<cohort_id>.scib_report.csv` |
| Scib validation figure | SVG | Batch correction vs. biological conservation (currently unplatformed) | `cohort_analysis/<cohort_id>.scib_results.svg` |
| Spike-in benchmark | CSV | scANVI precision, recall and F1 on Siletti cells; human only | `cohort_analysis/<cohort_id>.spike_in_benchmark.csv` |

The final data is benchmarked with [scib-metrics](https://scib-metrics.readthedocs.io/en/stable/index.html), which characterizes biological conservation and batch correction. It compares unintegrated PCA, scVI and Harmony, using the scANVI labels as cell types. Spike-in cells are excluded, and cohorts above 500,000 cells are randomly subsampled to 500,000.

## Raw data

Raw data refers to the FASTQ files transferred by each ASAP CRN team. These files are available, but are stored in "requester pays" buckets on Google Cloud Platform, so a Google Cloud billing account must be registered to access them. See [this guide](https://workbench.verily.com/workspaces/asap-crn-reference-workspace/resources/9099df22-8412-4c7c-adb7-810f261d0820/docs/how-to-access-and-analyze-raw-files-in-verily-workbench.html) for more information on accessing and analyzing raw files in Verily Workbench.

Raw data buckets are named `gs://asap-raw-<team_name>-<source>-<dataset_name>`.

## Using the outputs

### Use the curated outputs as-is when

Use curated outputs when you want to:

- Start from a standardized, harmonized version of the data
- Explore the cohort structure
- Review metadata and sample composition
- Inspect QC metrics
- Run through a CRN tutorial or onboarding analyses (see the [ASAP CRN learning lab](https://github.com/ASAP-CRN/asap-crn-learning-lab))
- Compare broad cell type distributions
- Use a consistent starting object for downstream analysis

The recommended starting points are often the final full artifact and its accompanying metadata, described above:

- Use the final AnnData object, `<cohort_id>.final.h5ad`, when you need expression for the selected genes, embeddings, annotations, and metadata together.
- Use the final metadata CSV, `<cohort_id>.final_metadata.csv`, when you only need sample, cell, annotation, QC, or clustering metadata.
- Use the merged AnnData object, `<cohort_id>.merged_cleaned_unfiltered.h5ad`, when you need all genes or want to apply your own QC filters. It already has ambient RNA removed and includes QC metrics and doublet scores.

The human curated data includes spiked-in reference cells. Remove them first:

```python
import scanpy as sc

adata = sc.read_h5ad("<cohort_id>.final.h5ad")
if "is_spike_in" in adata.obs:
    adata = adata[~adata.obs["is_spike_in"].astype(bool)].copy()
```

### Check before you build on the outputs

Use these checks to decide whether a cross-dataset analysis is reasonable:

- Are QC metrics comparable across teams and samples? See the violin plots and `final_metadata.csv`.
- After integration, do cells group by cell type rather than by sample or team? See the UMAPs and `scib_report.csv`.
- Do the MapMyCells (`cell_type`) and scANVI (`C_scANVI`) labels agree, and are the expected cell types present in the expected proportions?
- Are the cell types of interest present in enough samples and cells to compare groups?

If not, consider different filters, a different reference, a subset of samples, or analyzing datasets separately.

### Reprocess or customize when

Users should consider reprocessing, subsetting, or customizing the workflow when their analysis requires decisions that differ from the standardized CRN processing assumptions. Examples include:

- Testing a specific biological hypothesis
- Focusing on one brain region
- Comparing disease versus control within a restricted donor set
- Studying a rare cell population
- Requiring more stringent QC
- Using a different cell type annotation strategy or reference taxonomy
- Changing the batch correction variable
- Including or excluding specific covariates
- Reintegrating a subset of samples or cell types

When reprocessing:

- **Start from the merged AnnData object** to avoid rerunning Cell Ranger and CellBender, the most expensive steps per sample.
- **Use raw counts for scVI and scANVI**, not normalized values.
- **Choose the batch key carefully.** Integrating on a variable confounded with biology, such as disease status or brain region, removes real signal.
- **Pick a reference that matches your tissue**, and check that it contains the cell types you care about.
- **Plan for scale.** A cohort of several million cells needs hundreds of GB of RAM for merging and QC, and a GPU for integration and clustering. Set `n_cells` to test parameters on a random subset first.

All input parameters, defaults and tool versions are listed in the [v5.0.0 README](https://github.com/ASAP-CRN/sc-rnaseq-wf/blob/sc_rnaseq_analysis-v5.0.0/README.md).
