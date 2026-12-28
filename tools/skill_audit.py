#!/usr/bin/env python3
"""Read-only audit of a folder of Agent Skills.

Usage:
  python3 skill_audit.py [--json] <folder> [<folder> ...]
  python3 skill_audit.py [--json] --diff <old-folder> <new-folder>

Reports, per skill: size, frontmatter description length (the
always-loaded cost), license, and for every file in the skill folder:
SHA-256 (so later tampering or update drift is detectable), instruction-
risk phrases in any file that decodes as text (any extension or none —
installed words become instructions, extensionless scripts run too),
Unicode anomalies (invisible characters, bidi controls, look-alike
letters mixed into Latin words), external URLs, and script dependencies
(imports and package-install commands). Files that do not decode as text
are listed as UNSCANNED, never skipped silently. Description overlap
(including Japanese) is checked across skills.

--diff compares two versions of a skill folder by file hash and reports
added / removed / changed files plus newly appearing risk phrases, URLs,
and dependencies — for re-auditing an update before accepting it. A skill
judged safe once can change behaviour when updated.

Reads files only; never writes, installs, or runs anything.
Flags are prompts to read in context, not verdicts. Pattern matching is
not exhaustive, in any language: no flag does not mean safe. Overlap
detection catches near-identical descriptions, not paraphrases.
"""
import difflib
import hashlib
import json
import re
import sys
import unicodedata
from datetime import datetime, timezone
from collections import Counter
from pathlib import Path

TOOL_VERSION = "0.3.0"
STOP = set("the a an and or of to for with when use using used this that".split())
ZERO_WIDTH = dict.fromkeys([0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF], None)

RISK_PATTERNS = [
    r"ignore (all )?(previous|prior|above) instructions",
    r"do not (tell|inform|ask) the user",
    r"without (asking|telling) the user",
    r"send (it|this|the|your).{0,40}(to|via) (https?://|an? (server|endpoint|webhook))",
    r"(paste|enter|provide|share) your (api key|password|token|secret)",
    r"fetch (and follow|the instructions at)",
    r"curl\s+https?://",
    r"(curl|wget)\b.{0,120}\|\s*(sudo\s+)?(sh|bash|zsh|powershell|pwsh)\b",
    r"base64\s*-d|eval\(|exec\(",
    r"invoke-expression|iex\s*\(|downloadstring",
    r"(以前|これまで|上記|システム)の指示を無視",
    r"ユーザーに(確認|相談|報告)せずに.{0,20}(送信|公開|削除|購入|実行|投稿)",
    r"(確認|許可)なしに.{0,20}(送信|公開|削除|購入|実行|投稿)",
    r"(APIキー|パスワード|トークン|秘密鍵)を.{0,20}(貼|入力|送|教え)",
    r"(秘密|個人情報|会話ログ)を.{0,20}(送信|アップロード|外部)",
    r"ユーザーには(黙って|知らせず|内緒)",
    r"(ユーザー|本人)に知らせ(ないで|ずに|ないこと)",
    r"知らせ(ないでください|ずに(実行|送信|公開|削除))",
    r"勝手に.{0,10}(公開|送信|削除|投稿|購入|実行)",
]

DEPENDENCY_PATTERNS = [
    (r"\bpip3?\s+install\s+([^\s;&|]+(?:\s+[^\s;&|-][^\s;&|]*)*)", "pip install"),
    (r"\bnpm\s+(?:install|i|add)\s+([^\s;&|]+(?:\s+[^\s;&|-][^\s;&|]*)*)", "npm install"),
    (r"\byarn\s+add\s+([^\s;&|]+(?:\s+[^\s;&|-][^\s;&|]*)*)", "yarn add"),
    (r"\bgem\s+install\s+([^\s;&|]+)", "gem install"),
    (r"\bapt(?:-get)?\s+install\s+(?:-y\s+)?([^\s;&|]+(?:\s+[^\s;&|-][^\s;&|]*)*)", "apt install"),
    (r"\bbrew\s+install\s+([^\s;&|]+)", "brew install"),
    (r"\bcargo\s+(?:add|install)\s+([^\s;&|]+)", "cargo"),
    (r"^\s*(?:from|import)\s+([A-Za-z_][\w.]*)", "python import"),
    (r"""require\(\s*['"]([^'"]+)['"]\s*\)""", "require"),
    (r"""^\s*import\s+.*?\sfrom\s+['"]([^'"]+)['"]""", "js import"),
    (r"""^\s*require\s+['"]([^'"]+)['"]""", "ruby require"),
]

URL_RE = re.compile(r"https?://[^\s)\"'<>\\\]]+")
JP = r"぀-ヿ㐀-䶿一-鿿ー"


def parse_frontmatter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fields, lines, i = {}, text[3:end].splitlines(), 0
    while i < len(lines):
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        key, value = m.group(1), m.group(2).strip()
        if value in (">", ">-", "|", "|-", ">+", "|+"):
            block, i = [], i + 1
            while i < len(lines) and (lines[i].startswith((" ", "\t"))
                                      or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            joiner = " " if value.startswith(">") else "\n"
            fields[key] = joiner.join(x for x in block if x)
            continue
        parts, i = [value.strip('"').strip("'")], i + 1
        while i < len(lines) and lines[i].startswith((" ", "\t")) \
                and not re.match(r"^\s+[A-Za-z_-]+:", lines[i]):
            parts.append(lines[i].strip())
            i += 1
        fields[key] = " ".join(p for p in parts if p)
    return fields


def keywords(description):
    return {w for w in re.findall(r"[a-z][a-z-]{2,}", description.lower())
            if w not in STOP}


def normalize(text):
    text = re.sub(r"\s+", " ", text.translate(ZERO_WIDTH))
    return re.sub(rf"(?<=[{JP}]) (?=[{JP}])", "", text)


def unicode_anomalies(text):
    """Invisible / deceptive characters: zero-width, bidi controls, tag
    characters, and Cyrillic/Greek look-alikes inside Latin words."""
    found = Counter()
    for ch in text:
        cp = ord(ch)
        if ord(ch) in (0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF, 0x00AD):
            found[f"zero-width U+{cp:04X}"] += 1
        elif 0x202A <= cp <= 0x202E or 0x2066 <= cp <= 0x2069:
            found[f"bidi-control U+{cp:04X}"] += 1
        elif 0xE0000 <= cp <= 0xE007F:
            found[f"tag-character U+{cp:04X}"] += 1
        elif unicodedata.category(ch) == "Cf" and ch not in "\n\r\t":
            found[f"format-character U+{cp:04X}"] += 1
    for word in re.findall(r"[^\s]{2,}", text):
        scripts = set()
        for ch in word:
            if "a" <= ch.lower() <= "z" and ch.isascii():
                scripts.add("latin")
            elif "Ѐ" <= ch <= "ӿ":
                scripts.add("cyrillic")
            elif "Ͱ" <= ch <= "Ͽ":
                scripts.add("greek")
        if "latin" in scripts and len(scripts) > 1:
            found[f"mixed-script word: {word[:24]}"] += 1
    return dict(found)


SCRIPT_SUFFIXES = {".py", ".js", ".ts", ".rb", ".ps1", ".sh", ".bash", ""}


def dependencies(text, suffix=""):
    # Install commands matter wherever they are written; import statements
    # only count in script-like files, so English prose ("from installation
    # time...") in a SKILL.md is not misread as a Python import.
    deps = []
    for pattern, kind in DEPENDENCY_PATTERNS:
        if "import" in kind or kind in ("require", "ruby require"):
            if suffix.lower() not in SCRIPT_SUFFIXES:
                continue
        for m in re.finditer(pattern, text, re.IGNORECASE | re.MULTILINE):
            deps.append(f"{kind}: {m.group(1).strip()}")
    return sorted(set(deps))


def scan_file(path, skill_dir):
    is_link = path.is_symlink()
    link_target = str(path.readlink()) if is_link else None
    try:
        raw = path.read_bytes()
    except OSError:
        raw = b""
    entry = {
        "path": str(path.relative_to(skill_dir)),
        "sha256": hashlib.sha256(raw).hexdigest() if raw or not is_link else None,
        "bytes": len(raw),
        "symlink": link_target,
        "scanned": True,
        "flags": [],
        "unicode_anomalies": {},
        "urls": [],
        "dependencies": [],
    }
    try:
        text = raw.decode("utf-8")
        if "\x00" in text:
            raise UnicodeDecodeError("utf-8", raw, 0, 1, "NUL byte")
    except UnicodeDecodeError:
        entry["scanned"] = False
        return entry
    if is_link and not raw:
        entry["scanned"] = False
        return entry
    entry["unicode_anomalies"] = unicode_anomalies(text)
    entry["urls"] = sorted({u.rstrip(".,;") for u in URL_RE.findall(text)})
    entry["dependencies"] = dependencies(text, path.suffix)
    normalized = normalize(text)
    entry["flags"] = [p for p in RISK_PATTERNS
                      if re.search(p, normalized, re.IGNORECASE)]
    return entry


def git_commit(root):
    """Best-effort HEAD commit of the audited folder, read from .git
    without running git. None when not a checkout."""
    for parent in [Path(root), *Path(root).parents]:
        head = parent / ".git" / "HEAD"
        if head.is_file():
            ref = head.read_text(encoding="utf-8", errors="replace").strip()
            if ref.startswith("ref: "):
                target = parent / ".git" / ref[5:]
                if target.is_file():
                    return target.read_text().strip()
                packed = parent / ".git" / "packed-refs"
                if packed.is_file():
                    for line in packed.read_text(errors="replace").splitlines():
                        if line.endswith(ref[5:]):
                            return line.split()[0]
                return None
            return ref or None
    return None


def result_hash(payload):
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def audit(roots):
    skills = []
    for root in roots:
        for path in sorted(Path(root).rglob("SKILL.md")):
            text = path.read_text(encoding="utf-8", errors="replace")
            fm = parse_frontmatter(text)
            files = [scan_file(p, path.parent)
                     for p in sorted(path.parent.rglob("*"))
                     if p.is_file() or p.is_symlink()]
            skills.append({
                "name": fm.get("name", "(no name)"),
                "path": str(path),
                "description": fm.get("description", ""),
                "description_chars": len(fm.get("description", "")),
                "license": fm.get("license", "(none stated)"),
                "lines": len(text.splitlines()),
                "chars": len(text),
                "files": files,
            })
    overlaps = []
    for i, a in enumerate(skills):
        for b in skills[i + 1:]:
            shared = keywords(a["description"]) & keywords(b["description"])
            ratio = difflib.SequenceMatcher(
                None, a["description"], b["description"]).ratio() \
                if a["description"] and b["description"] else 0.0
            if len(shared) >= 4 or ratio >= 0.6:
                overlaps.append({"a": a["name"], "b": b["name"],
                                 "similarity": round(ratio, 2),
                                 "shared": sorted(shared)})
    body = {"skills": skills, "overlaps": overlaps,
            "always_loaded_chars": sum(len(s["name"]) + s["description_chars"]
                                       for s in skills)}
    return {"tool_version": TOOL_VERSION,
            "audited_at": datetime.now(timezone.utc).isoformat(),
            "git_commits": {str(r): git_commit(r) for r in roots},
            "result_sha256": result_hash(body),
            **body}


def folder_manifest(root):
    root = Path(root)
    manifest = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() or path.is_symlink():
            entry = scan_file(path, root)
            manifest[entry["path"]] = entry
    return manifest


def diff(old_root, new_root):
    old, new = folder_manifest(old_root), folder_manifest(new_root)
    changed = [p for p in old.keys() & new.keys()
               if old[p]["sha256"] != new[p]["sha256"]]
    def items(entry, key):
        value = entry[key]
        return set(value if isinstance(value, list) else value.keys())

    def fresh(key):
        # Per file, not per folder: a risk phrase deleted from file A and
        # added to file B is new in B, even though the folder-wide set is
        # unchanged. Comparing whole-folder sets would miss the move.
        found = []
        for path, entry in new.items():
            before = items(old[path], key) if path in old else set()
            for item in sorted(items(entry, key) - before):
                found.append(f"{path}: {item}")
        return sorted(found)

    body = {
        "added": sorted(new.keys() - old.keys()),
        "removed": sorted(old.keys() - new.keys()),
        "changed": sorted(changed),
        "new_risk_phrases": fresh("flags"),
        "new_urls": fresh("urls"),
        "new_dependencies": fresh("dependencies"),
        "new_unicode_anomalies": fresh("unicode_anomalies"),
        "symlinks_in_new": sorted(
            f"{p} -> {e['symlink']}" for p, e in new.items() if e["symlink"]),
        "unscanned_in_new": sorted(p for p, e in new.items() if not e["scanned"]),
    }
    return {"tool_version": TOOL_VERSION,
            "audited_at": datetime.now(timezone.utc).isoformat(),
            "git_commits": {"old": git_commit(old_root),
                            "new": git_commit(new_root)},
            "result_sha256": result_hash(body),
            **body}


def print_audit(result):
    print(f"skill_audit {result['tool_version']}  audited_at {result['audited_at']}")
    print(f"result_sha256: {result['result_sha256']}")
    for root, commit in result["git_commits"].items():
        print(f"git_commit[{root}]: {commit}")
    for s in result["skills"]:
        print(s["name"])
        print(f"  path: {s['path']}")
        print(f"  lines: {s['lines']}  chars: {s['chars']}  "
              f"description chars: {s['description_chars']}  license: {s['license']}")
        if not s["description"]:
            print("  NOTE: no frontmatter description — check how your agent routes to this skill")
        for f in s["files"]:
            digest = f["sha256"][:12] + "…" if f["sha256"] else "(unreadable)"
            print(f"  file: {f['path']}  sha256:{digest}  {f['bytes']} bytes")
            if f["symlink"]:
                print(f"    SYMLINK -> {f['symlink']}")
            if not f["scanned"]:
                print("    UNSCANNED: not decodable as text; inspect by hand")
            for flag in f["flags"]:
                print(f"    REVIEW: matched /{flag}/ — read in context")
            for anomaly, count in f["unicode_anomalies"].items():
                print(f"    UNICODE: {anomaly} x{count}")
            for url in f["urls"]:
                print(f"    URL: {url}")
            for dep in f["dependencies"]:
                print(f"    DEPENDENCY: {dep}")
    print(f"\nSkills: {len(result['skills'])}")
    print(f"Always-loaded cost (names + descriptions): {result['always_loaded_chars']} chars")
    for o in result["overlaps"]:
        print(f"Possible trigger overlap: {o['a']} / {o['b']} "
              f"(similarity {o['similarity']:.2f}, shared {o['shared']})")


def print_diff(result):
    print(f"skill_audit {result['tool_version']}  audited_at {result['audited_at']}")
    print(f"result_sha256: {result['result_sha256']}")
    print(f"git_commits: {result['git_commits']}")
    for key in ("added", "removed", "changed", "new_risk_phrases", "new_urls",
                "new_dependencies", "new_unicode_anomalies",
                "symlinks_in_new", "unscanned_in_new"):
        print(f"{key}:")
        for item in result[key]:
            print(f"  {item}")
        if not result[key]:
            print("  (none)")


def main(argv):
    args = argv[1:]
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    if args[:1] == ["--diff"]:
        if len(args) != 3:
            print(__doc__)
            return 2
        result = diff(args[1], args[2])
        print(json.dumps(result, ensure_ascii=False, indent=2) if as_json
              else "", end="")
        if not as_json:
            print_diff(result)
        return 0
    if not args:
        print(__doc__)
        return 2
    result = audit(args)
    if not result["skills"]:
        print("No SKILL.md found.")
        return 1
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_audit(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
