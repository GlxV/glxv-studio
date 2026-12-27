"""Validate a GLXV checkout or extracted archive without invoking plugin code."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import unquote
from xml.etree import ElementTree

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", "__pycache__", "node_modules", ".venv", ".pytest_cache", ".gradle", "build", "dist"}
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def check(condition, message):
    if not condition:
        raise ValueError(str(message))


def unique(items):
    result = {}
    for key, value in items:
        check(key not in result, f"duplicate key {key}")
        result[key] = value
    return result


class Loader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        return unique(self.construct_pairs(node, deep=deep))


def read(path):
    return path.read_text(encoding="utf-8-sig")


def load(path):
    return json.loads(read(path), object_pairs_hook=unique)


def files(root):
    for directory, folders, names in os.walk(root):
        folder = Path(directory)
        folders[:] = sorted(n for n in folders if n not in SKIP and
                            not (folder == root and n in {"work", "coverage", ".idea", ".vscode"}))
        for name in folders + names:
            p = folder / name
            check(not p.is_symlink() and not (hasattr(p, "is_junction") and p.is_junction()), p)
        for name in sorted(names):
            if folder == root and name == ".git":
                continue
            if name not in {".DS_Store", "Thumbs.db"} and not name.endswith(".pyc"):
                yield folder / name


def digest(path):
    raw = path.read_bytes()
    if path.suffix not in {".png", ".jpg"} and b"\0" not in raw:
        raw = raw.replace(b"\r\n", b"\n")
    return hashlib.sha256(raw).digest()


def local(root, folder, name):
    target = (folder / name).resolve()
    check(target.is_relative_to(root) and target.exists(), f"{folder} -> {name}")
    return target


def links(path, root):
    text = re.sub(r"(?ms)^`{3}.*?^`{3}[^\n]*", "", read(path))
    urls = re.findall(r'\]\(([^)\n ]+)|<(?:img|a)\b[^>]*?(?:src|href)="([^"]+)"', text)
    targets = set()
    for md, html in urls:
        url = md or html
        if url.startswith(("http://", "https://", "mailto:", "#")):
            continue
        name = unquote(url.split("#")[0].split("?")[0])
        check(not name.startswith(("/", "\\")) and not re.match(r"^\w+:", name), url)
        target = local(root, path.parent, name)
        targets.add(target.relative_to(root).as_posix())
    return sorted(targets)


def translated(mapping, *keys):
    for key in keys:
        value = mapping[key]
        check(isinstance(value, str) and value.strip(), key)
        mapping[key] = None


def skill_info(folder, names):
    name = folder.name
    check(ID.fullmatch(name) and name not in names, f"invalid or duplicate skill {name}")
    names.add(name)
    body = read(folder / "SKILL.md")
    match = re.match(r"\A---\n(.*?)\n---\n(.+)", body, re.S)
    check(match and len(match[2].strip()) > 150 and "[TODO" not in body, folder)
    meta = yaml.load(match[1], Loader=Loader)
    check(meta["name"] == name and len(meta["description"]) <= 1024, folder)
    translated(meta, "description")
    agent = yaml.load(read(folder / "agents/openai.yaml"), Loader=Loader)
    ui = agent["interface"]
    check(25 <= len(ui["short_description"]) <= 64 and
          re.search(r"\$" + re.escape(name) + r"(?![\w-])", ui["default_prompt"]), folder)
    translated(ui, "display_name", "short_description", "default_prompt")
    return meta, agent


def manifest_info(plugin, key):
    data = load(plugin / ".codex-plugin/plugin.json")
    check(data["name"] == key and re.fullmatch(r"\d+\.\d+\.\d+", data["version"]), key)
    check(data["skills"] == "./skills/" and not {"hooks", "mcpServers", "apps"} & data.keys(), key)
    ui = data["interface"]
    check(local(plugin, plugin, ui["logo"]).read_bytes().startswith(b"\x89PNG"), key)
    ElementTree.parse(local(plugin, plugin, ui["composerIcon"]))
    translated(data, "description")
    translated(ui, "shortDescription", "longDescription")
    prompts = ui["defaultPrompt"]
    check(isinstance(prompts, list) and prompts and all(isinstance(p, str) and p.strip() for p in prompts), key)
    ui["defaultPrompt"] = len(prompts)
    return data


def inspect(root, selected=None, installed=None, locale=None):
    index = {}
    scripts = shutil.which("node")
    paths = list(files(root))
    language = read(root / "examples/locale.txt").strip()
    check(language in {"en", "pt-br"} and locale in {None, language}, f"locale {language}")
    check((root / "LICENSE").is_file(), "LICENSE")
    for path in paths:
        rel = path.relative_to(root).as_posix()
        check(path.stat().st_size, rel)
        if path.suffix == ".md":
            index[rel] = links(path, root)
        elif path.name == "locale.txt":
            check(read(path).strip() == language, rel)
            index[rel] = None
        else:
            index[rel] = digest(path)
        if path.suffix == ".py":
            ast.parse(read(path), str(path))
        if path.suffix in {".cjs", ".mjs", ".js"}:
            check(scripts, "Node.js required for --check")
            subprocess.run([scripts, "--check", str(path)], check=True, timeout=15)
        if path.suffix == ".json":
            load(path)

    catalog = load(root / ".agents/plugins/marketplace.json")
    check(catalog["name"] == "glxv-studio" and catalog["interface"]["displayName"], "marketplace")
    keys = [entry["name"] for entry in catalog["plugins"]]
    check(keys and len(keys) == len(set(keys)) and (selected is None or selected in keys), keys)
    check(set(keys) == {d.name for d in (root / "plugins").iterdir() if d.is_dir()}, "plugin inventory")
    names = set()
    versions = set()
    catalog_paths = set()
    for entry in catalog["plugins"]:
        key = entry["name"]
        check(ID.fullmatch(key) and entry["source"] == {"source": "local", "path": "./plugins/" + key}, key)
        plugin = root / "plugins" / key
        check(read(plugin / "locale.txt").strip() == language, key)
        check((plugin / "LICENSE.txt").is_file(), key)
        manifest = manifest_info(plugin, key)
        index[f"plugins/{key}/.codex-plugin/plugin.json"] = manifest
        version = manifest["version"]
        versions.add(version)
        check(version in read(plugin / "CHANGELOG.md"), key)
        folders = [p for p in (plugin / "skills").iterdir() if p.name not in SKIP]
        check(folders and all(p.is_dir() for p in folders), key)
        for d in folders:
            index[(d / "agents/openai.yaml").relative_to(root).as_posix()] = skill_info(d, names)
            catalog_paths.add((d / "SKILL.md").relative_to(root).as_posix())
        if selected and key != selected:
            continue
        if installed:
            cache = installed / key / version
            expected = {p.relative_to(plugin) for p in files(plugin)}
            actual = {p.relative_to(cache) for p in files(cache)}
            check(actual == expected, f"cache drift {key}: {sorted(actual ^ expected)[:10]}")
            for path in files(plugin):
                dest = installed / key / version / path.relative_to(plugin)
                check(digest(dest) == digest(path), f"cache drift {dest}")
        print(language, key, version, len(folders), "skills OK")
    check(len(versions) == 1 and versions.pop() in read(root / "CHANGELOG.md"), "version drift")
    check(catalog_paths == set(index["docs/skills.md"]), "docs/skills.md inventory")
    check(catalog_paths == {p for p in index if p.endswith("/SKILL.md")}, "unexpected skill")
    return language, index


def compare(first, second):
    lang, a = first
    other, b = second
    check(lang != other, "expected en and pt-br")
    diff = sorted(k for k in a.keys() | b.keys() if k not in a or k not in b or a[k] != b[k])
    check(not diff, "EN/PT-BR: " + ", ".join(diff))
    print("EN / PT-BR OK", len(a))


def main():
    pt = read(ROOT / "examples/locale.txt").strip() == "pt-br"
    parser = argparse.ArgumentParser(description="Valide uma cópia ou um ZIP extraído sem executar os plugins." if pt else __doc__)
    parser.add_argument("--plugin")
    parser.add_argument("--installed", type=Path, help="Pasta plugins/cache/glxv-studio" if pt else "plugins/cache/glxv-studio directory")
    parser.add_argument("--peer", type=Path, help="Pasta da outra edição" if pt else "Other edition directory")
    parser.add_argument("--locale", choices=["en", "pt-br"])
    args = parser.parse_args()
    here = inspect(ROOT, args.plugin, args.installed, args.locale)
    if args.peer:
        compare(here, inspect(args.peer.resolve()))


if __name__ == "__main__":
    main()
