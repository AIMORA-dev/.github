"""Run three public transformer examples and check the exported matrices."""
import csv
import math
import os
import platform
import subprocess
from pathlib import Path

cases = Path("AIMORAResources/AIMORACases/examples/transformer_parameters")
out = Path("results")
out.mkdir(exist_ok=True)
julia = subprocess.check_output(["julia", "--version"], text=True).strip()
cpu = next(s.split(":", 1)[1].strip() for s in Path("/proc/cpuinfo").read_text().splitlines()
           if s.startswith("model name"))
ref = "f004f9376be2ce1535ce08f109f6118e5bb05a5e"
engine = "0f07e36b57f20a8eb5ae110a2c427380ad755c7d"
run = os.environ.get("GITHUB_RUN_ID", "")
url = "https://github.com/AIMORA-dev/AIMORAResources/tree/" + ref + "/AIMORACases/examples/transformer_parameters/"
lines = [f"""# Transformer parameter calculations

The public engineering package converts transformer data to winding matrices.
These tests cover parameter conversion. They do not measure energization current or core saturation.

[Public run](https://github.com/AIMORA-dev/.github/actions/runs/{run}) · {julia} · {platform.system()} {platform.machine()} · {cpu}

| Inputs and calculation | Entries | Largest scaled difference | Wall time (s) | Peak RSS (KiB) |
| --- | ---: | ---: | ---: | ---: |"""]


def matrix(file):
    with file.open() as stream:
        header, *rows = csv.reader(stream)
    n = len(rows)
    assert n > 0 and len(header) == n + 1 and all(len(r) == n + 1 for r in rows)
    return header, [r[0] for r in rows], [[complex(v.replace("im", "j")) for v in r[1:]] for r in rows]


for name, title in [("two_winding_short_circuit", "Short-circuit test"),
                    ("saturable_two_winding", "Magnetizing branch"),
                    ("multiphase_sequence_tests", "Sequence tests")]:
    folder = cases / name
    dest = out / name
    dest.mkdir(exist_ok=True)
    stats = dest / "usage.txt"
    subprocess.run(["/usr/bin/time", "-f", "%e %M", "-o", str(stats), "julia", "--startup-file=no",
                    "--project=AIMORA.jl", str(folder / "run.jl"), str(dest.resolve())], check=True)
    time_s, rss = stats.read_text().split()
    errors = []
    original = sorted((folder / "outputs").glob("*.csv"))
    assert len(original) == 2
    for path in original:
        cols, rows, expected = matrix(path)
        keys, labels, actual = matrix(dest / path.name)
        assert (cols, rows) == (keys, labels)
        for i, row in enumerate(actual):
            for j, value in enumerate(row):
                old = expected[i][j]
                assert math.isfinite(abs(value)) and math.isfinite(abs(old))
                errors.append(abs(value-old)/max(1, abs(old)))
                assert abs(value-actual[j][i]) <= 1e-8*max(1, abs(value))
    assert max(errors) <= 1e-8
    lines.append(f"| [{title}]({url}{name}) | {len(errors)} | {max(errors):.6g} | {time_s} | {rss} |")

lines.append(f"""
## Method

The first case uses a 132/33 kV, 100 MVA pair with 420 kW loss and 10.5% impedance.
The second uses 1.2 Wb-turn and 0.5 A to define the magnetizing branch at 60 Hz.
The third uses positive- and zero-sequence tests on 230/69 kV windings.
Each case link contains the complete inputs, settings and stored matrices.

For each CSV element use |new − stored| / max(1, |stored|) in the file's stated units.
The limit is 1e-8 for each entry and for the corresponding scaled symmetry check.
This measures repeatability at CSV precision. The stored results come from the same
software family. Independent equipment measurements would be needed for physical validation.

Wall time and maximum resident memory cover a fresh Julia process including loading,
compilation, calculation and file export. Each case ran once after environment setup.
These timings describe this runner only.

## Reproduce

Place [AIMORA.jl](https://github.com/AIMORA-dev/AIMORA.jl/tree/{engine}) and
[AIMORAResources](https://github.com/AIMORA-dev/AIMORAResources/tree/{ref}) at the linked revisions
beside a checkout of [the script](https://github.com/AIMORA-dev/.github/blob/{os.getenv('GITHUB_SHA','main')}/examples/transformers.py)
named `profile`. From their parent directory on Linux with GNU time, Python 3 and Julia 1.10, run

```sh
julia --project=AIMORA.jl -e 'using Pkg; Pkg.instantiate()'
python3 profile/examples/transformers.py
```

Open `results/report.md` and the corresponding subfolders for the regenerated matrices.""")
(out / "report.md").write_text("\n".join(lines)+"\n")
