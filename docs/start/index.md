# Your first notebook

Follow these eight steps in order to go from no access to a running notebook. The longest wait is the access review, which usually takes about 5 business days.

<p class="hub-progress" data-hub-progress><span></span></p>

<ol class="hub-steps" data-hub-steps markdown>

<li markdown="block">

### Browse what's available

[in:explorer]

Look through the [CRN Cloud Explorer](https://cloud.parkinsonsroadmap.org/collections). You don't need an account to read dataset descriptions, and knowing which collection you want makes your application stronger.
</li>

<li markdown="block">

### Apply for access

[in:explorer]

Apply from any collection page, with a **Google-enabled email address**. Each person needs their own application, but one approval covers all CRN Cloud data.

[How to apply, and how to write your intended use](../getting-started/requesting-data-access.md)
</li>

<li markdown="block">

### Get a billing pod

[in:workbench]

Workbench needs a billing pod (also called a spend profile) before you can create a workspace or run an app. Email <workbench-support@verily.com> to set one up.

[Who needs what](../workbench/index.md#establishing-a-spend-profile)
</li>

<li markdown="block">

### Make your own workspace

[in:workbench]

Open the [Start Here workspace](https://workbench.verily.com/workspaces/asap-crn-reference-workspace), choose the workspace you want, and select **⋮ > Duplicate**. It takes about 2 minutes.

[Step-by-step with screenshots](../workbench/index.md#establishing-your-personal-workspace)
</li>

<li markdown="block">

### Link the Learning Lab notebooks

[in:workbench] [in:github]

In the **Apps** tab, add the repository `https://github.com/ASAP-CRN/asap-crn-learning-lab`. **Do this before you create an app,** because repositories are only copied into apps created afterwards.

[Connect a repository](../workbench/github.md)
</li>

<li markdown="block">

### Create an app

[in:workbench]

In the **Apps** tab, select **New app instance** and choose **JupyterLab**. Start with the `n1-standard-4` machine. Workshop notebook 02 needs a bigger one, with at least 32 GB of memory.

[Create and manage apps](../workbench/apps.md)
</li>

<li markdown="block">

### Run the first notebook

[in:workbench]

In JupyterLab, open `repos/asap-crn-learning-lab/tutorials/Workshops/00_pilot_workshop_series/01_getting_started.ipynb` and run the cells from top to bottom. You'll load the human brain cohort and look at its cells and metadata.

Prefer R? Use [the R sample notebook](https://github.com/ASAP-CRN/asap-crn-learning-lab/blob/main/tutorials/Sample_Notebooks/R_Explore_ASAP_CRN_Data.ipynb) instead.
</li>

<li markdown="block">

### Stop your app

[in:workbench]

Go back to the **Apps** tab and stop the app. It keeps costing money until you do. Files in `ws_files` stay in your workspace.
</li>

</ol>

## Where to go next

- **Keep learning:** continue with [workshop notebooks 02 and 03](../tutorials/index.md#pilot-workshop-series).
- **Start your own question:** use the [analysis finder](../analyze/index.md).
- **Something went wrong:** see [Troubleshooting](../troubleshooting.md).
