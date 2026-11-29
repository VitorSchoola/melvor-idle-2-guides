#!/usr/bin/env python3
"""Build the offline guide index from validated local metadata. Standard library only."""
import argparse
import json
import re
import sys
from datetime import date
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from string import Template


INDEX_TEMPLATE = Path(__file__).with_name("index.html")


class GuideHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.anchors = []
        self.has_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.has_title |= tag == "title"
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and attrs.get("href", "").startswith("#"):
            self.anchors.append(attrs["href"][1:])


def read_guides(root):
    library = (root / "guides").resolve()
    if not library.is_dir():
        raise ValueError(f"Library not found: {library}")
    guides = []
    seen = set()
    for path in sorted(library.rglob("metadata.json")):
        if not path.resolve().is_relative_to(library):
            raise ValueError(f"Metadata outside the library: {path}")
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or type(data.get("schema_version")) is not int or data["schema_version"] != 2:
            raise ValueError(f"Invalid schema: {path}")
        for field in ("id", "game", "skill", "slug", "title", "summary", "updated_on", "status", "artifact", "calculations"):
            if not isinstance(data.get(field), str) or not data[field].strip():
                raise ValueError(f"Invalid required field '{field}': {path}")
        if "range_label" in data and (not isinstance(data["range_label"], str) or not data["range_label"].strip()):
            raise ValueError(f"Invalid optional field 'range_label': {path}")
        if data["game"] != "Melvor Idle 2":
            raise ValueError(f"Game is outside the library scope: {path}")
        slug = data["slug"]
        start, end = data.get("level_start"), data.get("level_end")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            raise ValueError(f"Invalid slug: {path}")
        if type(start) is not int or type(end) is not int or not 1 <= start < end:
            raise ValueError(f"Invalid level range: {path}")
        expected_id = f"{slug}-{start}-{end}"
        expected_dir = library / slug / f"{start}-{end}"
        if path.parent != expected_dir or data["id"] != expected_id:
            raise ValueError(f"ID or directory does not match skill/range: {path}")
        if expected_id in seen:
            raise ValueError(f"Duplicate guide: {expected_id}")
        seen.add(expected_id)
        if data["status"] not in {"reference", "validated", "partial"}:
            raise ValueError(f"Invalid status: {path}")
        if date.fromisoformat(data["updated_on"]).isoformat() != data["updated_on"]:
            raise ValueError(f"Invalid date: {path}")
        tags = data.get("tags", [])
        if not isinstance(tags, list) or any(not isinstance(t, str) or not t.strip() for t in tags):
            raise ValueError(f"Invalid tags: {path}")
        for field, name in (("artifact", "guide.html"), ("calculations", "calculations.json")):
            target = path.parent / name
            if data[field] != name or not target.is_file() or not target.resolve().is_relative_to(library):
                raise ValueError(f"Missing or invalid required file: {target}")
        calculations = json.loads((path.parent / "calculations.json").read_text(encoding="utf-8"))
        if not isinstance(calculations, dict) or not calculations:
            raise ValueError(f"Calculations must be a nonempty JSON object: {path}")
        if calculations.get("guide_id") != expected_id:
            raise ValueError(f"Calculations belong to another guide or have no guide_id: {path}")
        html = GuideHTML()
        html.feed((path.parent / "guide.html").read_text(encoding="utf-8"))
        if not html.has_title or len(html.ids) != len(set(html.ids)) or set(html.anchors) - set(html.ids):
            raise ValueError(f"Invalid title or internal navigation: {path}")
        record = dict(data)
        record["artifact"] = (path.parent / "guide.html").relative_to(library).as_posix()
        record["calculations"] = (path.parent / "calculations.json").relative_to(library).as_posix()
        record["metadata"] = path.relative_to(library).as_posix()
        guides.append(record)
    registered_dirs = {library / g["slug"] / f"{g['level_start']}-{g['level_end']}" for g in guides}
    for artifact in library.rglob("guide.html"):
        if artifact.parent not in registered_dirs:
            raise ValueError(f"Guide has no catalog metadata: {artifact}")
    return sorted(guides, key=lambda g: (g["skill"].casefold(), g["level_start"], g["level_end"]))


def render_index(guides):
    statuses = {"reference": "Calculated reference", "validated": "Validated on a character", "partial": "Partial analysis"}
    topics = sorted({g["skill"] for g in guides})
    options = "\n".join(f'          <option value="{escape(topic)}">{escape(topic)}</option>' for topic in topics)
    rows = []
    for guide in guides:
        title = escape(guide["title"])
        artifact = escape(guide["artifact"])
        updated = guide["updated_on"]
        level_range = guide.get("range_label", f"Levels {guide['level_start']}–{guide['level_end']}")
        search = " ".join([
            guide["title"], guide["skill"], level_range, guide["summary"], *guide.get("tags", [])
        ])
        rows.append(f'''      <li class="guide" data-topic="{escape(guide['skill'])}" data-search="{escape(search)}">
        <div class="guide-heading">
          <h3>{title}</h3>
          <p class="range">{escape(level_range)}</p>
        </div>
        <div class="guide-details">
          <p>{escape(guide['summary'])}</p>
          <p class="meta">{statuses[guide['status']]} · Updated <time datetime="{updated}">{updated}</time></p>
        </div>
        <div class="guide-links">
          <a class="guide-link" href="{artifact}" aria-label="Open guide: {title}">
            Open guide <span class="arrow" aria-hidden="true"></span>
          </a>
          <a href="{escape(guide['calculations'])}" aria-label="View calculations for {title} (JSON)">View calculations</a>
        </div>
      </li>''')
    count = f"{len(guides)} {'guide' if len(guides) == 1 else 'guides'} available"
    return Template(INDEX_TEMPLATE.read_text(encoding="utf-8")).substitute(
        topic_options=options,
        guide_rows="\n".join(rows),
        guide_count=count,
        empty_attributes=" hidden" if guides else "",
        empty_message="Try a different search term or choose another topic." if guides else "No guides are available yet.",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[4], help="Project root")
    parser.add_argument("--check", action="store_true", help="Validate without writing; fail if the index is out of date")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        guides = read_guides(root)
        outputs = {
            root / "guides" / "catalog.json": json.dumps({"schema_version": 2, "guides": guides}, ensure_ascii=False, indent=2) + "\n",
            root / "guides" / "index.html": render_index(guides),
        }
        for path in outputs:
            if path.is_symlink() or not path.resolve().is_relative_to((root / "guides").resolve()):
                raise ValueError(f"Invalid destination: {path}")
        if args.check:
            stale = [str(p) for p, content in outputs.items() if not p.is_file() or p.read_text(encoding="utf-8") != content]
            if stale:
                raise ValueError("Missing or outdated index: " + ", ".join(stale))
        else:
            for path, content in outputs.items():
                path.write_text(content, encoding="utf-8", newline="\n")
        print(f"OK: {len(guides)} guide(s); library {'validated' if args.check else 'updated'} at {root / 'guides'}")
        return 0
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
