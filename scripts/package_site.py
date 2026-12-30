#!/usr/bin/env python3
"""Create standalone page previews and a source ZIP without third-party packages."""

import argparse
import base64
from pathlib import Path
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir", type=Path, default=Path("../website-export"),
        help="Destination for page previews and aditi-acharya-website.zip",
    )
    args = parser.parse_args()
    site = Path(__file__).resolve().parent.parent
    output = args.output_dir.resolve()
    if output == site or site in output.parents:
        parser.error("Choose an output directory outside the source folder.")
    output.mkdir(parents=True, exist_ok=True)

    css = (site / "styles.css").read_text(encoding="utf-8")
    stylesheet = '<link rel="stylesheet" href="styles.css">'
    favicon = 'href="favicon.svg"'
    icon = base64.b64encode((site / "favicon.svg").read_bytes()).decode("ascii")
    previews = {
        "index.html": "homepage-preview.html",
        "about.html": "about-preview.html",
        "research.html": "research-preview.html",
        "updates.html": "updates-preview.html",
    }
    for source, destination in previews.items():
        html = (site / source).read_text(encoding="utf-8")
        if html.count(stylesheet) != 1 or html.count(favicon) != 1:
            parser.error(f"Expected stylesheet and favicon links in {source}.")
        preview = html.replace(stylesheet, "<style>\n" + css + "\n</style>")
        preview = preview.replace(favicon, 'href="data:image/svg+xml;base64,' + icon + '"')
        for original, exported in previews.items():
            preview = preview.replace('href="' + original + '"', 'href="' + exported + '"')
            preview = preview.replace('href="' + original + '#', 'href="' + exported + '#')
        (output / destination).write_text(preview, encoding="utf-8")

    # Keep source files and optional public assets; exclude local environment state.
    entries = [
        "index.html", "about.html", "research.html", "updates.html", "styles.css", "favicon.svg", ".nojekyll", "README.md",
        "package.json", ".gitignore", ".github", "scripts", "files", "assets", "CNAME",
    ]
    archive_path = output / "aditi-acharya-website.zip"
    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for entry in entries:
            path = site / entry
            if not path.exists():
                continue
            candidates = sorted(path.rglob("*")) if path.is_dir() else [path]
            for item in candidates:
                if item.is_file() and "__pycache__" not in item.parts:
                    archive.write(item, Path("personal-site") / item.relative_to(site))
    print("Created:")
    for destination in previews.values():
        print(output / destination)
    print(archive_path)


if __name__ == "__main__":
    main()
