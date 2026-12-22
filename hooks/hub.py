"""MkDocs hook for the Learning Lab hub.

1. Turns hub/analyses.yml into the analysis finder cards.
2. Turns hub/community.yml into the community gallery.
3. Adds pop-up definitions on every page, read from the glossary tables.
4. Fills in [[single_cell_release]] and [[single_cell_pipeline]] from mkdocs.yml.
5. Draws the "How it fits together" workflow, and the marker on each guide that shows which platform it uses.

The build stops with a clear message if an entry is incomplete or points to a file that doesn't exist.
"""
import html
import re
from pathlib import Path

import yaml
from mkdocs.exceptions import PluginError

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/ASAP-CRN/asap-crn-learning-lab"

TOPICS = {
    "orient": "Getting oriented",
    "celltypes": "Cell types and rare populations",
    "disease": "Disease vs. control",
    "spatial": "Spatial transcriptomics",
    "genetics": "Genetics and multi-dataset",
}
LEVELS = ["Beginner", "Intermediate", "Advanced"]
COMPUTE = {"standard": "Standard app", "highmem": "High-memory app", "gpu": "GPU app"}

# Glossary entries that get a pop-up, as {text on the page: name in the glossary}
POPUPS = {
    "AnnData": "AnnData / H5AD", "CellBender": "CellBender", "MapMyCells": "MapMyCells",
    "scVI": "scVI", "scANVI": "scANVI", "Harmony": "Harmony", "UMAP": "UMAP",
    "Leiden": "Leiden clustering", "scib-metrics": "scib-metrics", "PMDBS": "PMDBS",
    "doublet score": "Doublet score", "Doublet score": "Doublet score", "MAD": "MAD",
    "MADs": "MAD", "pseudobulk": "Pseudobulk", "Pseudobulk": "Pseudobulk",
    "billing pod": "Pod / Billing Pod / Spend Profile",
    "spend profile": "Pod / Billing Pod / Spend Profile",
    "spike-in": "Spike-in cells", "Requester Pays": "Requester Pays", "GP2": "GP2",
}

esc = html.escape

# The three platforms, in workflow order. Colors are set in docs/stylesheets/hub.css.
PLATFORMS = {
    "explorer": "CRN Cloud Explorer",
    "workbench": "Verily Workbench",
    "github": "GitHub",
}

# Which platforms each guide uses. The longest matching path wins; an empty list means no marker.
WORKS_IN = {
    "start/": ["explorer", "workbench", "github"],
    "start/videos.md": [],
    "getting-started/index.md": [],  # shows the full workflow instead
    "getting-started/": ["explorer"],
    "workbench/": ["workbench"],
    "workbench/github.md": ["workbench", "github"],
    "data-guide/": ["explorer", "workbench"],
    "data-guide/metadata-columns.md": ["workbench"],
    "rosetta-stone/": ["explorer", "workbench"],
    "analyze/": ["workbench"],
    "tutorials/": ["workbench", "github"],
    "pipeline/": ["workbench"],
    "contribute/": ["github"],
    "github/": ["github"],
}


def _arrow(both=False, width=56):
    back = '<path d="M9 2 2 8l7 6"/>' if both else ""
    return (f'<svg class="hub-arrow" aria-hidden="true" width="{width}" height="16" viewBox="0 0 {width} 16">'
            f'<path d="M2 8h{width - 4}"/><path d="m{width - 9} 2 7 6-7 6"/>{back}</svg>')


def _marker(src):
    match = max((k for k in WORKS_IN if src.startswith(k)), key=len, default=None)
    used = WORKS_IN.get(match, [])
    if not used:
        return ""
    chips = [f'<span class="hub-where__item{" is-used hub-" + k if k in used else ""}">{name}</span>'
             for k, name in PLATFORMS.items()]
    label = " and ".join(PLATFORMS[k] for k in used) if len(used) < 3 else "all three platforms"
    return (f'<div class="hub-where" role="img" aria-label="Where you work for this guide: {label}">'
            f'<span class="hub-where__label">Where you work for this guide:</span>'
            f'{chips[0]}{_arrow(width=24)}{chips[1]}{_arrow(True, 28)}{chips[2]}</div>\n\n')


def _platform(key, role, text, sign_in, cost, url, label):
    return (f'<div class="hub-platform hub-{key}"><h3>{PLATFORMS[key]}</h3><p class="hub-platform__role">{role}</p>'
            f'<p>{text}</p><dl><div><dt>Sign in:</dt> <dd>{sign_in}</dd></div><div><dt>Cost:</dt> <dd>{cost}</dd></div></dl>'
            f'<p class="hub-platform__link"><a href="{url}">{label}</a></p></div>')


def _workflow():
    up = '<svg class="hub-arrow" aria-hidden="true" width="16" height="30" viewBox="0 0 16 30"><path d="M8 28V3"/><path d="m2 10 6-7 6 7"/></svg>'
    return (
        '<div class="hub-workflow"><div class="hub-workflow__data"><div class="hub-workflow__pair">'
        + _platform("explorer", "Browse and apply", "Read about the datasets, then request access.",
                    "a Google-enabled email, only to apply", "none to browse or apply",
                    "https://cloud.parkinsonsroadmap.org/collections", "Open the Explorer")
        + f'<div class="hub-join">{_arrow()}<span>once approved</span></div>'
        + _platform("workbench", "Open and analyze the data", "Run notebooks in your own workspace, next to the data.",
                    "the email you were approved with", "apps are charged to your billing pod",
                    "https://workbench.verily.com/workspaces/asap-crn-reference-workspace", "Open Workbench")
        + f'</div><div class="hub-workflow__up">{up}<span></span>{up}</div>'
        '<div class="hub-cloud"><strong>Google Cloud: where the data lives</strong>'
        "<span>The Explorer describes it and Workbench opens it. You don't need to download it.</span></div></div>"
        + f'<div class="hub-join">{_arrow(True)}<span>notebooks and code</span></div>'
        + _platform("github", "Get and share code", "The Learning Lab notebooks are here. Code only, never data.",
                    "your own GitHub account, only to save or share", "none", REPO, "Open the notebooks")
        + "</div>")


def _load(name):
    return yaml.safe_load((ROOT / "hub" / name).read_text(encoding="utf-8")) or []


def _link(path, where):
    """Link to a repository file, checking that it exists. Full web addresses pass through."""
    if path.startswith("http"):
        return path
    target = ROOT / path
    if not target.exists():
        raise PluginError(f"{where}: '{path}' doesn't exist in the repository.")
    return f"{REPO}/{'tree' if target.is_dir() else 'blob'}/main/{path}"


def _options(pairs):
    return "".join(f'<option value="{esc(k)}">{esc(v)}</option>' for k, v in pairs)


def _finder():
    cards, languages = [], set()
    for a in _load("analyses.yml"):
        where = f"hub/analyses.yml, '{a.get('question', '?')}'"
        for field in ("question", "topic", "summary", "data"):
            if not a.get(field):
                raise PluginError(f"{where}: '{field}' is missing.")
        if a["topic"] not in TOPICS:
            raise PluginError(f"{where}: topic must be one of {', '.join(TOPICS)}.")
        idea = not a.get("notebooks")
        langs = a.get("language", [])
        languages.update(langs)
        if not idea and (a.get("level") not in LEVELS or a.get("compute") not in COMPUTE):
            raise PluginError(f"{where}: check 'level' and 'compute'.")

        facts = [("Data", a["data"])]
        if a.get("file"):
            facts.append(("Open", a["file"]))
        if a.get("before"):
            facts.append(("First", a["before"]))
        if a.get("machine"):
            facts.append(("App", a["machine"]))
        if a.get("tested"):
            facts.append(("Tested", a["tested"]))
        dl = "".join(f"<div><dt>{k}</dt><dd>{esc(v)}</dd></div>" for k, v in facts)

        if idea:
            tags = '<span class="hub-tag hub-tag--idea">No notebook yet</span>'
            actions = '<a class="hub-action" href="../contribute/index.html">Contribute one</a>'
        else:
            tags = "".join(f'<span class="hub-tag">{esc(t)}</span>'
                           for t in [a["level"], *langs, COMPUTE[a["compute"]]])
            actions = "".join(f'<a class="hub-action" href="{_link(n["path"], where)}">{esc(n["label"])}</a>'
                              for n in a["notebooks"])
        note = f'<p class="hub-note">{esc(a["note"])}</p>' if a.get("note") else ""
        # Hidden search words: hub.js matches them, but they aren't shown on the card
        keywords = a.get("keywords") or ""
        if isinstance(keywords, list):
            keywords = ", ".join(keywords)
        kw_attr = f' data-keywords="{esc(str(keywords).lower())}"' if keywords else ""
        cards.append(
            f'<article class="hub-card{" hub-card--idea" if idea else ""}" data-topic="{a["topic"]}" '
            f'data-level="{a.get("level", "")}" data-language="{" ".join(langs)}" '
            f'data-compute="{a.get("compute", "")}" data-idea="{int(idea)}"{kw_attr}>'
            f'<p class="hub-topic">{esc(TOPICS[a["topic"]])}</p><h3>{esc(a["question"])}</h3>'
            f'<p>{esc(a["summary"])}</p><p class="hub-tags">{tags}</p><dl>{dl}</dl>{note}'
            f'<p class="hub-actions">{actions}</p></article>')
    filters = (
        '<form class="hub-filters" data-hub-finder onsubmit="return false">'
        '<label class="hub-grow">Search<input type="search" name="q" placeholder="e.g. dopaminergic, R, Visium"></label>'
        f'<label>Topic<select name="topic"><option value="">All topics</option>{_options(TOPICS.items())}</select></label>'
        f'<label>Level<select name="level"><option value="">Any level</option>{_options((x, x) for x in LEVELS)}</select></label>'
        f'<label>Language<select name="language"><option value="">Any</option>{_options((x, x) for x in sorted(languages))}</select></label>'
        f'<label>App<select name="compute"><option value="">Any</option>{_options(COMPUTE.items())}</select></label>'
        '<label>Show<select name="show"><option value="">Everything</option><option value="ready">With a notebook</option><option value="ideas">Ideas that need one</option></select></label>'
        '<p class="hub-count" aria-live="polite"></p></form>')
    return (filters + '<div class="hub-cards">' + "".join(cards) + "</div>"
            '<p class="hub-empty" hidden>Nothing matches those filters. '
            '<button type="button" data-hub-clear>Clear filters</button></p>')


def _gallery():
    out = []
    for g in _load("community.yml"):
        where = f"hub/community.yml, '{g.get('title', '?')}'"
        for field in ("title", "by", "question", "data", "link"):
            if not g.get(field):
                raise PluginError(f"{where}: '{field}' is missing.")
        out.append(
            f'<article class="hub-card"><h3>{esc(g["title"])}</h3><p>{esc(g["question"])}</p>'
            f'<dl><div><dt>By</dt><dd>{esc(g["by"])}</dd></div><div><dt>Data</dt><dd>{esc(g["data"])}</dd></div></dl>'
            f'<p class="hub-actions"><a class="hub-action" href="{_link(g["link"], where)}">Open the analysis</a></p></article>')
    return '<div class="hub-cards">' + "".join(out) + "</div>"


def _videos(featured=False):
    data = yaml.safe_load((ROOT / "hub" / "videos.yml").read_text(encoding="utf-8"))
    level = "h3" if featured else "h2"
    out = []
    for v in data["videos"]:
        for field in ("id", "title", "about"):
            if not v.get(field):
                raise PluginError(f"hub/videos.yml: '{field}' is missing for {v.get('title') or v.get('id')}.")
        if not re.fullmatch(r"[\w-]{11}", v["id"]):
            raise PluginError(f"hub/videos.yml: '{v['id']}' isn't a YouTube video ID.")
        if featured and not v.get("featured"):
            continue
        url = f"https://www.youtube.com/watch?v={v['id']}"
        title = html.escape(v["title"])
        # A plain link until hub.js turns it into a player, so nothing loads from YouTube before a click
        out.append(
            f'<article class="hub-video"><a class="hub-video__play" href="{url}" data-hub-video="{v["id"]}" data-title="{title}" aria-label="Play: {title}">'
            '<svg aria-hidden="true" viewBox="0 0 48 48" width="56" height="56"><circle cx="24" cy="24" r="23"/><path d="M19 14.5v19l15-9.5z"/></svg></a>'
            f'<{level}>{title}</{level}><p>{html.escape(v["about"])}</p>'
            f'<p class="hub-video__link"><a href="{url}">Watch on YouTube</a></p></article>')
    playlist = f'<p><a class="hub-more" href="https://www.youtube.com/playlist?list={data["playlist"]}">Open the full playlist on YouTube</a></p>'
    return '<div class="hub-videos">' + "".join(out) + "</div>" + ("" if featured else playlist)


def _popups():
    text = (ROOT / "docs" / "glossary.md").read_text(encoding="utf-8")
    terms = {}
    for name, definition in re.findall(r"^\| \*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|$", text, re.M):
        plain = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", definition).replace("*", "").replace("`", "")
        terms[name] = re.sub(r"\s*See (the )?[^.]*\.\s*$", "", plain)
    missing = sorted(set(POPUPS.values()) - set(terms))
    if missing:
        raise PluginError(f"docs/glossary.md: no entry for {', '.join(missing)}. Add it, or remove it from POPUPS in hooks/hub.py.")
    return "\n\n" + "\n".join(f"*[{shown}]: {terms[name]}" for shown, name in POPUPS.items()) + "\n"


def _fill(value, extra):
    """Replace [[single_cell_release]] and [[single_cell_pipeline]], including in menu titles."""
    if isinstance(value, str):
        for key in ("single_cell_release", "single_cell_pipeline"):
            value = value.replace(f"[[{key}]]", extra[key])
        return value
    if isinstance(value, list):
        return [_fill(v, extra) for v in value]
    if isinstance(value, dict):
        return {_fill(k, extra): _fill(v, extra) for k, v in value.items()}
    return value


def on_config(config):
    config["nav"] = _fill(config["nav"], config["extra"])
    return config


def on_page_markdown(markdown, page, config, files):
    markdown = _fill(markdown, config["extra"])
    markdown = markdown.replace("<!-- hub:finder -->", _finder() if "<!-- hub:finder -->" in markdown else "")
    markdown = markdown.replace("<!-- hub:gallery -->", _gallery() if "<!-- hub:gallery -->" in markdown else "")
    markdown = markdown.replace("<!-- hub:workflow -->", _workflow())
    markdown = markdown.replace("<!-- hub:videos -->", _videos() if "<!-- hub:videos -->" in markdown else "")
    markdown = markdown.replace("<!-- hub:videos-featured -->", _videos(True) if "<!-- hub:videos-featured -->" in markdown else "")
    # Short labels: [in:workbench] becomes a colored tag
    markdown = re.sub(r"\[in:(explorer|workbench|github)\]",
                      lambda m: f'<span class="hub-in hub-{m[1]}">{PLATFORMS[m[1]].split()[-1]}</span>', markdown)
    markdown = markdown.replace("[only:sc]", '<span class="hub-only">Single-cell RNA-seq</span>')
    src = page.file.src_uri
    if src != "glossary.md" and src != "index.md" and not src.startswith("rosetta-stone/"):
        markdown += _popups()
    front = _marker(src)
    return front + markdown if front else markdown


def on_serve(server, config, builder):
    server.watch(str(ROOT / "hub"))
    return server
