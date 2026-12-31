"""Recalculate elementary reference quantities for the archived EMT CSV files."""
import csv
import os
import platform
import sys
import time
from pathlib import Path
from math import sin, cos, pi, sqrt, exp, isfinite

root = Path(sys.argv[1])
start = time.perf_counter()
failed = []
print("""# Five archived EMT waveform checks

These comparisons read saved voltages. They measure agreement with ideal circuit
relations on a fixed grid. They neither execute nor qualify the production solver.
Limits are screening thresholds chosen for these files. Each link includes the
case inputs and recorded outputs.

| Case | Samples | Quantity | Absolute error | Limit | Result |
|---|---:|---|---:|---:|---|""")


def read(case, filename, count, dt):
    path = root / case / "outputs" / (filename + ".csv")
    with path.open() as stream:
        rows = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream)]
    if len(rows) != count or any(abs(row["time_s"] - i*dt) > 1e-12
                                 or not all(map(isfinite, row.values()))
                                 for i, row in enumerate(rows)):
        raise ValueError(f"{path}: invalid grid or samples")
    return rows


def report(label, metric, error, limit):
    url = "https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/"
    if error > limit:
        failed.append(metric)
    status = "Pass" if error <= limit else "Review"
    print(f"| [{label}]({url}{case}) | {len(data)} | {metric} | {error:.6g} | {limit:g} | {status} |")


case = "rlc_energization"
data = read(case, case+"_timeseries", 1001, 10e-6)
alpha = 1.5811/(2*0.005)
w = sqrt(1/(0.005*5e-6)-alpha**2)


def capacitor(t):
    return 1-exp(-alpha*t)*(cos(w*t)+alpha/w*sin(w*t))


peak = max(data, key=lambda row: row["CAP_v_pu"])
tp = pi/w
full = max(abs(row["CAP_v_pu"]-capacitor(row["time_s"])) for row in data)
report("Series RLC", "First peak (pu)", abs(peak["CAP_v_pu"]-capacitor(tp)), .002)
report("Series RLC", "Peak timing (µs)", abs(peak["time_s"]-tp)*1e6, 10)

case = "line_models"
data = read(case, "bergeron_line_trace", 6, 20e-6)
arrival = next(row["time_s"] for row in data if row["load_v_pu"] > .5)
report("Bergeron line", "First crossing (µs)", abs(arrival-40e-6)*1e6, 0)
report("Bergeron line", "Maximum load voltage residual (pu)",
       max(abs(row["load_v_pu"]-int(i >= 2)) for i, row in enumerate(data)), 1e-8)

case = "switching_transient"
data = read(case, case+"_timeseries", 6, 20e-6)
report("Switched divider", "Maximum bus residual (pu)",
       max(abs(row[key]-value) for i, row in enumerate(data) if i != 2
           for key, value in zip(("BUS2_v_pu", "BUS3_v_pu"),
                                 [(0, 0), (.5, 0), (0, 0), *[(1/3, 1/3)]*3][i])), 1e-6)

case = "single_phase_sine_source"
data = read(case, "single_phase_sine", 361, 1/21600)
report("Single phase", "Maximum voltage residual (pu)",
       max(abs(row["phase_a_voltage_pu"]-sin(120*pi*row["time_s"])) for row in data), 1e-8)

case = "balanced_three_phase_sine"
data = read(case, "balanced_three_phase", 401, 50e-6)
errors = []
for row in data:
    a, b, c = (sin(100*pi*row["time_s"]+shift) for shift in (0, -2*pi/3, 2*pi/3))
    keys = "phase_a_v_pu phase_b_v_pu phase_c_v_pu v_ab_pu v_bc_pu v_ca_pu".split()
    errors.extend(abs(row[k]-v) for k, v in zip(keys, (a, b, c, a-b, b-c, c-a)))
report("Three phase", "Maximum phase and line residual (pu)", max(errors), 1e-8)

print(f"""
## Reference calculations

* **RLC.** A unit step drives 1.5811 Ω, 5 mH and 5 µF in series from rest.
  Use α = R/(2L), ω = √(1/(LC) − α²) and v(t) = 1 − exp(−αt)[cos(ωt) + (α/ω)sin(ωt)].
  The predicted first maximum is {capacitor(tp):.8f} pu at {tp*1e6:.3f} µs.
  The archive reaches {peak['CAP_v_pu']:.8f} pu at {peak['time_s']*1e6:.3f} µs.
  **Maximum absolute error across the entire record is {full:.6g} pu** using the original
  timestamps without alignment. The peak checks alone cannot establish waveform accuracy.
* **Line.** A matched unit step reaches the load after 40 µs. The grid resolves
  arrivals only every 20 µs. The crossing test checks the first sample above 0.5 pu.
* **Divider.** Both buses start at zero. With equal resistors, the ideal voltages
  are (½, 0) before closure and (⅓, ⅓) afterward. The 40 µs event sample retains
  the earlier state and is excluded. The next sample is at 60 µs.
* **Sources.** Compare with a unit sine at 60 Hz and three unit sines at 50 Hz
  with shifts of 0°, −120° and +120°. Line voltages are A−B, B−C and C−A.
  Finite source impedance can produce small departures from the ideal sine.

## Reproduction

Check out [the comparison code](https://github.com/AIMORA-dev/.github/blob/{os.getenv('GITHUB_SHA','main')}/examples/check_traces.py)
and AIMORAResources at the linked revision in adjacent directories. From the
profile repository run `python3 examples/check_traces.py ../AIMORAResources/AIMORACases/examples/emt`.

[Public run](https://github.com/AIMORA-dev/.github/actions/runs/{os.getenv('GITHUB_RUN_ID','')}) · Python {platform.python_version()} · {platform.platform()} · {platform.machine()} · {time.perf_counter()-start:.4f} s for CSV reading and comparison only.
Original simulation runtimes and hardware are unknown.
""")
sys.exit(bool(failed))
