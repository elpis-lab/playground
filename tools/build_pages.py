"""Package the existing outcome gallery for GitHub Pages using only stdlib."""

import hashlib
import html
import json
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "build/pages"
GALLERY = ROOT / "vidoes/outcomes.html"


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        self.urls.update(value for name, value in attrs
                         if name in ("href", "src", "poster") and value)


def local_path(base, value, root):
    url = urlsplit(html.unescape(value))
    if url.scheme or url.netloc or not url.path:
        return None
    decoded = unquote(url.path)
    path = ((root / decoded.lstrip("/")) if decoded.startswith("/")
            else (base / decoded)).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Link leaves the project: {value}")
    return path


def build():
    tracked = set(subprocess.check_output(
        ["git", "ls-files", "-z"], cwd=ROOT
    ).decode().split("\0"))
    content = GALLERY.read_text()
    refs = References()
    refs.feed(content)
    pending = {GALLERY}
    for value in refs.urls:
        path = local_path(GALLERY.parent, value, ROOT)
        if path is not None:
            pending.add(path)
    # This directory contains generated files only. Start clean to avoid
    # publishing assets that have since been removed from the gallery.
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True)
    copied = {}
    while pending:
        path = pending.pop()
        if path in copied:
            continue
        relative = path.relative_to(ROOT)
        if relative.as_posix() not in tracked or not path.is_file():
            raise ValueError(f"Gallery references a missing or untracked file: {relative}")
        destination = OUTPUT / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, destination)
        copied[path] = {
            "path": relative.as_posix(),
            "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        }
        # Include linked report data and planner documentation as well.
        if path.suffix == ".md":
            for value in re.findall(r"\]\(([^\s)]+)\)", path.read_text()):
                linked = local_path(path.parent, value, ROOT)
                if linked is not None and linked.is_file() and linked not in copied:
                    pending.add(linked)

    def homepage_link(match):
        attribute, value = match.groups()
        path = local_path(GALLERY.parent, value, ROOT)
        if path is None:
            return match.group(0)
        url = urlsplit(html.unescape(value))
        # Relative URLs work under /playground/ and under a custom domain.
        rewritten = urlunsplit(("", "", quote(path.relative_to(ROOT).as_posix()),
                                url.query, url.fragment))
        return f'{attribute}="{html.escape(rewritten, quote=True)}"'

    homepage = re.sub(r'\b(href|src|poster)="([^"]*)"', homepage_link, content)
    (OUTPUT / "index.html").write_text(homepage)
    (OUTPUT / ".nojekyll").touch()
    for page in (OUTPUT / "index.html", OUTPUT / "vidoes/outcomes.html"):
        refs = References()
        refs.feed(page.read_text())
        for value in refs.urls:
            path = local_path(page.parent, value, OUTPUT)
            if path is not None and not path.is_file():
                raise ValueError(f"Broken published link in {page.name}: {value}")
    assert (OUTPUT / "vidoes/outcomes.html").read_bytes() == GALLERY.read_bytes()
    manifest = sorted(copied.values(), key=lambda item: item["path"])
    (OUTPUT.parent / "pages-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps({"files": len(copied),
                      "videos": sum(path.suffix == ".mp4" for path in copied),
                      "bytes": sum(item["bytes"] for item in manifest),
                      "output": str(OUTPUT.relative_to(ROOT))}))


if __name__ == "__main__":
    build()
