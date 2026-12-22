# Release Compatibility

This document tracks compatibility between the Learning Lab repository and major CRN Cloud releases.

It helps you identify:
- which CRN release the notebooks in this repo were tested against
- which datasets and data collections each tutorial uses
- the recommended Verily Workbench workspace and data collections for that release

To browse notebooks by question, with the app size and inputs each one needs, use the [analysis finder](https://asap-crn.github.io/asap-crn-learning-lab/analyze/) on the Learning Lab site.

## Current Supported Release

**Current CRN Release:** `v6.0.0`
**Status:** `current`
**Validated on:** `2026-12-22`
**Repo tag:** `crn-v6.0`

### Recommended Verily Workbench Resources

| Resource Type | Name | Purpose | Link |
|---------------|------|---------|------|
| Workspace | `ASAP CRN Learning Lab Workspace V6` | Primary recommended workspace for current tutorials | [asap-crn-learning-lab-ws-v6](https://workbench.verily.com/workspaces/asap-crn-learning-lab-ws-v6) |
| Data Collection | `PMDBS Single-cell RNAseq Collection V4` | PMDBS sc/snRNA-seq data for this release (workspace resource `01_PMDBS/pmdbs-sc-rnaseq-v4`) | [asap-crn-pmdbs-scrnaseq-collection](https://workbench.verily.com/data-collections/asap-crn-pmdbs-scrnaseq-collection) |
| Data Collection | `PMDBS Spatial RNAseq Collection V1` | PMDBS spatial data for this release (workspace resource `01_PMDBS/pmdbs-spatial-rnaseq-v1`) | [asap-crn-pmdbs-spatial-rnaseq-collection](https://workbench.verily.com/data-collections/asap-crn-pmdbs-spatial-rnaseq-collection) |

### What changed for notebook users in v6.0.0

- **New resource layout.** Collections are in numbered resource folders (`01_PMDBS`, `02_Mouse`, `03_Invitro`), and the PMDBS single-cell dataset is now `pmdbs-sc-rnaseq-v4`. Update the paths in any notebook you wrote for v5.
- **Reference spike-in cells.** The single-cell pipeline adds reference dopaminergic neurons (Kamath et al. 2022) and midbrain cells (Siletti et al. 2023) to the human cohort, flagged `is_spike_in = True`. They aren't cohort samples. The notebooks remove them, and your own analyses should too.
- **completely merged metadata tables.** Metadata Assembly now merges SAMPLE, SUBJECT, CLINPATH, CONDITION, and ASSAY, and stops if any table has more than one row per key.

---

## Release Summary

| CRN Release | Repo Tag | Status | Validated On | Notes |
|-------------|----------|--------|--------------|-------|
| `v6.0.0` | `crn-v6.0` | `current` | `2026-12-22` | Compatible with the v6.0.0 release of ASAP CRN Cloud |
| `v5` | `crn-v5.0` | `archived` | `2026-06-11` | Compatible with the v5 release of ASAP CRN Cloud |
| `v4` | `crn-v4.0` | `archived` | `2026-04-24` | Compatible with the v4 release of ASAP CRN Cloud |

---

## Tutorials by Release

### CRN Release `v6.0.0`

All use the `ASAP CRN Reference Workspace V6` or `ASAP CRN Learning Lab Workspace V6`, except GP2 × CRN Interoperability, which needs the GP2 × ASAP CRN workspace.

| Tutorial / Notebook | Dataset(s) | Data Collection | Status | Notes |
|---------------------|------------|-----------------|--------|-------|
| `tutorials/Workshops/00_pilot_workshop_series/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V4` | `supported` | Notebooks 02 and 03 need at least 32 GB of memory |
| `tutorials/Sample_Notebooks/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V4` | `supported` | Python and R versions |
| `tutorials/Spatial_RNAseq/01_load_spatial_data_visium_geomx.ipynb` | `edwards-pmdbs-spatial-geomx-th`, `scherzer-pmdbs-spatial-visium-mtg` | `PMDBS Spatial RNAseq Collection V1` | `supported` | Loading and plotting only |
| `tutorials/Metadata_Assembly/` | `cohort-pmdbs-sc-rnaseq` (metadata tables) | `PMDBS Single-cell RNAseq Collection V4` | `supported` | Merges SAMPLE, SUBJECT, CLINPATH, CONDITION, and ASSAY |
| `tutorials/Rare_Celltype_Analysis/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V4` | `supported` | Part 1: n1-highmem-16. Part 2: n1-standard-32 with a T4 GPU. 500 GB disk |
| `tutorials/GP2_CRN_Interoperability/` | `cohort-pmdbs-sc-rnaseq` (metadata), GP2 release 12 | `PMDBS Single-cell RNAseq Collection V4` | `supported` | Requires GP2 Tier 2 access. Run `Metadata_Assembly/` first |
| `case_studies/SN_CellType_Annotation/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V4` | `supported` | n1-highmem-16 with a 500 GB disk |

### CRN Release `v5`

All use the `ASAP CRN Learning Lab Workspace V5`.

| Tutorial / Notebook | Dataset(s) | Data Collection | Status |
|---------------------|------------|-----------------|--------|
| `tutorials/Workshops/00_pilot_workshop_series/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V3` | `supported` |
| `tutorials/Sample_Notebooks/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V3` | `supported` |
| `tutorials/Spatial_RNAseq/01_load_spatial_data_visium_geomx.ipynb` | `edwards-pmdbs-spatial-geomx-th`, `scherzer-pmdbs-spatial-visium-mtg` | `PMDBS Spatial RNAseq Collection V1` | `supported` |
| `tutorials/Metadata_Assembly/` | `cohort-pmdbs-sc-rnaseq` (metadata tables) | `PMDBS Single-cell RNAseq Collection V3` | `supported` |
| `tutorials/Rare_Celltype_Analysis/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V3` | `supported` |
| `tutorials/GP2_CRN_Interoperability/` | `cohort-pmdbs-sc-rnaseq` (metadata), GP2 release 12 | `PMDBS Single-cell RNAseq Collection V3` | `supported` |
| `case_studies/SN_CellType_Annotation/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V3` | `supported` |

To run the v5 versions, check out repo tag `crn-v5.0`.

### CRN Release `v4`

All use the `ASAP CRN Learning Lab Workspace V4`.

| Tutorial / Notebook | Dataset(s) | Data Collection | Status |
|---------------------|------------|-----------------|--------|
| `tutorials/Workshops/00_pilot_workshop_series/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V3` | `supported` |
| `case_studies/SN_CellType_Annotation/` | `cohort-pmdbs-sc-rnaseq` | `PMDBS Single-cell RNAseq Collection V3` | `supported` |

---

## Workspace Guidance

Use the workspace and data collection links above as the recommended starting point for this release.

- Prefer the workspace listed for the current release.
- Prefer the most up-to-date data collection listed for the tutorial or dataset.
- If more than one workspace is listed, choose the one aligned to your dataset or workflow.
- Older releases stay documented for reference but are not actively maintained.

To find versions and bucket paths for a specific dataset, use the [Dataset Finder](https://asap-crn.github.io/asap-crn-learning-lab/rosetta-stone/datasets/).
