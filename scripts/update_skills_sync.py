"""Update the Skills Sync formula from a stable npm release."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess

PREFIX = "https://registry.npmjs.org/@chungwei/skills-sync/-/skills-sync-"
VERSION = re.compile(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}")
URL_LINE = re.compile(rf'^  url "{re.escape(PREFIX)}({VERSION.pattern})\.tgz"$', re.M)
HASH_LINE = re.compile(r'^  sha256 "([0-9a-f]{64})"$', re.M)


def download_hash(url):
    # Retry while a newly published tarball propagates through the registry.
    tarball = subprocess.check_output([
        "curl", "-fsS", "--retry", "5", "--retry-all-errors", "--max-time", "60",
        "--max-filesize", str(32 * 1024 * 1024), url,
    ])
    return hashlib.sha256(tarball).hexdigest()


def update(path, version):
    if not VERSION.fullmatch(version):
        raise ValueError("Expected a stable Skills Sync version")
    content = path.read_text()
    versions = URL_LINE.findall(content)
    hashes = HASH_LINE.findall(content)
    if len(versions) != 1 or len(hashes) != 1:
        raise ValueError("Expected one Skills Sync npm URL and checksum")
    current = versions[0]
    if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
        raise ValueError("Refusing to downgrade Skills Sync")
    url = f"{PREFIX}{version}.tgz"
    digest = download_hash(url)
    if version == current:
        if digest != hashes[0]:
            raise ValueError("Published release checksum changed; manual review required")
        print("Skills Sync is up to date; npm checksum verified.")
        return
    content = URL_LINE.sub(f'  url "{url}"', content)
    path.write_text(HASH_LINE.sub(f'  sha256 "{digest}"', content))
    print(f"Updated Skills Sync to {version}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="Published npm version")
    args = parser.parse_args()
    update(Path(__file__).resolve().parents[1] / "Formula/skills-sync.rb", args.version)
