# AIMORA

![AIMORA · Power system simulation](https://raw.githubusercontent.com/AIMORA-dev/.github/main/profile/waveform.png)

AIMORA is a **power system simulation platform** for studying how electrical networks respond to switching, faults and changes in converter controls. Engineers can define a network, vary the operating conditions and compare voltage, current and power waveforms across cases.

[Website](https://aimora-dev.github.io/) · [Engineering manual](https://aimora-dev.github.io/AIMORAResources/) · [First simulation](https://aimora-dev.github.io/AIMORAResources/getting-started/) · [Case gallery](https://github.com/AIMORA-dev/AIMORAResources/blob/main/GALLERY.md) · [Access and licensing](https://github.com/AIMORA-dev/.github/blob/main/ACCESS.md)

## How does a grid-following inverter respond to a power step?

At 50 ms, the controller raises its active power setpoint from 0.45 to 0.85 pu. The simulated output peaks at **0.86531 pu at 51.30 ms** and settles toward the new setpoint. Reactive power stays at 0.10 pu.

![Simulated active power and setpoint, with a second view showing the overshoot and decay on an expanded vertical scale.](https://raw.githubusercontent.com/AIMORA-dev/.github/main/profile/response.svg)

[Watch the 11-second response](https://raw.githubusercontent.com/AIMORA-dev/.github/main/examples/inverter.mp4) · [Open the notebook](https://github.com/AIMORA-dev/.github/blob/main/examples/Inverter.ipynb) · [Check the numerical error](https://github.com/AIMORA-dev/AIMORA.jl/blob/main/VERIFICATION.md)

*Selected samples from the [recorded waveform](https://github.com/AIMORA-dev/AIMORAResources/blob/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/inverter/outputs/inverter_timeseries.csv). The two panels use different scales. The model represents average converter behavior on a balanced grid and excludes switching ripple.*

<details>
<summary><strong>Reproduce the example with the public package</strong></summary>

Run these commands in Julia 1.10 or later. No production license is needed for this example under the public package's noncommercial terms.

```julia
using Pkg
Pkg.activate(; temp=true)
Pkg.add(url="https://github.com/AIMORA-dev/AIMORA.jl", rev="4748c7fa8559fd1da5111065f556172cf211e33a")
using AIMORA
samples = AIMORA.Inverter.simulate_inverter()
AIMORA.Inverter.write_inverter_csv(joinpath(pwd(), "inverter.csv"), samples)
AIMORA.Inverter.inverter_summary(samples)
```

The 150 ms record contains 7,501 samples at 20 µs intervals. Compare columns `p_pu` and `p_ref_pu` against `time_s`. The [public verification run](https://github.com/AIMORA-dev/AIMORA.jl/actions/runs/52977365579) also compares five operating conditions with a closed-form solution at two time steps.

</details>

## Engineering studies

| Engineering question | Study material |
| --- | --- |
| How high does the capacitor voltage rise during energization? | [Series RLC step](https://github.com/AIMORA-dev/AIMORAResources/tree/main/AIMORACases/examples/classic_emtp/case0001_series_rlc_step) |
| What voltage appears across a breaker after interruption? | [Capacitor bank recovery voltage](https://github.com/AIMORA-dev/AIMORAResources/tree/main/AIMORACases/examples/classic_emtp/case0007_capacitor_bank_recovery_voltage) |
| How does a surge propagate through a tower and its connected lines? | [Lightning impulse](https://github.com/AIMORA-dev/AIMORAResources/tree/main/AIMORACases/examples/classic_emtp/case0012_lightning_tower_surge) |

The [five archived waveform checks](https://github.com/AIMORA-dev/.github/blob/main/examples/comparisons.md) compare recorded voltages with circuit equations. The public library includes input files, recorded outputs and reference calculations. Repeating a network simulation may require the production solver. Check the [study guide](https://aimora-dev.github.io/AIMORAResources/study-reference/) for supported models, assumptions and limits.

## Inside the platform

| Repository | What you will find |
| --- | --- |
| [AIMORA.jl](https://github.com/AIMORA-dev/AIMORA.jl) | Study setup, equipment models, validation and results |
| [AIMORAResources](https://github.com/AIMORA-dev/AIMORAResources) | Network cases, equipment data, independent calculations and documentation |
| [AIMORAPlatform](https://github.com/AIMORA-dev/AIMORAPlatform) | Project files, network diagrams, service interfaces and reports |
| [AIMORAStudio](https://github.com/AIMORA-dev/AIMORAStudio) | Message format for client applications |
| [AIMORAOpenWorkspace](https://github.com/AIMORA-dev/AIMORAOpenWorkspace) | A pinned set of public repositories for contributors |

## About AIMORA

AIMORA was launched by [Ahmed Elkholy](https://github.com/ahmelkholy) and [Mohamed Numira](https://github.com/MohamedNumair). [Follow AIMORA on LinkedIn](https://www.linkedin.com/company/aimora-dev/)

[Roadmap](https://github.com/AIMORA-dev/.github/blob/main/ROADMAP.md) · [First contributions](https://github.com/AIMORA-dev/AIMORAResources/labels/good%20first%20issue) · [Release notes and compatibility](https://github.com/AIMORA-dev/.github/blob/main/CHANGELOG.md) · [Citation](https://github.com/AIMORA-dev/.github/blob/main/CITATION.cff)

## Contact us

Email [ahmed_elkholy@f-eng.tanta.edu.eg](mailto:ahmed_elkholy@f-eng.tanta.edu.eg) for research access, industry licensing or collaboration.

Production access is free for noncommercial research after notification. Industry use requires a paid agreement. See the [access guide](https://github.com/AIMORA-dev/.github/blob/main/ACCESS.md) for what to include and the license terms for each public component.

[Discuss a study](https://github.com/AIMORA-dev/AIMORA.jl/discussions) · [Contribute a case](https://github.com/AIMORA-dev/AIMORAResources/blob/main/CONTRIBUTING.md) · [Report a security concern](https://github.com/AIMORA-dev/.github/blob/main/SECURITY.md)
