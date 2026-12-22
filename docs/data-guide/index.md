# Data guide

Work out which dataset, file, and column you need. **This site explains the data but doesn't hold it.**

<div class="hub-go" markdown>

<div class="hub-platform hub-explorer" markdown>
### Looking for data?

Browse the datasets and apply for access. You can browse without signing in.

[Go to CRN Cloud Explorer](https://cloud.parkinsonsroadmap.org/collections){ .hub-button }
</div>

<div class="hub-platform hub-workbench" markdown>
### Already approved?

Open the data in your own workspace.

[Go to Verily Workbench](https://workbench.verily.com/workspaces/asap-crn-reference-workspace){ .hub-button }
</div>

</div>

## 1. Choose a dataset

Start with what you want to study.

<div class="hub-rows" markdown>

| You want to study | Collection |
| --- | --- |
| **Single cells in human brain** | `pmdbs-sc-rnaseq` |
| **Genes located in human tissue** | `pmdbs-spatial-rnaseq` |
| **Whole-tissue human brain** | `pmdbs-bulk-rnaseq` |
| **Open chromatin in human brain** | `pmdbs-sc-atacseq` |
| **Mouse models** | `mouse-sc-rnaseq`, `mouse-spatial-rnaseq`, or `mouse-bulk-rnaseq` |
| **Cultured cells** | `invitro-bulk-rnaseq` |

</div>

Some collections have a **cohort** dataset (its name starts with `cohort-`) for working across teams. For a single study, use one **team's** dataset.

[Find versions and file paths in the Dataset Finder](../rosetta-stone/datasets.md){ .hub-more }

??? question "Why does a file path show an older release?"
    Files stay under the release that last changed them. If a dataset hasn't changed since `v3.0.0`, its path still says `v3.0.0` in later releases, and it's still current.

## 2. Choose a file

The file to open depends on the data type.

### Single-cell RNA-seq { #single-cell-rna-seq-files }

Most analyses start with `final.h5ad`. These files are in the `cohort_analysis/` folder.

<div class="hub-rows" markdown>

| You need | Open |
| --- | --- |
| **Cell types, clusters, and UMAP** | `final.h5ad` |
| **Cell information only** | `final_metadata.csv` |
| **All genes, or your own QC** | `merged_cleaned_unfiltered.h5ad` |
| **Which cells were removed** | `filtered_out_cells.csv` |

</div>

!!! warning "Before you use the single-cell `final.h5ad`"
    - It has only the **selected genes, about 3,000**. If your gene is missing, it may still be in the merged file.
    - The human file also contains **reference cells from other studies**. Remove cells where `is_spike_in` is `True`.

[See all single-cell RNA-seq output files](../pipeline/outputs.md){ .hub-more }

### Other data types

<div class="hub-rows" markdown>

| Data type | Start with |
| --- | --- |
| **ATAC-seq** | `final.h5ad` |
| **Spatial (Visium or GeoMx)** | `final.h5ad`, one per team |
| **Bulk RNA-seq** | `pydeseq2_significant_genes.csv` for results, or `dds.pkl` for counts |

</div>

[See what to watch for in each data type](../pipeline/by-data-type.md){ .hub-more }

### Donor and clinical details

For human brain data of any type, these are in the tables in the `metadata/` folder.

## 3. Choose a column

<div class="hub-rows" markdown>

| You want to | Use | Data type |
| --- | --- | --- |
| **Compare cases and controls** | `condition_id` | Human brain, any type |
| **Count people** | `ASAP_subject_id` | Human brain, any type |
| **Filter by brain region** | `region_level_2` | Human brain, any type |
| **Use a cell type label** | `cell_type` or `C_scANVI` | Single-cell RNA-seq |

</div>

For mouse and cell-line data, check the column names in the [Data Dictionary](https://storage.googleapis.com/asap-public-assets/wayfinding/ASAP-CRN-Cloud-Data-Dictionary.pdf) first.

[See more metadata columns, and what to watch for](metadata-columns.md){ .hub-more }

## Look up datasets from Python

The Rosetta Stone's records are also available in a single Python file. Download [`crn_rosetta.py`](https://github.com/ASAP-CRN/asap-crn-learning-lab/blob/main/scripts/crn_rosetta.py) next to your notebook:

```python
from crn_rosetta import Catalog

cat = Catalog.from_github()
[d.name for d in cat.datasets(collection="pmdbs-sc-rnaseq")]   # list a collection
cat.paths("hafler-pmdbs-sn-rnaseq-pfc")["curated"]             # get a bucket path
```

[See everything it can do](https://github.com/ASAP-CRN/asap-crn-learning-lab/blob/main/scripts/README.md)
