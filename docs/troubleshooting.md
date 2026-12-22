# Troubleshooting

Search for what you're seeing, or browse by stage.

<form class="hub-filters" data-hub-trouble onsubmit="return false"><label class="hub-grow">Search problems<input type="search" name="q" placeholder="e.g. billing, kernel, gene missing"></label><p class="hub-count" aria-live="polite"></p></form>

## Access and sign-in

[in:explorer] [in:workbench]

??? question "I can't sign in or apply with my work email"
    You need a Google-enabled email address. If yours isn't, follow the **Learn How** link on the sign-in screen to enable it.

??? question "I applied, but I haven't heard back"
    Reviews usually take about 5 business days, and the decision comes by email. Check your spam folder, then write to <cloud@parkinsonsroadmap.org>.

??? question "My colleague has access, but I don't"
    Access is approved per person. [Submit your own application](getting-started/requesting-data-access.md), even if you work on the same project.

??? question "My application wasn't approved"
    The email explains why. Most often, the intended use needs more detail: name the collections you need and how you'll analyze them. See [how to write a strong statement](getting-started/requesting-data-access.md#writing-a-strong-intended-use-statement).

??? question "I'm approved, but I can't open data in Workbench"
    1. Check that you're signed in to Workbench with the **same email address you applied with**.
    2. Work in a copy of a workspace from the [Start Here workspace](https://workbench.verily.com/workspaces/asap-crn-reference-workspace), which is already connected to the data.
    3. If the `workspace` folder is missing or empty in your app, run `wb resource mount` in a terminal.

    Still blocked? Email <cloud@parkinsonsroadmap.org> with your account email and the dataset name.

## Billing and cost

[in:workbench]

??? question "I can't duplicate a workspace or create an app"
    You probably don't have a billing pod yet. Email <workbench-support@verily.com> to have a spend profile set up. See [who needs what](workbench/index.md#establishing-a-spend-profile).

??? question "I'm being charged when I'm not working"
    Apps cost money until you stop them, even with the browser closed. Stop yours in the **Apps** tab, and set **Autostop** when you create one. Some storage costs continue while an app is stopped.

??? question "Raw files give a 'requester pays' or 'no user project' error"
    Raw FASTQ buckets charge the person reading them. Add your own billing project to the command:

    ```bash
    gcloud storage ls --billing-project=YOUR_PROJECT gs://BUCKET_NAME
    ```

    See [Raw data](pipeline/outputs.md#raw-data) for the full guide. Curated data doesn't need this.

## Workbench, apps, and GitHub

[in:workbench] [in:github]

??? question "My app opens to a blank page or an error"
    It may still be starting. Close the window, wait 1–2 minutes, and launch it again. If that doesn't work, refresh the Workbench page, then restart the app.

??? question "My app is slow or keeps showing errors"
    1. Save your work.
    2. Restart the kernel with **Kernel > Restart Kernel**.
    3. Reload the browser tab.
    4. Restart the app from the workspace page.

    If it happens when you load data, the app may be out of memory. See the next entry.

??? question "The kernel dies or restarts when I load data"
    The file is larger than the app's memory. Either:

    - **Use a bigger app.** Workshop notebook 02 needs at least 32 GB, and the rare cell type tutorial uses `n1-highmem-16` (104 GB).
    - **Open the file without loading it all:** `sc.read_h5ad(path, backed="r")`.
    - **Use a smaller file,** such as `final_metadata.csv` or one team's dataset.

??? question "I can't find the Learning Lab notebooks in my app"
    Look in `$HOME/repos/`. If the folder isn't there, the app was created before the repository was added. Create a new app, or run this in a terminal:

    ```bash
    git clone https://github.com/ASAP-CRN/asap-crn-learning-lab.git
    ```

??? question "My files are gone"
    Files saved only inside an app are deleted with it. Save to `$HOME/workspace/ws_files/`, which stays in your workspace, or push your code to GitHub.

??? question "My custom app is taking a long time to start"
    Custom apps are built when they launch, so the first start can take 10–30 minutes.

??? question "'The NVIDIA driver on your system is too old'"
    Your PyTorch version expects a newer GPU driver than Workbench has. Use the tutorial's `environment.yml`, which installs a version built for CUDA 12.8.

## Finding and reading data

[in:workbench]

??? question "I don't know which dataset or version to use"
    Start with the [Data guide](data-guide/index.md), then get the path from the [Dataset Finder](rosetta-stone/datasets.md).

??? question "The bucket path shows an older release than the current one"
    That's expected. Files stay under the release that last changed them. The [Dataset Finder](rosetta-stone/datasets.md) shows the current path for each dataset.

??? question "Filtering by brain region returns nothing"
    In the metadata tables, region values include a short form and an ID, such as `Substantia nigra (SN, UBERON:0002038)`. See [how to split them](data-guide/metadata-columns.md#choose-a-brain-region).

??? question "I have more rows after merging metadata"
    Some samples are in more than one dataset, so join on both `ASAP_dataset_id` and `ASAP_sample_id`. If a table still has more than one row per key, the [Metadata Assembly tutorial](tutorials/index.md#metadata-assembly) shows the duplicated rows. Report them to cloud@parkinsonsroadmap.org.

## Single-cell RNA-seq files

[in:workbench] [only:sc]

For other data types, see [what to watch for in each one](pipeline/by-data-type.md).

??? question "My gene is missing"
    `final.h5ad` has only the selected genes, about 3,000. Check for your gene in `merged_cleaned_unfiltered.h5ad`, which has all of them.

??? question "There are unfamiliar donors or batches in the human data"
    These are reference cells from two published studies, added to improve and test cell labels. Batches starting with `kamath_` or `siletti_` are not CRN samples. Keep only cells where `is_spike_in` is `False`.

??? question "Filtering by cell type returns nothing"
    Human cell type names changed in single-cell pipeline v5.0.0. List the current ones with `adata.obs["cell_type"].value_counts()`.

??? question "R can't open an .h5ad file"
    Files from single-cell pipeline v5.0.0 use LZF compression. Python opens them as usual, but R needs the HDF5 LZF filter plugin. You can also re-save the file from Python without compression.

## Who to contact

| About | Contact |
| --- | --- |
| Data access, applications, and the data itself | <cloud@parkinsonsroadmap.org> |
| Workbench, apps, and billing pods | <workbench-support@verily.com> |
| The CRN Cloud website | <support@dnastack.com> |
| GP2 access | <pm@gp2.org> |
| Notebooks and this site | [Open an issue on GitHub](https://github.com/ASAP-CRN/asap-crn-learning-lab/issues) |
