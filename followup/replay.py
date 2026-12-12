"""Run the follow-up suites in a fresh copy of the tracked distribution."""

from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
pairs = (line.split("  ", 1) for line in (root / "SHA256SUMS").read_text().splitlines())
expected = {Path(name): digest for digest, name in pairs}


def compare(path):
    for name, digest in expected.items():
        if sha256((path / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Digest mismatch for {name}")


def main():
    if sys.argv[1:] not in ([], ["--lean"]):
        raise SystemExit("Usage: python3 -B replay.py [--lean]")
    if any(p.is_absolute() or ".." in p.parts for p in expected):
        raise ValueError("Unexpected path in manifest")
    compare(root)
    with TemporaryDirectory(
        prefix="coverage-", dir=os.environ.get("REPLAY_TMPDIR")
    ) as folder:
        work = Path(folder)
        for name in expected:
            (work / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / name, work / name)
        note = work / "followup"
        for test, log in [
            ("test_gate", "gate"),
            ("test_base", "base"),
            ("test_six", "six"),
            ("test_triangle", "triangle"),
            ("extra", "extra"),
            ("verify", "tests"),
        ]:
            seen = subprocess.check_output(
                [sys.executable, "-B", test + ".py"], cwd=note
            )
            if seen != (note / (log + ".log")).read_bytes():
                raise ValueError(f"Results differ for {test}")
            print(f"Reproduced {test}", flush=True)
        if "--lean" in sys.argv:
            subprocess.run(["sh", "check.sh"], cwd=note, check=True)
        compare(work)
        print(f"All {len(expected)} payload hashes match.")


if __name__ == "__main__":
    main()
