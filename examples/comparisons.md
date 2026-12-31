# Five archived EMT waveform checks

These comparisons read saved voltages. They measure agreement with ideal circuit
relations on a fixed grid. They neither execute nor qualify the production solver.
Limits are screening thresholds chosen for these files. Each link includes the
case inputs and recorded outputs.

| Case | Samples | Quantity | Absolute error | Limit | Result |
|---|---:|---|---:|---:|---|
| [Series RLC](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/rlc_energization) | 1001 | First peak (pu) | 0.000491642 | 0.002 | Pass |
| [Series RLC](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/rlc_energization) | 1001 | Peak timing (µs) | 3.11529 | 10 | Pass |
| [Bergeron line](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/line_models) | 6 | First crossing (µs) | 0 | 0 | Pass |
| [Bergeron line](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/line_models) | 6 | Maximum load voltage residual (pu) | 1e-09 | 1e-08 | Pass |
| [Switched divider](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/switching_transient) | 6 | Maximum bus residual (pu) | 3.17894e-07 | 1e-06 | Pass |
| [Single phase](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/single_phase_sine_source) | 361 | Maximum voltage residual (pu) | 1e-09 | 1e-08 | Pass |
| [Three phase](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/balanced_three_phase_sine) | 401 | Maximum phase and line residual (pu) | 1.73606e-09 | 1e-08 | Pass |

## Reference calculations

* **RLC.** A unit step drives 1.5811 Ω, 5 mH and 5 µF in series from rest.
  Use α = R/(2L), ω = √(1/(LC) − α²) and v(t) = 1 − exp(−αt)[cos(ωt) + (α/ω)sin(ωt)].
  The predicted first maximum is 1.92444433 pu at 496.885 µs.
  The archive reaches 1.92395269 pu at 500.000 µs.
  **Maximum absolute error across the entire record is 0.0309148 pu** using the original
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

Check out [the comparison code](https://github.com/AIMORA-dev/.github/blob/d17ea2550dc6222fc146f72afcb3769ab88d3971/examples/check_traces.py)
and AIMORAResources at the linked revision in adjacent directories. From the
profile repository run `python3 examples/check_traces.py ../AIMORAResources/AIMORACases/examples/emt`.

[Public run](https://github.com/AIMORA-dev/.github/actions/runs/52980876131) · Python 3.14.4 · Linux-7.0.0-1024-azure-x86_64-with-glibc2.43 · x86_64 · 0.0157 s for CSV reading and comparison only.
Original simulation runtimes and hardware are unknown.
