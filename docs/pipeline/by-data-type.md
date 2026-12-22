# How other data types were processed

**Working with human brain single-cell RNA-seq?** It has a full guide, covering every processing step, threshold, and output.

[Open the single-cell RNA-seq guide](index.md){ .hub-button }

Every other data type has its own pipeline on GitHub, with its own version number. Advice for one type often doesn't apply to another.

## Find your pipeline

| Data type | Pipeline on GitHub | Version | CRN Release |
| --- | --- | --- | --- |
| [**Bulk RNA-seq**](#bulk-rna-seq) | [bulk-rnaseq-wf](https://github.com/ASAP-CRN/bulk-rnaseq-wf) | Human `v1.1.1`, cultured cells `v2.0.0`, mouse `v3.0.0` | `v5.1.0` |
| [**Spatial (Visium, GeoMx)**](#spatial) | [spatial-transcriptomics-wf](https://github.com/ASAP-CRN/spatial-transcriptomics-wf) | Visium `v1.0.0` or `v1.0.1`, GeoMx `v1.0.0` | `v5.1.0` |
| [**Visium with single-cell**](#visium-with-single-cell) | [spatial-sc-rnaseq-integration-wf](https://github.com/ASAP-CRN/spatial-sc-rnaseq-integration-wf) | `v1.0.0` | See GitHub |
| [**Single-nucleus ATAC-seq**](#single-nucleus-atac-seq) | [sc-atacseq-wf](https://github.com/ASAP-CRN/sc-atacseq-wf) | `v1.0.0` | `v5.1.0` |
| [**Parse single-nucleus RNA-seq**](#single-cell-rna-seq-parse-biosciences) | [split-pipe-wf](https://github.com/ASAP-CRN/split-pipe-wf) | `v1.0.0` | `v6.0.0` |
| [**Mouse single-cell RNA-seq**](#single-cell-rna-seq-mouse) | [sc-rnaseq-wf](https://github.com/ASAP-CRN/sc-rnaseq-wf) | `v4.0.0` or `v4.1.0` | `v5.1.0` |

**CRN Release** is the release these versions were checked against. For the version behind each dataset, see the [Collection Manifest](../rosetta-stone/collections.md).

!!! note "Pipeline and release numbers are separate"
    Pipeline `v5.0.0` for single-cell RNA-seq isn't the same thing as CRN Release `v5.0.0`. When you cite the data, give the data type, the pipeline version, and the CRN Release.

## What differs between data types

| | Single-cell RNA-seq | ATAC-seq | Spatial | Bulk RNA-seq |
| --- | --- | --- | --- | --- |
| **Each row is** | A cell | A cell | A spot (Visium) or segment (GeoMx), which can hold many cells | A sample |
| **Cell type labels** | Yes | Yes, inferred from open chromatin | Not for single cells. [Estimated per spot](#visium-with-single-cell) for Visium | No |
| **Teams combined** | Yes | Yes, though it has one dataset so far | No, each team is processed separately | Only to compare results across teams |
| **Compares cases and controls** | No | No | No | Yes |
| **Reference cells to remove** | Yes, in human 10x data | No | No | No |

## Bulk RNA-seq

- **Processing:** reads are trimmed, then counted in one or both of two ways. `alignment_mode` uses STAR and Salmon, and `mapping_mode` uses Salmon alone. File names include the mode.
- **Open first:** the files ending in `pydeseq2_significant_genes.csv` for results, or `dds.pkl` for the counts and model in Python.
- **Watch for:** this pipeline does compare cases with controls. Genes are listed as significant at an adjusted p-value below 0.05 and an absolute log2 fold change above 1. Check that comparison fits your question, and don't mix results from the two modes.

[Bulk RNA-seq pipeline on GitHub](https://github.com/ASAP-CRN/bulk-rnaseq-wf){ .hub-more }

## Spatial

- **Visium processing:** Space Ranger, then filtering, clustering, and a search for genes whose expression depends on location. By default, spots need at least 5,000 counts and 3,000 genes.
- **GeoMx processing:** segments and genes with weak signal are removed, then segments are normalized and clustered.
- **Open first:** `final.h5ad` for either type. For Visium, `moran_top_10_variable_genes.csv` lists the top location-dependent genes.
- **Watch for:** clusters group spots or segments, not cells. Don't read a cluster as a cell type.

[Spatial pipelines on GitHub](https://github.com/ASAP-CRN/spatial-transcriptomics-wf){ .hub-more }

## Visium with single-cell

A Visium spot can hold many cells. This pipeline estimates how much of each cell type is in every spot, using the CRN single-cell data as its reference.

- **Processing:** Cell2location learns what each cell type looks like from human single-cell data, then maps those types onto each Visium sample. Spots are clustered by their cell type mix, not by gene expression.
- **Open first:** `deconvoluted_clustered.h5ad`, one per sample.
- **Watch for:** the values are estimates for a spot, not labels for single cells. GeoMx isn't covered.

[Visium and single-cell pipeline on GitHub](https://github.com/ASAP-CRN/spatial-sc-rnaseq-integration-wf){ .hub-more }

## Single-nucleus ATAC-seq

- **Processing:** Cell Ranger ATAC, then SnapATAC2 for quality control, MACS3 to call peaks, and Harmony and PeakVI to combine samples.
- **Open first:** `final.h5ad`, or `final_metadata.csv` for cell information only.
- **Watch for:** cell types are inferred from open chromatin near genes, not measured expression, so they're less certain than RNA labels. Version `v1.0.0` matches cells to a cortex reference (SEA-AD), so types found only outside the cortex can be mislabeled.

[ATAC-seq pipeline on GitHub](https://github.com/ASAP-CRN/sc-atacseq-wf/tree/sc_atacseq_analysis-v1.0.0){ .hub-more }

## Single-cell RNA-seq, Parse Biosciences

One dataset, `voet-pmdbs-sn-rnaseq-parsebio`, was made with Parse Biosciences kits instead of 10x. It has its own pipeline, so the Cell Ranger and CellBender steps in the single-cell guide don't apply.

- **Processing:** reads are aligned and cells are called with Parse's `split-pipe`. Doublet, count, and gene filters match the 10x pipeline.
- **Open first:** `DS_PMDBS_0038.merged.mmc.h5ad`. It has all genes, raw counts in `X`, and cell type labels.
- **Watch for:** the two Parse runs are merged but not batch corrected. All Parkinson's and substantia nigra samples are in the second run, so correcting for run could remove real biology.

[Parse pipeline on GitHub](https://github.com/ASAP-CRN/split-pipe-wf){ .hub-more }

## Single-cell RNA-seq, mouse

The [single-cell guide](index.md) covers mouse too, but describes pipeline `[[single_cell_pipeline]]`. The mouse files recorded for CRN Release `v5.1.0` came from `v4.0.0` or `v4.1.0`, so check the [changes since v4.0.0](index.md#what-changed-since-pipeline-v400) before you rely on a threshold or column name.

Mouse data uses a mouse brain reference for cell types, and has no reference cells to remove.
