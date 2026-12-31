# Reading the switching and surge records

## [Capacitor bank recovery voltage](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/classic_emtp/case0007_capacitor_bank_recovery_voltage)

The deck specifies 1 ms for each opening. The table reports the first sample
where the absolute pole voltage exceeds 0.001 pu. That threshold identifies
visible voltage separation. It cannot determine the instant of current extinction.
The sampling interval is 50 µs over 50 ms.

| Pole | First separation (ms) | Peak magnitude (pu) | Time of peak (ms) | Maximum voltage identity error (pu) |
| --- | ---: | ---: | ---: | ---: |
| A | 7.05 | 1.88090762 | 50.00 | 5e-12 |
| B | 7.05 | 1.85059292 | 30.55 | 5e-12 |
| C | 2.90 | 2.51503658 | 44.45 | 9e-12 |

For each phase the reported switch voltage should equal bus voltage minus
bank voltage. This tests channel orientation and export consistency.

## [Tower impulse](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/classic_emtp/case0012_lightning_tower_surge)

The signed T1 ground wire to phase voltage at the largest absolute excursion
is **-34.52588 pu at 0.9996 µs**. Across 589 samples at
10.2 ns the maximum difference between the switch channel and the two node
voltages subtracted independently is 1e-10 pu. The archive ends
at 5.9976 µs. The check covers the stored interval only.

The four voltage identities use a 1e-8 pu tolerance for CSV rounding.
They cannot establish agreement with a measured impulse or breaker model.

## [Parallel RLC discharge](https://github.com/AIMORA-dev/AIMORAResources/tree/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/classic_emtp/case0002_parallel_rlc_discharge)

A capacitor initially at 1 pu is connected at 0.5 ms to a parallel 632.46 Ω
resistor and 5 mH inductor with zero initial current. Capacitance is 5 µF.
For elapsed time x after closure, use α = 1/(2RC), ω = √(1/(LC) − α²) and
v(x) = exp(−αx)[cos(ωx) − (α/ω)sin(ωx)]. The initial slope is −1/(RC).

| Quantity | Value |
| --- | ---: |
| First recorded departure from 1 pu above 1e-6 pu | 0.520 ms |
| Maximum absolute error | 0.09175925 pu |
| Time of maximum absolute error | 0.750 ms |
| RMS error | 0.03897517 pu |

The comparison includes all 1,001 samples from 0 to 10 ms in 10 µs steps.
It preserves the deck time without fitting a delay. Review the event convention
before attributing differences to integration error. No acceptance criterion
has been assigned to this comparison.

## Reproduce

Run `python3 network_checks.py /path/to/AIMORAResources/AIMORACases/examples`
with the revision linked above and [this script](https://github.com/AIMORA-dev/.github/blob/ce8c57904a19b4555e6f6e9271927f3cdc40294b/examples/network_checks.py).
[Public run](https://github.com/AIMORA-dev/.github/actions/runs/52983667103) used
Python 3.14.4 on Linux x86_64.
CSV processing and calculations took 0.0139 s.
The original solver hardware and wall time are unknown.
