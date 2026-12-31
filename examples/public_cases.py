"""Audit catalog execution without a licensed backend on a clean Linux runner."""
import os
import subprocess
import tempfile
import tomllib
from pathlib import Path

resources = Path("AIMORAResources").resolve()
engine = Path("AIMORA.jl").resolve()
catalog = resources / "AIMORACases/examples/catalog.toml"
entries = tomllib.loads(catalog.read_text())["case"]
public = [case for case in entries if case["requires_solver"] is False]
assert public and len({c["id"] for c in public}) == len(public)


def commit(path):
    return subprocess.check_output(["git", "-C", path, "rev-parse", "HEAD"], text=True).strip()


version = subprocess.check_output(["julia", "--version"], text=True).strip()
run = os.environ.get("GITHUB_RUN_ID", "")
root = f"https://github.com/AIMORA-dev/AIMORAResources/tree/{commit(resources)}/AIMORACases"
env = dict(os.environ, AIMORA_ENGINE_PATH=str(engine),
           JULIA_LOAD_PATH=f"@:{resources / 'AIMORAReferenceModels'}:@stdlib")
lines = [f"""# Public case execution record

[GitHub Actions run](https://github.com/AIMORA-dev/.github/actions/runs/{run}) · Ubuntu x86-64 · {version}

[Engine](https://github.com/AIMORA-dev/AIMORA.jl/tree/{commit(engine)}) · [Case catalog]({root}/examples/catalog.toml)

The runner started each of the {len(public)} cases marked as public in a separate process
with an empty output folder. Completion means exit code zero and at least one saved file.
The check covers execution only. The licensed network solver was absent.

| Case and input | Result | Files |
| --- | --- | ---: |"""]
failed = []
for case in public:
    script = resources / "AIMORACases" / case["entrypoint"]
    assert script.is_file() and script.resolve().is_relative_to(resources)
    with tempfile.TemporaryDirectory() as dest:
        try:
            result = subprocess.run(["julia", "--startup-file=no", f"--project={engine}", script, dest],
                                    cwd=script.parent, env=env, timeout=100, check=False)
            files = sum(1 for p in Path(dest).rglob("*") if p.is_file() and p.stat().st_size)
            ok = result.returncode == 0 and files > 0
        except subprocess.TimeoutExpired:
            ok, files = False, 0
        if not ok:
            failed.append(case["id"])
        status = "Completed" if ok else "Needs review"
        lines.append(f"| [`{case['id']}`]({root}/{Path(case['entrypoint']).parent}) | {status} | {files} |")
Path("public-cases.md").write_text("\n".join(lines)+"\n")
if failed:
    raise SystemExit("Check these cases: " + ", ".join(failed))
