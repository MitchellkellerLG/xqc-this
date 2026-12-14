"""Run reviewed checks against a fixed list. This is not a sandbox."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate key: {key}")
        obj[key] = value
    return obj


def check(spec, run):
    if not isinstance(spec, dict):
        raise ValueError("missing check")
    if set(spec) == {"file", "sha256"}:
        path = Path(spec["file"])
        if not path.is_file():
            raise ValueError("missing file")
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        return {"output": digest, "bytes": len(data),
                "pass": bool(data.strip()) and digest == spec["sha256"]}
    if set(spec) != {"argv", "expect"}:
        raise ValueError("need file + sha256 or argv + expect")
    args, expect = spec["argv"], spec["expect"]
    if not (isinstance(args, list) and args and
            all(isinstance(a, str) and a.strip() for a in args)
            and isinstance(expect, str) and expect.strip()):
        raise ValueError("empty command or expected text")
    if not run:
        raise ValueError("review commands first, then pass --run")
    if (Path(args[0]).stem.lower() in {"echo", "printf", "true"} or
            any(expect in arg for arg in args[1:])):
        raise ValueError("a self-report is not proof")
    proc = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                          timeout=30, text=True, errors="replace")
    return {"exit": proc.returncode, "output": proc.stdout, "error": proc.stderr,
            "pass": proc.returncode == 0 and expect in proc.stdout.splitlines()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("claims", type=Path)
    parser.add_argument("checks", type=Path)
    parser.add_argument("--run", action="store_true", help="execute trusted commands")
    opts = parser.parse_args()
    report = {"pass": False, "results": []}
    try:
        names = [s.strip() for s in opts.claims.read_text(encoding="utf8").splitlines()]
        checks = json.loads(opts.checks.read_text(encoding="utf8"), object_pairs_hook=unique)
        if not names or not all(names) or len(set(names)) != len(names):
            raise ValueError("claims must be nonempty and unique")
        if not isinstance(checks, dict) or set(checks) - set(names):
            raise ValueError("unexpected checks")
        report["claims"] = names
        for name in names:
            row = {"claim": name, "check": checks.get(name), "pass": False}
            try:
                row.update(check(row["check"], opts.run))
            except subprocess.TimeoutExpired as exc:
                row.update(error="timeout", output=(exc.stdout or b"").decode(errors="replace"),
                           stderr=(exc.stderr or b"").decode(errors="replace"))
            except (OSError, TypeError, ValueError) as exc:
                row["error"] = str(exc)
            report["results"].append(row)
            print("PASS" if row["pass"] else "FAIL", name)
        report["pass"] = all(row["pass"] for row in report["results"])
    except (OSError, ValueError) as exc:
        report["error"] = str(exc)
        print("FAIL", exc, file=sys.stderr)
    path = Path(tempfile.mkdtemp(prefix="proof-", dir=".")) / "receipt.json"
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf8")
    print(path.relative_to(Path.cwd()) if path.is_absolute() else path)
    return 0 if report["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
