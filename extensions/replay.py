"""Check the application examples in a fresh copy of the distribution."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="all atlas inputs through seven vertices")
    parser.add_argument("--lean", action="store_true", help="check the five-cycle lemma in Lean")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    files = {}
    for line in (root / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        p = Path(name)
        if p.is_absolute() or ".." in p.parts or p in files:
            raise ValueError(f"Invalid manifest entry {p}")
        files[p] = digest

    def check(folder):
        for p, digest in files.items():
            if sha256((folder / p).read_bytes()).hexdigest() != digest:
                raise ValueError(f"Checksum mismatch for {p}")

    check(root)
    with TemporaryDirectory(prefix="applications-", dir=os.environ.get("REPLAY_TMPDIR")) as folder:
        work = Path(folder)
        for p in files:
            (work / p).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / p, work / p)
        base = work / "extensions"
        for suite in ("complement", "transfer", "normal"):
            target = suite
            cmd = [sys.executable, "-B", "test_" + suite + ".py"]
            if suite == "normal" and args.full:
                target += "-full"
                cmd.append("--full")
            if suite == "complement":
                cmd.append("--export")
            log = subprocess.check_output(cmd, cwd=base, text=True)
            if log != (base / (target + ".log")).read_text():
                raise ValueError(f"Different result for {suite}")
            print(log, end="", flush=True)
        if args.lean:
            lean = shutil.which("lean") or str(Path.home() / ".elan" / "bin" / "lean")
            for proof in ("Cycle.lean", "Normality.lean"):
                subprocess.run([lean, "../extensions/" + proof], cwd=work / "followup", check=True)
        check(work)
        print(f"Verified {len(files)} distribution files.")


if __name__ == "__main__":
    main()
