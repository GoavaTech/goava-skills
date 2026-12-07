#!/usr/bin/env python3
"""Keep the copied files in step and check the repository's structure.

Each skill must work on its own (for example when one skill folder is zipped
and uploaded), so some files are copied into several skills. Each copied file
has one source; edit the source and run `sync`.

Usage (from anywhere; paths are relative to the repository root):

    python3 scripts/maintain.py list    # show every source and its copies
    python3 scripts/maintain.py sync    # copy every source to its destinations
    python3 scripts/maintain.py check   # fail if any copy differs or is missing
    python3 scripts/maintain.py lint    # structural checks on skills and manifests

Python 3 standard library only. This script is not part of any plugin.
"""

import filecmp
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NDI_SKILLS = ["ndi-evidence-check", "ndi-evidence-plan", "ndi-gap-assessment"]
PDPL_SKILLS = ["pdpl-records-of-processing", "pdpl-impact-assessment", "pdpl-breach-triage"]

# Source -> destinations. Sources are the only files to edit by hand.
#
#   LICENSE (root)            -> each plugin folder
#   NOTICE (root)             -> each plugin folder and each skill folder
#   shared/ndi/<file>         -> plugins/ndi/skills/<each ndi skill>/references/<file>
#   shared/pdpl/<file>        -> plugins/pdpl/skills/<each pdpl skill>/references/<file>
#
# Every file placed in shared/ndi/ or shared/pdpl/ is copied to all three
# skills of that plugin.


def skill_dirs(plugin, skills):
    return ["plugins/%s/skills/%s" % (plugin, s) for s in skills]


def mapping():
    """Return a list of (source, [destinations]) pairs, relative to ROOT."""
    pairs = [
        ("LICENSE", ["plugins/ndi/LICENSE", "plugins/pdpl/LICENSE"]),
        ("NOTICE", ["plugins/ndi/NOTICE", "plugins/pdpl/NOTICE"]
         + [d + "/NOTICE" for d in skill_dirs("ndi", NDI_SKILLS)]
         + [d + "/NOTICE" for d in skill_dirs("pdpl", PDPL_SKILLS)]),
    ]
    for plugin, skills in (("ndi", NDI_SKILLS), ("pdpl", PDPL_SKILLS)):
        src_dir = os.path.join(ROOT, "shared", plugin)
        for name in sorted(os.listdir(src_dir)):
            src = "shared/%s/%s" % (plugin, name)
            pairs.append((src, [d + "/references/" + name for d in skill_dirs(plugin, skills)]))
    return pairs


def cmd_list():
    for src, dests in mapping():
        print(src)
        for d in dests:
            print("    -> " + d)
    return 0


def cmd_sync():
    copied = 0
    for src, dests in mapping():
        for d in dests:
            dpath = os.path.join(ROOT, d)
            if os.path.exists(dpath) and filecmp.cmp(os.path.join(ROOT, src), dpath, shallow=False):
                continue
            os.makedirs(os.path.dirname(dpath), exist_ok=True)
            shutil.copyfile(os.path.join(ROOT, src), dpath)
            print("updated " + d)
            copied += 1
    print("sync: %d file(s) updated" % copied)
    return 0


def cmd_check():
    problems = []
    total = 0
    for src, dests in mapping():
        for d in dests:
            total += 1
            dpath = os.path.join(ROOT, d)
            if not os.path.exists(dpath):
                problems.append("missing   %s  (source: %s)" % (d, src))
            elif not filecmp.cmp(os.path.join(ROOT, src), dpath, shallow=False):
                problems.append("differs   %s  (source: %s)" % (d, src))
    if problems:
        print("check: %d of %d copies are out of step:" % (len(problems), total))
        for p in problems:
            print("  " + p)
        print("Edit the source, then run: python3 scripts/maintain.py sync")
        return 1
    print("check: all %d copies match their sources" % total)
    return 0


# ---- structural checks -------------------------------------------------------

MAX_TEXT_BYTES = 256 * 1024
MAX_FILES_PER_PLUGIN = 512
MAX_DESCRIPTION_BYTES = 1024
ALLOWED_IN_PLUGINS = re.compile(r"(\.md|\.json|\.png|/LICENSE|/NOTICE)$")


def front_matter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else None


def scalar(fm, key, indent=""):
    """Read a one-line scalar `key: value` (plain or double-quoted)."""
    m = re.search(r"^%s%s:[ \t]*(.*)$" % (indent, re.escape(key)), fm, re.M)
    if not m:
        return None
    raw = m.group(1).strip()
    if raw.startswith('"'):
        return json.loads(raw)  # YAML double-quoted scalars used here are valid JSON strings
    return raw


def cmd_lint():
    errors = []

    # No symbolic links anywhere in the repository.
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d != ".git"]
        for n in dirnames + filenames:
            p = os.path.join(dirpath, n)
            if os.path.islink(p):
                errors.append("symlink: " + os.path.relpath(p, ROOT))

    # Manifests parse and carry one version.
    versions = {}
    try:
        with open(os.path.join(ROOT, ".claude-plugin/marketplace.json"), encoding="utf-8") as f:
            mk = json.load(f)
        versions["marketplace.json metadata.version"] = mk["metadata"]["version"]
        for p in mk["plugins"]:
            versions["marketplace.json plugins[%s].version" % p["name"]] = p["version"]
    except (OSError, ValueError, KeyError) as e:
        errors.append("marketplace.json: %s" % e)
    for plugin in ("ndi", "pdpl"):
        path = "plugins/%s/.claude-plugin/plugin.json" % plugin
        try:
            with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                versions[path] = json.load(f)["version"]
        except (OSError, ValueError, KeyError) as e:
            errors.append("%s: %s" % (path, e))

    # Skills: front matter, name, description, version.
    for plugin, skills in (("ndi", NDI_SKILLS), ("pdpl", PDPL_SKILLS)):
        found = sorted(os.listdir(os.path.join(ROOT, "plugins", plugin, "skills")))
        if found != sorted(skills):
            errors.append("plugins/%s/skills: expected %s, found %s" % (plugin, sorted(skills), found))
        for skill in found:
            path = "plugins/%s/skills/%s/SKILL.md" % (plugin, skill)
            try:
                fm = front_matter(os.path.join(ROOT, path))
            except OSError as e:
                errors.append("%s: %s" % (path, e))
                continue
            if fm is None:
                errors.append("%s: no front matter" % path)
                continue
            try:
                name = scalar(fm, "name")
                desc = scalar(fm, "description")
                ver = scalar(fm, "version", indent="  ")
            except ValueError as e:
                errors.append("%s: unreadable front matter value: %s" % (path, e))
                continue
            if name != skill:
                errors.append("%s: name %r does not equal the folder name %r" % (path, name, skill))
            if not desc:
                errors.append("%s: no description" % path)
            elif len(desc.encode("utf-8")) > MAX_DESCRIPTION_BYTES:
                errors.append("%s: description is %d bytes (limit %d)"
                              % (path, len(desc.encode("utf-8")), MAX_DESCRIPTION_BYTES))
            if ver is None:
                errors.append("%s: no metadata.version" % path)
            else:
                versions[path + " metadata.version"] = ver

    if len(set(versions.values())) > 1:
        errors.append("versions differ:")
        for k, v in sorted(versions.items()):
            errors.append("    %-70s %s" % (k, v))

    # Plugins: Markdown, JSON and images only; size and count limits.
    for plugin in ("ndi", "pdpl"):
        count = 0
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "plugins", plugin)):
            for n in filenames:
                count += 1
                p = os.path.join(dirpath, n)
                rel = os.path.relpath(p, ROOT)
                if not ALLOWED_IN_PLUGINS.search(rel):
                    errors.append("not Markdown, JSON or an image: " + rel)
                if not n.endswith(".png") and os.path.getsize(p) >= MAX_TEXT_BYTES:
                    errors.append("text file of 256 KiB or more: %s (%d bytes)" % (rel, os.path.getsize(p)))
        if count > MAX_FILES_PER_PLUGIN:
            errors.append("plugins/%s: %d files (limit %d)" % (plugin, count, MAX_FILES_PER_PLUGIN))

    if errors:
        print("lint: %d problem(s):" % len(errors))
        for e in errors:
            print("  " + e)
        return 1
    print("lint: skills, manifests and plugin files pass (version %s)" % next(iter(versions.values())))
    return 0


COMMANDS = {"list": cmd_list, "sync": cmd_sync, "check": cmd_check, "lint": cmd_lint}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in COMMANDS:
        print(__doc__.strip())
        sys.exit(2)
    sys.exit(COMMANDS[sys.argv[1]]())
