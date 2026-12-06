#!/usr/bin/env python3
"""
Build the ddd-training-skills Claude Code plugin marketplace from a local clone of
https://github.com/Grinseteddy/SamplesDddMeetAi.

Usage (from the root of this repository):

    git clone --depth 1 https://github.com/Grinseteddy/SamplesDddMeetAi ../SamplesDddMeetAi
    python3 scripts/build_marketplace.py ../SamplesDddMeetAi

What it does:
  * one plugin per book chapter (plugins/<plugin-name>/skills/<skill-name>/...),
  * one plugin for the EXACT Coding skills that the Chapter 15/16 samples keep in
    .claude/skills (identical copies are merged into one),
  * the ready-made ddd-modeling-pipeline plugin (unpacked from plugin/*.zip),
  * .claude-plugin/marketplace.json listing all of them,
  * README.md with install instructions and the skill catalog.

Each skill folder is copied whole (SKILL.md, references/, scripts/, assets/).
The skill folder is named after the `name:` in its frontmatter. When two skills in
the same plugin share a name, the later one gets the suffix from RENAMES below,
both in its folder name and in its frontmatter `name:`.
"""

import hashlib
import json
import pathlib
import re
import shutil
import sys
import zipfile

MARKETPLACE = "ddd-training-skills"
OWNER = {"name": "Annegret Junker", "url": "https://github.com/Grinseteddy"}
SOURCE_URL = "https://github.com/Grinseteddy/SamplesDddMeetAi"
VERSION = "1.0.0"

# plugin name -> (source folder(s) holding Skills/<X>/SKILL.md, description, keywords)
CHAPTER_PLUGINS = [
    ("ddd-ch04-ideation", ["Chapter04/Skills"],
     "Chapter 4, Ideation Process: brainstorm participant, Devil's Advocate, Business Model Canvas and Impact Map critics.",
     ["ideation", "brainstorming", "business-model-canvas", "impact-mapping"]),
    ("ddd-ch05-capability-core-domain", ["Chapter05/Skills"],
     "Chapter 5, Capability Map and Core Domain: capability map, Core Domain Chart and Wardley Map critics, plus a Core Domain Chart renderer.",
     ["capability-map", "core-domain-chart", "wardley-map"]),
    ("ddd-ch06-domain-storytelling", ["Chapter06/Skills"],
     "Chapter 6, Domain Storytelling: seed, critique and interpret domain stories, find bounded contexts in them, and build styled prototypes.",
     ["domain-storytelling", "bounded-context", "prototype"]),
    ("ddd-ch07-visual-glossary", ["Chapter07/Skills"],
     "Chapter 7, Visual Glossary: interpret and update visual glossaries and check them against domain stories and API schemas.",
     ["visual-glossary", "ubiquitous-language", "schema"]),
    ("ddd-ch08-eventstorming", ["Chapter08/Skills"],
     "Chapter 8, EventStorming: seed events, interpret boards, find pivotal events and invariants.",
     ["eventstorming", "domain-events", "invariants"]),
    ("ddd-ch09-event-modeling", ["Chapter09/Skills"],
     "Chapter 9, Event Modeling: author Event Models, derive invariants, screen flows, Arazzo workflows and prototypes.",
     ["event-modeling", "arazzo", "screen-flow", "prototype"]),
    ("ddd-ch10-context-map", ["Chapter10/Skills"],
     "Chapter 10, Context Map: draw context maps from EventStorming boards, check them, and write Bounded Context Canvases.",
     ["context-map", "bounded-context-canvas"]),
    ("ddd-ch11-knowledge-graph-adrs", ["Chapter11/Skills"],
     "Chapter 11, Knowledge Graph and Lightweight ADRs: domain knowledge graph, ADR and principles ingestion, architecture questions.",
     ["knowledge-graph", "rdf", "adr", "architecture"]),
    ("ddd-ch12-api-specifications", ["Chapter12/Skills"],
     "Chapter 12, API Specifications: API landscape proposals, OpenAPI, AsyncAPI and protobuf authoring.",
     ["openapi", "asyncapi", "protobuf", "api-design"]),
    ("ddd-ch13-domain-model", ["Chapter13/Skills"],
     "Chapter 13: domain model code from a Visual Glossary and a knowledge graph that includes the API specs.",
     ["domain-model", "knowledge-graph"]),
    ("ddd-ch15-stories-and-examples", ["Chapter15/Skills"],
     "Chapter 15: user stories from the knowledge graph and Example Mapping interpretation.",
     ["user-stories", "example-mapping", "bdd"]),
    ("ddd-ch16-service-implementation", ["Chapter16/Skills"],
     "Chapter 16: implement one bounded context as a tested service, from aggregates to adapters, with Fagan and OWASP reviews.",
     ["implementation", "tdd", "hexagonal", "security-review"]),
    ("ddd-legacy-discovery", ["LegacyDiscovery/Skills"],
     "Legacy discovery: dig domain concepts out of an existing API, step by step and with evidence.",
     ["legacy", "discovery", "api"]),
]

EXACT_PLUGIN = (
    "exact-coding",
    ["Chapter15/EXACTCodingSample/.claude/skills",
     "Chapter15/EXACTCodingSampleII/.claude/skills",
     "Chapter16/BlueprintImplementation/.claude/skills"],
    "EXACT Coding: predictive TDD loop (test list, red, green, refactor), example mapping and isolated refactoring, as used by the Chapter 15 and 16 samples.",
    ["tdd", "exact-coding", "refactoring"],
)

# Extra skills taken from the pipeline zip into a chapter plugin: (plugin, skill-name)
FROM_PIPELINE_ZIP = [
    # Chapter04/Skills/BrainstormingSkill holds a second copy of devils-advocate;
    # the brainstorm participant itself only ships inside the pipeline zip.
    ("ddd-ch04-ideation", "brainstorm-participant"),
]

# (plugin, source folder name) -> new skill name, for same-name skills in one plugin
RENAMES = {
    ("ddd-ch11-knowledge-graph-adrs", "KnowledgeGraphSkillEnhanced"): "domain-knowledge-graph-enhanced",
    ("ddd-ch11-knowledge-graph-adrs", "ArchitectureQuestionOnKnowledgeGraph"): "architecture-question-finder-on-graph",
}

# Source folders to leave out: Chapter04/Skills/BrainstormingSkill is a second copy of
# devils-advocate (only an author line differs); DevilsAdvocate is kept.
SKIP = {"Chapter04/Skills/BrainstormingSkill"}

FRONTMATTER = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
IGNORE = shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc")


def frontmatter(skill_md: pathlib.Path):
    text = skill_md.read_text(encoding="utf-8")
    m = FRONTMATTER.match(text)
    if not m:
        raise SystemExit(f"No frontmatter in {skill_md}")
    block = m.group(1)
    name = re.search(r"^name:\s*(.+)$", block, re.M).group(1).strip().strip("'\"")
    desc = ""
    dm = re.search(r"^description:\s*(.*?)(?=^\S[^:\n]*:|\Z)", block, re.M | re.S)
    if dm:
        raw = dm.group(1).strip()
        if raw.startswith((">", "|")):
            raw = raw[raw.index("\n") + 1:] if "\n" in raw else ""
        desc = " ".join(raw.split()).strip("'\"")
    return name, desc


def tree_hash(folder: pathlib.Path) -> str:
    h = hashlib.sha256()
    for f in sorted(p for p in folder.rglob("*") if p.is_file()):
        h.update(str(f.relative_to(folder)).encode())
        h.update(f.read_bytes())
    return h.hexdigest()


def set_name(skill_md: pathlib.Path, new_name: str):
    text = skill_md.read_text(encoding="utf-8")
    m = FRONTMATTER.match(text)
    block = re.sub(r"^name:\s*.+$", f"name: {new_name}", m.group(1), count=1, flags=re.M)
    skill_md.write_text(text[: m.start(1)] + block + text[m.end(1):], encoding="utf-8")


def write_plugin_json(plugin_dir: pathlib.Path, name, description, keywords):
    meta = {
        "name": name,
        "version": VERSION,
        "description": description,
        "author": OWNER,
        "homepage": SOURCE_URL,
        "repository": f"https://github.com/Grinseteddy/{MARKETPLACE}",
        "keywords": ["ddd", "domain-driven-design", *keywords],
        "license": "MIT",
    }
    (plugin_dir / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    (plugin_dir / ".claude-plugin" / "plugin.json").write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def build_plugin(src_root, out_root, name, folders, description, keywords, pipeline_dir, catalog):
    plugin_dir = out_root / "plugins" / name
    skills_out = plugin_dir / "skills"
    skills_out.mkdir(parents=True)
    seen = {}  # skill name -> tree hash
    entries = []
    for folder in folders:
        base = src_root / folder
        for skill_md in sorted(base.glob("*/SKILL.md")):
            src = skill_md.parent
            if f"{folder}/{src.name}" in SKIP:
                continue
            skill_name, desc = frontmatter(skill_md)
            new_name = RENAMES.get((name, src.name))
            digest = tree_hash(src)
            if new_name is None and skill_name in seen:
                if seen[skill_name] == digest:
                    continue  # identical copy, keep one
                # same name, near-identical content (e.g. only an author line differs)
                print(f"  ! {name}: skipping second '{skill_name}' from {src.relative_to(src_root)}")
                continue
            final = new_name or skill_name
            shutil.copytree(src, skills_out / final, ignore=IGNORE)
            if new_name:
                set_name(skills_out / final / "SKILL.md", final)
            seen[final] = digest
            entries.append((final, desc, f"{folder}/{src.name}"))
    for plugin, skill in FROM_PIPELINE_ZIP:
        if plugin == name:
            src = pipeline_dir / "skills" / skill
            shutil.copytree(src, skills_out / skill, ignore=IGNORE)
            entries.append((skill, frontmatter(src / "SKILL.md")[1], "plugin/ddd-modeling-pipeline.zip"))
    write_plugin_json(plugin_dir, name, description, keywords)
    catalog.append((name, description, sorted(entries)))
    return {
        "name": name,
        "source": f"./plugins/{name}",
        "description": description,
        "version": VERSION,
        "category": "domain-driven-design",
        "keywords": keywords,
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    src_root = pathlib.Path(sys.argv[1]).resolve()
    out_root = pathlib.Path(__file__).resolve().parent.parent
    shutil.rmtree(out_root / "plugins", ignore_errors=True)
    (out_root / "plugins").mkdir()

    # unpack the ready-made pipeline plugin
    zips = sorted((src_root / "plugin").glob("*.zip"))
    pipeline_dir = out_root / "plugins" / "ddd-modeling-pipeline"
    with zipfile.ZipFile(zips[0]) as z:
        for member in z.namelist():
            target = (pipeline_dir / member).resolve()
            if not str(target).startswith(str(pipeline_dir.resolve())):
                raise SystemExit(f"Unsafe path in zip: {member}")
        z.extractall(pipeline_dir)
    pipe_meta = json.loads((pipeline_dir / ".claude-plugin" / "plugin.json").read_text())
    pipe_meta.setdefault("author", OWNER)
    pipe_meta.setdefault("homepage", SOURCE_URL)
    pipe_meta.setdefault("license", "MIT")
    (pipeline_dir / ".claude-plugin" / "plugin.json").write_text(
        json.dumps(pipe_meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    catalog, plugins = [], []
    for name, folders, desc, kw in CHAPTER_PLUGINS + [EXACT_PLUGIN]:
        plugins.append(build_plugin(src_root, out_root, name, folders, desc, kw, pipeline_dir, catalog))

    pipe_entries = []
    for skill_md in sorted((pipeline_dir / "skills").glob("*/SKILL.md")):
        n, d = frontmatter(skill_md)
        pipe_entries.append((n, d, "plugin/ddd-modeling-pipeline.zip"))
    catalog.append((pipe_meta["name"], pipe_meta["description"], pipe_entries))
    plugins.append({
        "name": pipe_meta["name"],
        "source": f"./plugins/{pipe_meta['name']}",
        "description": pipe_meta["description"],
        "version": pipe_meta.get("version", VERSION),
        "category": "domain-driven-design",
        "keywords": pipe_meta.get("keywords", []),
    })

    marketplace = {
        "name": MARKETPLACE,
        "owner": OWNER,
        "metadata": {
            "description": "Skills from the book 'DDD Meets AI' by Annegret Junker, one plugin per chapter, "
                           "from ideation to an implemented service.",
            "version": VERSION,
        },
        "plugins": plugins,
    }
    (out_root / ".claude-plugin").mkdir(exist_ok=True)
    (out_root / ".claude-plugin" / "marketplace.json").write_text(
        json.dumps(marketplace, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_readme(out_root, catalog)
    total = sum(len(e) for _, _, e in catalog)
    print(f"Built {len(plugins)} plugins with {total} skills.")


def short(desc: str, limit: int = 220) -> str:
    desc = desc.replace("|", "\\|")
    return desc if len(desc) <= limit else desc[: desc.rfind(" ", 0, limit)] + " …"


def write_readme(out_root: pathlib.Path, catalog):
    lines = [
        "# DDD Training Skills",
        "",
        "A Claude Code plugin marketplace with the skills from the book *DDD Meets AI* by Annegret Junker.",
        f"The skills are maintained in [SamplesDddMeetAi]({SOURCE_URL}); this repository packages them",
        "as one plugin per chapter so you can install exactly the techniques you need.",
        "",
        "## Install",
        "",
        "In Claude Code:",
        "",
        "```",
        f"/plugin marketplace add Grinseteddy/{MARKETPLACE}",
        f"/plugin install ddd-ch08-eventstorming@{MARKETPLACE}",
        "```",
        "",
        "Or from a shell:",
        "",
        "```",
        f"claude plugin marketplace add Grinseteddy/{MARKETPLACE}",
        f"claude plugin install ddd-ch08-eventstorming@{MARKETPLACE}",
        "```",
        "",
        "Browse all plugins with `/plugin` → *Marketplaces*. Skills are namespaced by plugin,",
        "e.g. `ddd-ch08-eventstorming:event-storming-interpreter`, so several chapters can",
        "carry their own version of the same skill (the knowledge graph grows from Chapter 11",
        "to Chapter 13, for instance) without clashing.",
        "",
        "For a team, add the marketplace to a project's `.claude/settings.json`:",
        "",
        "```json",
        "{",
        '  "extraKnownMarketplaces": {',
        f'    "{MARKETPLACE}": {{ "source": {{ "source": "github", "repo": "Grinseteddy/{MARKETPLACE}" }} }}',
        "  },",
        '  "enabledPlugins": {',
        f'    "ddd-ch08-eventstorming@{MARKETPLACE}": true',
        "  }",
        "}",
        "```",
        "",
        "## Plugins",
        "",
        "| Plugin | Skills | Covers |",
        "|---|---|---|",
    ]
    for name, desc, entries in catalog:
        lines.append(f"| [`{name}`](#{name}) | {len(entries)} | {desc} |")
    lines += ["", "## Skill catalog", ""]
    for name, desc, entries in catalog:
        lines += [f"### {name}", "", desc, "", "| Skill | What it does |", "|---|---|"]
        for skill, sdesc, _src in entries:
            lines.append(f"| [`{skill}`](plugins/{name}/skills/{skill}/SKILL.md) | {short(sdesc)} |")
        lines.append("")
    lines += [
        "## Updating",
        "",
        "The plugins are generated. To pick up changes from the samples repository:",
        "",
        "```",
        f"git clone --depth 1 {SOURCE_URL} ../SamplesDddMeetAi",
        "python3 scripts/build_marketplace.py ../SamplesDddMeetAi",
        "claude plugin validate .",
        "```",
        "",
        "## License",
        "",
        "[MIT](LICENSE)",
        "",
        "Bump `VERSION` in `scripts/build_marketplace.py` when you publish a change, so that",
        "installed copies update.",
        "",
    ]
    (out_root / "README.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
