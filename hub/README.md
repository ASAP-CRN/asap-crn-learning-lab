# Maintaining the learning hub

| To change... | Edit |
| --- | --- |
| Analyses in the finder | `hub/analyses.yml` |
| Extra search words for a finder card (synonyms, regions, cell types) | `keywords:` on its entry in `hub/analyses.yml` |
| Community gallery | `hub/community.yml` |
| Training videos | `hub/videos.yml` |
| Glossary and its pop-ups | `docs/glossary.md` (the terms that get pop-ups are listed in `hooks/hub.py`) |
| Troubleshooting entries | `docs/troubleshooting.md`: copy a `??? question` block. The search picks it up automatically |
| Platform marker on each guide | `WORKS_IN` in `hooks/hub.py` |
| Release shown on the single-cell RNA-seq guides | `extra:` in `mkdocs.yml` |
| Pipeline versions for other data types | `docs/pipeline/by-data-type.md` |
| "Single-cell RNA-seq" label on advice | Write `[only:sc]` in any page |
| Rosetta Stone pages | Run `python scripts/build_rosetta_stone.py --github`. Don't edit them by hand |
| The contribution form | `.github/ISSUE_TEMPLATE/contribute-analysis.yml` |
| Releases each notebook was tested with | `hub/releases.yml` and `RELEASE_COMPATIBILITY.md` |

## Preview your changes

```bash
pip install -r requirements-docs.txt
mkdocs serve
```

`mkdocs build --strict` runs when changes reach `main`. It stops if a page link is broken, or if a finder or gallery entry points to a file that doesn't exist.

## Adding a contributed analysis

1. Open the submission under Issues (label `contribution`).
2. Check that notebook outputs are cleared and that there is no participant-level data.
3. Add an entry to `hub/community.yml`. If it answers a question in the finder, add its link in `hub/analyses.yml` too.
4. Close the issue with a link to the gallery.

## For each CRN release

1. If the single-cell RNA-seq data changed, review its guides, then update `single_cell_release` and `single_cell_pipeline` in `mkdocs.yml`.
2. Update the versions for other data types in `docs/pipeline/by-data-type.md`.
3. Rebuild the Rosetta Stone pages.
4. Rerun the notebooks and update `tested` in `hub/analyses.yml`.
5. Record the release in `hub/releases.yml` and `RELEASE_COMPATIBILITY.md`, and add a section to `changelog.md`.
