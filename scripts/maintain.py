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

NDI_SKILLS = ["saudi-ndi"]
PDPL_SKILLS = [
    "pdpl-records-of-processing",
    "pdpl-impact-assessment",
    "pdpl-breach-triage",
    "pdpl-transfers",
    "pdpl-data-subject-requests",
]

# Source -> destinations. Sources are the only files to edit by hand.
#
#   LICENSE (root)            -> each plugin folder
#   NOTICE (root)             -> each plugin folder and each skill folder
#   shared/pdpl/<file>        -> plugins/saudi-pdpl/skills/<each pdpl skill>/references/<file>
#
# Every file placed in shared/pdpl/ is copied to all three skills of the
# saudi-pdpl plugin. The saudi-ndi plugin has one skill, also named saudi-ndi,
# so its reference files live only in that skill and are edited there.

# (plugin folder and name, shared/ subfolder or None, skills)
PLUGINS = (
    ("saudi-ndi", None, NDI_SKILLS),
    ("saudi-pdpl", "pdpl", PDPL_SKILLS),
)


def skill_dirs(plugin, skills):
    return ["plugins/%s/skills/%s" % (plugin, s) for s in skills]


def mapping():
    """Return a list of (source, [destinations]) pairs, relative to ROOT."""
    pairs = [
        ("LICENSE", ["plugins/%s/LICENSE" % p for p, _, _ in PLUGINS]),
        ("NOTICE", ["plugins/%s/NOTICE" % p for p, _, _ in PLUGINS]
         + [d + "/NOTICE" for p, _, skills in PLUGINS for d in skill_dirs(p, skills)]),
    ]
    for plugin, shared, skills in PLUGINS:
        if shared is None:
            continue
        src_dir = os.path.join(ROOT, "shared", shared)
        for name in sorted(os.listdir(src_dir)):
            src = "shared/%s/%s" % (shared, name)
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
# Anthropic's plugin directory accepts more text than this per plugin only
# from Verified organisations.
MAX_PLUGIN_TEXT_BYTES = 500 * 1024
MAX_DESCRIPTION_BYTES = 1024
ALLOWED_IN_PLUGINS = re.compile(r"(\.md|\.json|\.png|/LICENSE|/NOTICE)$")
# The plugin directory's validator refuses a plugin whose text files name an
# image; only plugin.json may point to the icon.
IMAGE_NAME = re.compile(r"\.(png|jpe?g|gif|svg|webp|ico)\b", re.I)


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
        listed = sorted((p["name"], p["source"]) for p in mk["plugins"])
        expected = sorted((p, "./plugins/" + p) for p, _, _ in PLUGINS)
        if listed != expected:
            errors.append("marketplace.json plugins: expected %s, found %s" % (expected, listed))
    except (OSError, ValueError, KeyError) as e:
        errors.append("marketplace.json: %s" % e)
    for plugin, _, _ in PLUGINS:
        path = "plugins/%s/.claude-plugin/plugin.json" % plugin
        try:
            with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                pj = json.load(f)
            versions[path] = pj["version"]
            if pj["name"] != plugin:
                errors.append("%s: name %r does not equal the folder name %r" % (path, pj["name"], plugin))
            icon = pj.get("icon")
            if icon and not os.path.isfile(os.path.join(ROOT, "plugins", plugin, icon)):
                errors.append("%s: icon %r not found" % (path, icon))
        except (OSError, ValueError, KeyError) as e:
            errors.append("%s: %s" % (path, e))

    # Skills: front matter, name, description, version.
    for plugin, _, skills in PLUGINS:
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
    for plugin, _, _ in PLUGINS:
        count = 0
        text_bytes = 0
        for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "plugins", plugin)):
            for n in filenames:
                count += 1
                p = os.path.join(dirpath, n)
                rel = os.path.relpath(p, ROOT)
                if not ALLOWED_IN_PLUGINS.search(rel):
                    errors.append("not Markdown, JSON or an image: " + rel)
                if n.endswith(".png"):
                    continue
                text_bytes += os.path.getsize(p)
                if os.path.getsize(p) >= MAX_TEXT_BYTES:
                    errors.append("text file of 256 KiB or more: %s (%d bytes)" % (rel, os.path.getsize(p)))
                if n != "plugin.json":
                    with open(p, encoding="utf-8") as f:
                        for i, line in enumerate(f, 1):
                            if IMAGE_NAME.search(line):
                                errors.append("names an image file: %s:%d" % (rel, i))
        if count > MAX_FILES_PER_PLUGIN:
            errors.append("plugins/%s: %d files (limit %d)" % (plugin, count, MAX_FILES_PER_PLUGIN))
        if text_bytes >= MAX_PLUGIN_TEXT_BYTES:
            errors.append("plugins/%s: %d bytes of text (limit %d)" % (plugin, text_bytes, MAX_PLUGIN_TEXT_BYTES))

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
