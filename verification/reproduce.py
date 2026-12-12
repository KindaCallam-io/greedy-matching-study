"""Replay a release in a temporary directory, leaving the original unchanged."""
import argparse
from hashlib import sha256
from pathlib import Path
import os
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--full", action="store_true",
                     help="include the independent suite and full clique census")
    cli.add_argument("--node", action="store_true", help="run the demo checks with Node")
    cli.add_argument("--lean", action="store_true", help="rebuild proofs, including Nanoda")
    args = cli.parse_args()
    source = Path(__file__).resolve().parents[1]
    files = {}
    for line in (source / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        p = Path(name)
        if p.is_absolute() or ".." in p.parts or p in files:
            raise ValueError(f"Invalid manifest entry {name}")
        files[p] = digest

    def compare(root):
        for p, expected in files.items():
            if sha256((root / p).read_bytes()).hexdigest() != expected:
                raise ValueError(f"Checksum mismatch for {p}")

    with TemporaryDirectory(prefix="matching-replay-", dir=os.environ.get("REPLAY_TMPDIR")) as folder:
        work = Path(folder)
        for p in files:
            (work / p).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / p, work / p)
        compare(work)

        def run(*command, log=None):
            output = subprocess.check_output(command, cwd=work, text=True, encoding="utf-8")
            print(output, end="", flush=True)
            if log and output != (work / log).read_text(encoding="utf-8"):
                raise ValueError(f"Results differ from {log}")

        run(sys.executable, "-B", "demo.py", "--export", "examples")
        run(sys.executable, "-B", "verify.py", log="verification/tests.log")
        if args.full:
            run(sys.executable, "-B", "adversarial.py", "--full",
                log="verification/adversarial.log")
        if args.node:
            run("node", "verification/replay-test.cjs")
        if args.lean:
            run("sh", "verification/check.sh")
        compare(work)
        print(f"Replay matched all {len(files)} manifest entries.")


if __name__ == "__main__":
    main()
