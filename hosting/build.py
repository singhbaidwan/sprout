"""Build a static Sprout site with the pinned browser Python runtime."""

import argparse
import hashlib
import shutil
import tarfile
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZIP_DEFLATED, ZipFile

from farm.server import ASSETS

ROOT = Path(__file__).resolve().parent.parent
PYODIDE_VERSION = "0.27.7"
PYTHON_VERSION = "3.12.7"
RELEASE = f"pyodide-{PYODIDE_VERSION}.tgz"
DOWNLOADS = {
    RELEASE: (
        f"https://registry.npmjs.org/pyodide/-/{RELEASE}",
        "89d5d952675eb08e11286e52c7238f1248ce71726e896db9703e73bef23dc343",
    ),
    "pyodide-LICENSE": (
        f"https://raw.githubusercontent.com/pyodide/pyodide/{PYODIDE_VERSION}/LICENSE",
        "1f256ecad192880510e84ad60474eab7589218784b9a50bc7ceee34c2b91f1d5",
    ),
    "python-LICENSE": (
        f"https://raw.githubusercontent.com/python/cpython/v{PYTHON_VERSION}/LICENSE",
        "3b2f81fe21d181c499c59a256c8e1968455d6689d269aa85373bfb6af41da3bf",
    ),
}
RUNTIME_FILES = (
    "pyodide.js", "pyodide.asm.js", "pyodide.asm.wasm", "pyodide-lock.json", "python_stdlib.zip",
)


def download(cache, name):
    url, digest = DOWNLOADS[name]
    path = cache / name
    if not path.exists():
        with urlopen(url, timeout=45) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Unexpected checksum for {name}")
        path.write_bytes(data)
    elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected checksum for {path}")
    return path


def build(cache):
    cache.mkdir(parents=True, exist_ok=True)
    release = download(cache, RELEASE)
    licenses = [download(cache, name) for name in DOWNLOADS if name != RELEASE]
    site = ROOT / "dist"
    runtime = site / "runtime"
    runtime.mkdir(parents=True, exist_ok=True)
    for filename, _ in ASSETS.values():
        shutil.copyfile(ROOT / "static" / filename, site / filename)
    for filename in ("transport.js", "python-worker.js"):
        shutil.copyfile(ROOT / "hosting" / filename, site / filename)
    with tarfile.open(release) as archive:
        for name in RUNTIME_FILES:
            with archive.extractfile(f"package/{name}") as source, (runtime / name).open("wb") as destination:
                shutil.copyfileobj(source, destination)
    for license_path in licenses:
        shutil.copyfile(license_path, runtime / license_path.name)
    shutil.copyfile(ROOT / "hosting" / "runtime-notices.txt", runtime / "notices.txt")
    with ZipFile(site / "sprout-python.zip", "w", ZIP_DEFLATED) as archive:
        for directory in ("farm", "examples"):
            for path in sorted((ROOT / directory).glob("*.py")):
                if path.name != "server.py":
                    archive.write(path, path.relative_to(ROOT))
    return site


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=ROOT / ".hosting-cache",
                        help="Download cache for the pinned runtime and license files.")
    print(build(parser.parse_args().cache))
