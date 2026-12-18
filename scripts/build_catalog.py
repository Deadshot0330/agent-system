#!/usr/bin/env python3
"""Clean-room catalog builder: CATALOG.json + README table + dashboard snapshot (metadata only)."""
import argparse, hashlib, json, re, sys
from datetime import datetime, timezone; from pathlib import Path
REPO = Path(__file__).resolve().parent.parent
FIELDS = ("name", "title", "description", "category", "include_in_prompt")
CATEGORIES = [("work-and-knowledge", "Work and knowledge", "Work & Knowledge", "Core workflows for delegation, parallel subagents, reviews, workspace organization, auditing, and desktop control."),
              ("creation", "Creation", "Creation", "Workflows for building lean web interfaces and keeping shareable outputs synced to one verified version."),
              ("shopping", "Shopping", "Shopping", "Personal market-budgeting workflow for pricing buy lists against verified holdings.")]
TEMPLATE_ONLY = {"desktop_pc_control", "live_market_budgeting", "shareable_skill_packaging"}
INSTALL_PKG = {"swarm": "install/swarm-install.md", "gemini_delegation": "install/gemini-delegation-install.md", "automation_guard": "install/automation-guard-install.md", "memory_rules_audit": "install/memory-rules-audit-install.md"}
LEAKS = [r"[\w.+-]+@gmail\.com", r"C:\\Users\\", r"/Users/", r"/home/[a-z][\w-]*",
         r"(?i)(api[_-]?key|token|secret)\s*[:=]\s*['\"][^'\"]{8,}"]
COORD = re.compile(r"\[\s*-?\d{3,4}\s*,\s*-?\d{3,4}\s*,\s*\d{3,4}\s*,\s*\d{3,4}\s*\]")
def parse_yaml(path):
    data = {}
    for line in path.read_text(errors="ignore").splitlines():
        if line and not line[0].isspace() and ":" in line:
            k, v = line.split(":", 1)
            if k.strip() in FIELDS:
                data[k.strip()] = v.strip().strip("'\"")
    return data
def scan(skills_dir=None):
    skills, errors = [], []
    root = Path(skills_dir).expanduser() if skills_dir else REPO / "skills"
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        meta = parse_yaml(d / "skill.yaml") if (d / "skill.yaml").exists() else {}; body_path = d / "SKILL.md"
        if not body_path.exists():
            errors.append(f"{d.name}: missing SKILL.md"); continue
        body = body_path.read_text(errors="ignore"); lines = body.count("\n") + (1 if body and not body.endswith("\n") else 0)
        always = str(meta.get("include_in_prompt", "")).lower() == "true"; flags = []
        for f in ("title", "description", "category", "include_in_prompt"):
            if not meta.get(f):
                flags.append("missing_field"); errors.append(f"{d.name}: missing {f}")
        fm = re.match(r"---\nname:\s*(.+)\ndescription:\s*\"?(.+?)\"?\n---", body)
        if fm and (fm.group(1).strip() != d.name or fm.group(2).strip() != meta.get("description", "")):
            flags.append("frontmatter_mismatch"); errors.append(f"{d.name}: frontmatter parity mismatch")
        if len(meta.get("description", "")) > 160:
            flags.append("long_description")
        if always and lines > 100:
            flags.append("always_on_outlier")
        if lines > 120:
            flags.append("size_outlier")
        slug = meta.get("name") or d.name; pkg = INSTALL_PKG.get(slug)
        if pkg and not (REPO / pkg).exists():
            errors.append(f"{slug}: install package missing {pkg}")
        mtime = max(p.stat().st_mtime for p in (body_path, d / "skill.yaml") if p.exists()); skills.append({
            "slug": slug, "title": meta.get("title", ""), "category": meta.get("category", ""),
            "tier": "template-only" if slug in TEMPLATE_ONLY else "adapt-only",
            "include_in_prompt": always, "path": f"skills/{d.name}/SKILL.md",
            "install_package": pkg, "has_references": (d / "references").is_dir(),
            "description": meta.get("description", ""), "lines": lines,
            "est_tokens": round(len(body) / 4),
            "listing_est_tokens": round(len(f"{slug} {meta.get('description','')}") / 4) if always else 0,
            "last_modified": datetime.fromtimestamp(mtime, timezone.utc).isoformat(),
            "flags": sorted(set(flags)),
        })
    return skills, errors
def leak_scan(texts):
    hits = []
    for label, text in texts.items():
        for pat in LEAKS:
            if re.search(pat, text):
                hits.append(f"{label}: leak pattern {pat}")
    for p in sorted(REPO.rglob("*")):
        if not p.is_file() or p.suffix not in (".md", ".yaml", ".json", ".py", ".sh") or "__pycache__" in str(p) or p.name == "build_catalog.py":
            continue
        text = p.read_text(errors="ignore")
        for pat in LEAKS:
            if re.search(pat, text):
                hits.append(f"{p.relative_to(REPO)}: leak pattern {pat}")
        if COORD.search(text):
            hits.append(f"{p.relative_to(REPO)}: monitor coordinates")
        if "skill_improvement:" in text:
            hits.append(f"{p.relative_to(REPO)}: skill_improvement block")
    return hits
def catalog(skills):
    on = [s for s in skills if s["include_in_prompt"]]
    return {
        "schema_version": 1,
        "repository": "https://github.com/Deadshot0330/agent-system",
        "categories": [{"id": c[0], "title": c[2], "summary": c[3]} for c in CATEGORIES],
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {"total": len(skills), "always_on": len(on),
                    "on_demand": len(skills) - len(on),
                    "always_on_lines": sum(s["lines"] for s in on),
                    "always_on_listing_est_tokens": sum(s["listing_est_tokens"] for s in on),
                    "always_on_body_est_tokens": sum(s["est_tokens"] for s in on),
                    "warning_count": sum(len(s["flags"]) for s in skills)},
        "tiers": {"install-ready": "install/ packages, install as directed preserving local deviations",
                  "adapt-only": "skills/ general, adapt to your setup, never blind-copy",
                  "template-only": "author-specific skills, mine patterns only"},
        "skills": skills,
    }
def readme_table(skills):
    out = []
    for _id, key, title, summary in CATEGORIES:
        group = sorted((s for s in skills if s["category"] == key), key=lambda s: s["slug"])
        if not group: continue
        out += [f"### {title}", "", f"_{summary}_", "", "| Skill | When to use | Tier / Install |", "|---|---|---|"]
        for s in group:
            tier = f"[Install package]({s['install_package']})" if s["install_package"] else ("Template-only" if s["tier"] == "template-only" else "Adapt-only")
            out.append(f"| [`{s['slug']}`](skills/{s['slug']}/SKILL.md) | {s['description']} | {tier} |")
        out.append("")
    return chr(10).join(out).rstrip()
def snapshot(skills, cat):
    dash = [dict(s, flags=[f for f in s["flags"] if f != "long_description"]) for s in skills]
    summary = dict(cat["summary"], warning_count=sum(len(s["flags"]) for s in dash))
    return {"generated_at": cat["generated_at"], "summary": summary,
            "skills": [{"slug": s["slug"], "title": s["title"], "description": s["description"],
                        "category": s["category"], "include_in_prompt": s["include_in_prompt"],
                        "line_count": s["lines"], "body_est_tokens": s["est_tokens"],
                        "listing_est_tokens": s["listing_est_tokens"],
                        "last_modified": s["last_modified"], "flags": s["flags"],
                        "published": (REPO / "skills" / s["slug"]).is_dir()} for s in dash]}
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshot-out", help="also write dashboard snapshot JSON here"); ap.add_argument("--skills-dir", help="scan this skills dir instead of repo skills/"); ap.add_argument("--check", action="store_true", help="validate only, write nothing")
    args = ap.parse_args()
    skills, errors = scan(args.skills_dir)
    cat = catalog(skills)
    cat_text = json.dumps(cat, indent=2) + "\n"
    readme_path = REPO / "README.md"
    readme = readme_path.read_text()
    if "<!-- CATALOG:START -->" not in readme or "<!-- CATALOG:END -->" not in readme:
        errors.append("README.md: CATALOG markers missing"); new_readme = readme
    else:
        new_readme = re.sub(r"<!-- CATALOG:START -->.*?<!-- CATALOG:END -->",
                            "<!-- CATALOG:START -->\n" + readme_table(skills) +
                            "\n<!-- CATALOG:END -->", readme, flags=re.S)
    errors += leak_scan({"CATALOG.json": cat_text, "README.md": new_readme})
    for inst, slug in [("install/swarm-install.md", "swarm"), ("install/gemini-delegation-install.md", "gemini_delegation"), ("install/automation-guard-install.md", "automation_guard"), ("install/memory-rules-audit-install.md", "memory_rules_audit")]:
        f = REPO / inst
        if f.exists() and not args.skills_dir:
            m = re.search(r"Source-SHA: ([0-9a-f]{12})", f.read_text())
            cur = hashlib.sha256((REPO / "skills" / slug / "SKILL.md").read_bytes()).hexdigest()[:12]
            if not m or m.group(1) != cur:
                errors.append(f"{inst}: stale vs skills/{slug} (regenerate install package)")
    if errors:
        print("VALIDATION FAILED:"); [print(" -", e) for e in errors]; return 1
    if args.check or args.skills_dir:  # snapshot-only: never rewrite repo catalog/README from an external skills dir
        if args.snapshot_out and not args.check:
            out = Path(args.snapshot_out).expanduser(); out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps(snapshot(skills, cat), indent=2) + chr(10))
        print(f"{'CHECK' if args.check else 'SNAPSHOT'} OK {len(skills)} skills, 0 leak hits"); return 0
    (REPO / "CATALOG.json").write_text(cat_text)
    readme_path.write_text(new_readme)
    sample = REPO / "dashboard" / "sample_snapshot.json"
    if sample.parent.is_dir():
        sample.write_text(json.dumps(snapshot(skills, cat), indent=2) + "\n")
    if args.snapshot_out:
        out = Path(args.snapshot_out).expanduser(); out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(snapshot(skills, cat), indent=2) + "\n")
    print(json.dumps(cat["summary"], indent=2))
    print(f"OK {len(skills)} skills, 0 leak hits")
    return 0
if __name__ == "__main__":
    sys.exit(main())
