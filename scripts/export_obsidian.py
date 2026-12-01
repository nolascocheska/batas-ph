#!/usr/bin/env python3
"""
Export the skill's guides and constitutions as an Obsidian-ready folder of linked notes.

    python3 scripts/export_obsidian.py                 # -> dist/Batas PH/  and  dist/batas-ph-obsidian.zip
    python3 scripts/export_obsidian.py --out ~/MyVault # write the "Batas PH" folder straight into a vault

What it does: copies references/*.md, data/constitutions/*.md, SKILL.md, README.md and
COVERAGE.md into a "Batas PH" folder with readable note names, adds YAML front matter (tags,
source, date), turns file mentions like `references/labor-law.md` into [[wikilinks]] so
Obsidian's graph and backlinks work, and writes a "Batas PH - Start Here" hub note.
The large TSV indexes and the scripts are not included (they are not notes); they stay on
GitHub. Standard library only.
"""
import argparse
import datetime
import os
import re
import shutil
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = "https://github.com/nolascocheska/batas-ph"
AUTHOR = "@nolascocheska"
AUTHOR_URL = "https://github.com/nolascocheska"
SMALL = {"of", "and", "the", "in", "on", "for", "to", "a"}
SPECIAL = {"ph": "PH", "sc": "SC", "ra": "RA", "concon": "ConCon", "concom": "ConCom"}

TITLES = {
    "constitutional-administrative-law": "Constitutional and Administrative Law",
    "elections-local-government": "Elections and Local Government",
    "unconstitutional-and-gaps": "Unconstitutional Laws and Legal Gaps",
    "civil-family-law": "Civil and Family Law",
    "corporate-commercial-law": "Corporate and Commercial Law",
    "technology-privacy-law": "Technology and Privacy Law",
    "environment-land-resources": "Environment, Land and Resources",
    "human-rights-social-legislation": "Human Rights and Social Legislation",
    "immigration-citizenship-family-status": "Immigration, Citizenship and Family Status",
    "sources-and-research": "Sources and Research Methods",
    "citation": "Citing Philippine Law",
    "filipino-legal-language": "Filipino Legal Language",
    "1897-biak-na-bato-constitution": "1897 Biak-na-Bato Constitution",
    "1934-tydings-mcduffie-act": "1934 Tydings-McDuffie Act",
    "1987-constitution-english": "1987 Constitution (English)",
    "1987-konstitusyon-filipino": "1987 Konstitusyon (Filipino)",
    "1973-constitution-as-amended": "1973 Constitution (as amended)",
    "1973-constitution": "1973 Constitution (original)",
    "1902-philippine-organic-act": "1902 Philippine Organic Act",
    "1916-jones-law": "1916 Jones Law",
}

GUIDE_GROUPS = [
    ("Start with the system", ["legal-system", "legislative-process", "recent-developments", "sources-and-research"]),
    ("Constitutional and public law", ["constitutional-administrative-law", "elections-local-government",
                                       "unconstitutional-and-gaps", "international-law"]),
    ("Practice areas", ["criminal-law", "civil-family-law", "labor-law", "tax-law", "corporate-commercial-law",
                        "technology-privacy-law", "environment-land-resources", "human-rights-social-legislation",
                        "immigration-citizenship-family-status"]),
    ("Courts and cases", ["rules-of-court", "landmark-cases"]),
    ("Writing and language", ["citation", "filipino-legal-language", "drafting-templates"]),
]


def pretty(slug):
    if slug in TITLES:
        return TITLES[slug]
    words = slug.replace("_", "-").split("-")
    out = []
    for i, w in enumerate(words):
        lw = w.lower()
        if lw in SPECIAL:
            out.append(SPECIAL[lw])
        elif i and lw in SMALL:
            out.append(lw)
        else:
            out.append(w[:1].upper() + w[1:])
    return " ".join(out)


def const_name(fn):
    stem = fn[:-3]
    if stem in TITLES:
        return TITLES[stem]
    m = re.match(r"(\d{4})-(.*)", stem)
    return f"{m.group(1)} {pretty(m.group(2))}" if m else pretty(stem)


def front(tags, title, source):
    today = datetime.date.today().isoformat()
    t = ", ".join(tags)
    return (f"---\ntitle: \"{title}\"\ntags: [{t}]\nsource: {source}\nauthor: \"{AUTHOR}\"\n"
            f"exported: {today}\n---\n\n")


def link_rewriter(names):
    """names: {filename.md -> Note Name}. Rewrites `path/file.md` mentions to [[Note Name]]."""
    def rep(m):
        fn = os.path.basename(m.group(1))
        return f"[[{names[fn]}]]" if fn in names else m.group(0)
    rx = re.compile(r"`?((?:references/|data/constitutions/)?[a-z0-9-]+\.md)`?(?![\w/])")
    return lambda text: rx.sub(rep, text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(ROOT, "dist"), help="folder to create 'Batas PH' in")
    ap.add_argument("--no-zip", action="store_true")
    a = ap.parse_args()
    out_root = os.path.expanduser(a.out)
    vault = os.path.join(out_root, "Batas PH")
    if os.path.exists(vault):
        shutil.rmtree(vault)
    for sub in ("Guides", "Constitutions", "About"):
        os.makedirs(os.path.join(vault, sub), exist_ok=True)

    refs = sorted(f for f in os.listdir(os.path.join(ROOT, "references")) if f.endswith(".md"))
    consts = sorted(f for f in os.listdir(os.path.join(ROOT, "data", "constitutions")) if f.endswith(".md"))
    names = {f: pretty(f[:-3]) for f in refs}
    names.update({f: const_name(f) for f in consts})
    names.update({"SKILL.md": "How the Batas PH Skill Works", "README.md": "About Batas PH",
                  "COVERAGE.md": "Coverage and Known Gaps"})
    rewrite = link_rewriter(names)

    def write(src, dest_dir, name, tags, source):
        text = open(src, encoding="utf-8").read()
        if text.startswith("---\n"):  # drop the skill's own front matter (SKILL.md)
            text = text.split("\n---\n", 1)[1].lstrip()
        body = rewrite(text)
        with open(os.path.join(vault, dest_dir, name + ".md"), "w", encoding="utf-8") as f:
            f.write(front(tags, name, source) + body)

    for f in refs:
        write(os.path.join(ROOT, "references", f), "Guides", names[f],
              ["batas-ph", "philippine-law", "guide"], f"{REPO}/blob/main/references/{f}")
    for f in consts:
        write(os.path.join(ROOT, "data", "constitutions", f), "Constitutions", names[f],
              ["batas-ph", "philippine-law", "constitution"], f"{REPO}/blob/main/data/constitutions/{f}")
    for f in ("SKILL.md", "README.md", "COVERAGE.md"):
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            write(p, "About", names[f], ["batas-ph", "about"], f"{REPO}/blob/main/{f}")

    # Hub note
    lines = [front(["batas-ph", "philippine-law", "moc"], "Batas PH - Start Here", REPO),
             "# Batas PH: Philippine Law Notes", "",
             f"*Created by [{AUTHOR}]({AUTHOR_URL}).*", "",
             "*Batas* means law. These notes are the human-readable side of the **Batas PH** AI skill: expert "
             "guides to Philippine law, the full texts of every Philippine constitution and founding charter, and "
             "the research method the AI follows. The searchable indexes of 138,000+ laws, issuances, agency rules and decisions, "
             f"and the tools that fetch full official texts, live on GitHub: {REPO}", "",
             "> Not legal advice. Each note states its \"as of\" date. Items marked `[verify]` need checking. "
             "See [[Coverage and Known Gaps]].",
             f"> Found a mistake? Report it so it can be corrected: {REPO}/issues/new/choose", ""]
    for title, slugs in GUIDE_GROUPS:
        lines.append(f"## {title}")
        for s in slugs:
            fn = s + ".md"
            if fn in names:
                lines.append(f"- [[{names[fn]}]]")
        lines.append("")
    leftover = [f for f in refs if f[:-3] not in {s for _, g in GUIDE_GROUPS for s in g}]
    if leftover:
        lines.append("## More guides")
        lines += [f"- [[{names[f]}]]" for f in leftover] + [""]
    lines.append("## Constitutions and founding charters (chronological)")
    lines += [f"- [[{names[f]}]]" for f in consts] + [""]
    lines += ["## About", "- [[How the Batas PH Skill Works]]: the AI's research playbook",
              "- [[About Batas PH]]: installing the skill", "- [[Coverage and Known Gaps]]",
              f"- Created by [{AUTHOR}]({AUTHOR_URL}) · {REPO}",
              f"- Report an error or contribute: {REPO}/issues/new/choose", ""]
    with open(os.path.join(vault, "Batas PH - Start Here.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    n = sum(len(fs) for _, _, fs in os.walk(vault))
    print(f"wrote {n} notes to {vault}")
    if not a.no_zip:
        zpath = os.path.join(out_root, "batas-ph-obsidian.zip")
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for d, _, fs in os.walk(vault):
                for fn in fs:
                    full = os.path.join(d, fn)
                    z.write(full, os.path.relpath(full, out_root))
        print(f"zipped to {zpath} ({os.path.getsize(zpath) // 1024} KB)")


if __name__ == "__main__":
    main()
