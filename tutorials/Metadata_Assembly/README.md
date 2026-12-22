# Metadata Assembly
 
Build one cleaned, sample-level metadata table for a CRN Cloud cohort by merging its SAMPLE, SUBJECT, CLINPATH, CONDITION, and ASSAY tables. Use the output as the starting point for any analysis that needs sample, subject, clinical, study design, and assay metadata in one place.
 
**Notebook:** [`Assembling_CRN_Metadata.ipynb`](Assembling_CRN_Metadata.ipynb)
**Built in:** [GP2 × ASAP CRN Verily Workbench workspace](https://workbench.verily.com/workspaces/gp2)
 
> ⚠️ **Built for the PMDBS sc/snRNA-seq collection.** This notebook was developed and tested on the `pmdbs-sc-rnaseq` datasets. Other dataset types may have different tables or column names, so you may need to edit it. The most likely places to change are the table list (Sections 2 and 5), the merge keys (Section 4), and `MISSING_LABELS` (Section 3). A cohort without CLINPATH, such as mouse data, can drop that table from the load and merge cells. Check the merge printout in Section 5 and the summary in Section 7 to confirm the results make sense for your data.
 
## What you'll learn
- How CRN Cloud metadata tables relate to each other: sample → subject → clinical data, sample → design group, and sample → assay
- How to check that each table has one row per key before merging
- How to merge tables so no samples are added or lost
- How to handle columns that appear in more than one table
 
## Before you begin
- **Workbench access:** a Verily Workbench account with a billing pod. See the [Getting Started guide](https://asap-crn.github.io/asap-crn-learning-lab/getting-started/).
- **Workspace:** duplicate the [GP2 × ASAP CRN workspace](https://workbench.verily.com/workspaces/gp2), or use any workspace with a CRN Cloud cohort mounted as a resource.
- **Data:** a cohort with SAMPLE, SUBJECT, CLINPATH, CONDITION, and ASSAY tables in its `metadata/` folder. Tested on the PMDBS sc/snRNA-seq collection; see the note at the top for other dataset types.
- **App:** the default JupyterLab app. The notebook only needs pandas, which is preinstalled.
 
## How to run
1. Open `Assembling_CRN_Metadata.ipynb` in a JupyterLab app.
2. Edit the **parameters block** in Section 1 for your cohort:
   ```python
   COLLECTION = "01_PMDBS"                 # resource folder in the workspace
   DATA_TYPE  = "sc-rnaseq"
   DATASET    = "pmdbs-sc-rnaseq-v4"
   COHORT     = "cohort-pmdbs-sc-rnaseq"
   RELEASE    = "v6.0.0"                   # CRN Cloud release, for your records
   ```
3. Select **Run > Run All Cells**.
4. Check the merge printout in Section 5. If a table fails the one-row-per-key check, the notebook stops and shows the duplicated rows; report them to the data team rather than editing them in code.
 
## Notebook sections
| Section | What it does |
|---|---|
| 1. Setup | Sets the cohort and paths |
| 2. Load Metadata Tables | Loads SAMPLE, SUBJECT, CLINPATH, CONDITION, and ASSAY |
| 3. Helper Functions | Standardizes missing values, checks for duplicate keys, and merges tables |
| 4. Merge Keys | Sets the ID columns each table joins on |
| 5. Check and Merge | Confirms each table has one row per key, then merges each one onto SAMPLE |
| 6. Final Cleanup | Drops columns that are empty for every sample |
| 7. Save Outputs and Summary | Checks the final table and saves the outputs |
| 8. Summary and Next Steps | What to do with the outputs |
 
## Outputs
Saved to `ws_files/crn_metadata/<cohort>/`:
 
| File | Description |
|---|---|
| `<cohort>_cleanedmetadata.csv` | One row per sample per dataset |
| `merge_report.csv` | For each table: the keys used, columns added, gaps filled in SAMPLE, and samples with no match |
 
`ws_files` is shared across apps and users in the workspace, so outputs persist between sessions.
 
## Key decisions
- **Unique key:** a sample can appear in more than one dataset, so rows are unique on `ASAP_dataset_id` + `ASAP_sample_id`. Join to other data on both IDs, and count people with `ASAP_subject_id`.
- **One row per key:** every table must have one row per merge key. If one doesn't, the notebook stops and shows the duplicates instead of choosing between records.
- **SUBJECT and CLINPATH** join on the subject within its dataset, so a person submitted under two datasets gets each dataset's own record.
- **CONDITION** joins on `intervention_id`, the contributor's design group. `condition_id` isn't used as a key, because several design groups can share one value.
- **ASSAY** joins on whichever team, dataset, and sample ID columns it shares with SAMPLE, because assays may be described per dataset or per sample.
- **Shared columns:** when a column appears in more than one table (for example `intervention_name` in SAMPLE and CONDITION), SAMPLE's value is kept and its gaps are filled from the other table. The notebook stops if the two tables give different values.
- **Missing values:** blank strings and labels like `NA`, `NULL`, `Unknown`, and `Not Reported` become empty values before merging. To keep `Unknown` as a real answer, remove it from `MISSING_LABELS` in Section 3.
 
## Data use
Outputs contain subject-level clinical data. Keep them in your workspace and clear notebook outputs before committing to GitHub.
 
## Tested with
CRN Cloud v6.0.0, dataset `pmdbs-sc-rnaseq-v4`, cohort `cohort-pmdbs-sc-rnaseq`. See [RELEASE_COMPATIBILITY.md](../../RELEASE_COMPATIBILITY.md).
 
## Used by
- [GP2_CRN_Interoperability](../GP2_CRN_Interoperability/): links these samples to GP2 participants and their genetic data
 
## Contact
Questions about CRN Cloud data: [cloud@parkinsonsroadmap.org](mailto:cloud@parkinsonsroadmap.org)
 