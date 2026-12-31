"""Public archive checks. Run with the AIMORACases/examples directory as argument."""
import csv
import math
import os
import platform
import sys
import time
from pathlib import Path

start = time.perf_counter()
root = Path(sys.argv[1])
base = "https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/"
classic = "classic_emtp/"


def trace(folder, n, dt):
    path, = (root / folder / "outputs").glob("*timeseries.csv")
    with path.open() as stream:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(stream)]
    if len(rows) != n or any(not all(map(math.isfinite, r.values())) or
                             abs(r["time_s"] - i*dt) > 1e-12 for i, r in enumerate(rows)):
        raise ValueError(f"Invalid record or time grid in {path}")
    return rows


bank = classic + "case0007_capacitor_bank_recovery_voltage"
rows = trace(bank, 1001, 50e-6)
print(f"""# Reading the switching and surge records

## [Capacitor bank recovery voltage]({base}{bank})

The deck specifies 1 ms for each opening. The table reports the first sample
where the absolute pole voltage exceeds 0.001 pu. That threshold identifies
visible voltage separation. It cannot determine the instant of current extinction.
The sampling interval is 50 µs over 50 ms.

| Pole | First separation (ms) | Peak magnitude (pu) | Time of peak (ms) | Maximum voltage identity error (pu) |
| --- | ---: | ---: | ---: | ---: |""")
residuals = []
for i, phase in enumerate("ABC", 1):
    key = f"switch_voltage_switch_fixed_{i}_pu"
    first = next(r["time_s"] for r in rows if abs(r[key]) > .001)
    peak = max(rows, key=lambda r: abs(r[key]))
    error = max(abs(r[f"BUS  {phase}_v_pu"] - r[f"BANK {phase}_v_pu"] - r[key]) for r in rows)
    residuals.append(error)
    print(f"| {phase} | {first*1000:.2f} | {abs(peak[key]):.8f} | {peak['time_s']*1000:.2f} | {error:.4g} |")

surge = classic + "case0012_lightning_tower_surge"
rows = trace(surge, 589, 10.2e-9)
key = "switch_voltage_switch_fixed_1_pu"
peak = max(rows, key=lambda r: abs(r[key]))
residuals.append(max(abs(r["T1-GW_v_pu"] - r["T1-PH_v_pu"] - r[key]) for r in rows))
print(f"""
For each phase the reported switch voltage should equal bus voltage minus
bank voltage. This tests channel orientation and export consistency.

## [Tower impulse]({base}{surge})

The signed T1 ground wire to phase voltage at the largest absolute excursion
is **{peak[key]:.7g} pu at {peak['time_s']*1e6:.4f} µs**. Across 589 samples at
10.2 ns the maximum difference between the switch channel and the two node
voltages subtracted independently is {residuals[-1]:.4g} pu. The archive ends
at 5.9976 µs. The check covers the stored interval only.

The four voltage identities use a 1e-8 pu tolerance for CSV rounding.
They cannot establish agreement with a measured impulse or breaker model.
""")

discharge = classic + "case0002_parallel_rlc_discharge"
rows = trace(discharge, 1001, 10e-6)
alpha = 1/(2*632.46*5e-6)
w = math.sqrt(1/(.005*5e-6) - alpha**2)


def reference(t):
    x = max(t-.0005, 0)
    return math.exp(-alpha*x)*(math.cos(w*x) - alpha/w*math.sin(w*x))


errors = [r["CAP_v_pu"]-reference(r["time_s"]) for r in rows]
idx = max(range(len(rows)), key=lambda i: abs(errors[i]))
first = next(r for r in rows if abs(r["CAP_v_pu"]-1) > 1e-6)
print(f"""## [Parallel RLC discharge]({base}{discharge})

A capacitor initially at 1 pu is connected at 0.5 ms to a parallel 632.46 Ω
resistor and 5 mH inductor with zero initial current. Capacitance is 5 µF.
For elapsed time x after closure, use α = 1/(2RC), ω = √(1/(LC) − α²) and
v(x) = exp(−αx)[cos(ωx) − (α/ω)sin(ωx)]. The initial slope is −1/(RC).

| Quantity | Value |
| --- | ---: |
| First recorded departure from 1 pu above 1e-6 pu | {first['time_s']*1000:.3f} ms |
| Maximum absolute error | {abs(errors[idx]):.7g} pu |
| Time of maximum absolute error | {rows[idx]['time_s']*1000:.3f} ms |
| RMS error | {math.sqrt(sum(e*e for e in errors)/len(rows)):.7g} pu |

The comparison includes all 1,001 samples from 0 to 10 ms in 10 µs steps.
It preserves the deck time without fitting a delay. Review the event convention
before attributing differences to integration error. No acceptance criterion
has been assigned to this comparison.

## Reproduce

Run `python3 network_checks.py /path/to/AIMORAResources/AIMORACases/examples`
with the revision linked above and [this script](https://github.com/AIMORA-dev/.github/blob/{os.getenv('GITHUB_SHA','main')}/examples/network_checks.py).
[Public run](https://github.com/AIMORA-dev/.github/actions/runs/{os.getenv('GITHUB_RUN_ID','')}) used
Python {platform.python_version()} on {platform.system()} {platform.machine()}.
CSV processing and calculations took {time.perf_counter()-start:.4f} s.
The original solver hardware and wall time are unknown.""")
if max(residuals) > 1e-8:
    sys.exit("Voltage channels disagree")
