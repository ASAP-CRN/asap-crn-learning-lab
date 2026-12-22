# Which metadata column?

Find the column for your task, and what to watch for. Sections and rows marked [only:sc] use columns from its output files. Other data types may lack them or use them differently. The rest use the shared metadata tables, and were checked on human brain (PMDBS) data.

The [CRN Cloud Data Dictionary](https://storage.googleapis.com/asap-public-assets/wayfinding/ASAP-CRN-Cloud-Data-Dictionary.pdf) defines every field.

## Identify people, samples, and cells

| To... | Use | Watch for |
| --- | --- | --- |
| Count people | `ASAP_subject_id` | One person can have several samples, and can appear in more than one dataset. Don't count rows |
| Identify a sample | `ASAP_dataset_id` **and** `ASAP_sample_id` | The same sample can appear in more than one dataset |
| Match cells to sample metadata [only:sc] | `sample` in the cell data | It's the sample ID and replicate joined: `ASAP_sample_id + "_" + replicate` |
| Link to GP2 | `GP2_id` | Some IDs have a sample suffix such as `_s1`. The [GP2 tutorial](../tutorials/index.md#gp2-crn-interoperability) cleans them |

## Compare groups

| To... | Use | Watch for |
| --- | --- | --- |
| Compare cases and controls | `condition_id` | The harmonized label. Check its values before you group |
| Use GP2's harmonized label | `gp2_phenotype` | The workshop keeps only `PD` and `Control` to leave out unclear cases |
| See the detailed diagnosis | `primary_diagnosis` | The contributing team's own wording, so the same diagnosis can be written in different ways |
| Adjust for sex, ethnicity, or brain bank | `sex`, `race`, `ethnicity`, `biobank_name` | From the SUBJECT table. Not every cohort has every column |

!!! tip "Check your design first"
    Cross-tabulate condition against dataset and brain region before you test anything. If most cases come from one dataset, a "disease" effect could be a dataset effect.

## Choose a brain region

| To... | Use | Watch for |
| --- | --- | --- |
| Filter by region in the metadata tables | `region_level_1`, `region_level_2`, `region_level_3` | Values look like `Substantia nigra (SN, UBERON:0002038)`, so an exact match on the name returns nothing |
| Filter by region in the cell data [only:sc] | `brain_region_level_1`, `brain_region_level_2`, `brain_region_level_3` | New in single-cell pipeline v5.0.0. Short forms only, and `NA` when not provided |

To split the metadata values into name, short form, and ontology ID:

```python
df[["name", "abbrev", "ontology_id"]] = (
    df["region_level_2"].str.extract(r"^(.*?) \((.*?), (.*?)\)$")
)
```

## Choose a cell label

[only:sc]

| To... | Use | Watch for |
| --- | --- | --- |
| Use only confident labels | `cell_type` | Low-confidence cells are `Unknown` |
| Have a label for every cell | `C_scANVI` | Predicted by a model, so check it against `cell_type` |
| Set your own confidence cutoff | `phenotype` with `rho` and `prob` | The label before the cutoff. The pipeline uses 0.5 for both scores |
| Remove reference cells | `is_spike_in` | Human data only. Keep cells where it's `False` |

!!! warning "Labels changed in single-cell pipeline v5.0.0"
    Human data now uses a whole-brain reference. `GABAergic` and `Glutamatergic` are replaced by more detailed names, so code that filters on the old labels will find nothing. See [what changed](../pipeline/index.md#what-changed-since-pipeline-v400).

## Correct for batch

[only:sc]

Use `batch_id`, which combines the team, dataset, and batch. It's what the pipeline uses for integration. The plain `batch` column can repeat between datasets.

## Merging metadata tables

Each metadata table should have one row per key: SUBJECT and CLINPATH per subject within a dataset, and SAMPLE, CONDITION, and ASSAY per sample. The [Metadata Assembly tutorial](../tutorials/index.md#metadata-assembly) checks this before it merges, and stops to show the rows if a table has duplicates. Report those to cloud@parkinsonsroadmap.org rather than choosing between records in code.
