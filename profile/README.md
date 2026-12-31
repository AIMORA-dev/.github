# AIMORA

![AIMORA · Power system simulation](https://raw.githubusercontent.com/AIMORA-dev/.github/main/profile/waveform.png)

AIMORA is a **power system simulation platform** for electromagnetic transient studies. Engineers use network models, equipment data and operating sequences to investigate switching events, surge propagation and the response of electrical equipment.

[Platform overview](https://aimora-dev.github.io/) · [Documentation](https://aimora-dev.github.io/AIMORAResources/) · [Examples](https://aimora-dev.github.io/AIMORAResources/example-catalog/) · [Case library](https://aimora-dev.github.io/AIMORAResources/generated/case-library/) · [Getting started](https://aimora-dev.github.io/AIMORAResources/getting-started/) · [Licensing](https://github.com/AIMORA-dev/.github/blob/main/ACCESS.md)

## Capacitor bank switching

Which breaker pole sees the highest voltage after disconnection? In [Case 0007](https://aimora-dev.github.io/AIMORAResources/generated/breaker-voltage/), pole C reaches **2.515 pu at 44.45 ms**. Inspect the archived waveforms and calculate the peak on each pole from the [sample data](https://aimora-dev.github.io/AIMORAResources/generated/classic_case0007_capacitor_bank_recovery_voltage_timeseries.csv).

## Applications

| Area | Engineering tasks |
| --- | --- |
| [Electromagnetic transients](https://aimora-dev.github.io/AIMORAResources/studies/) | Set initial conditions, schedule events and record instantaneous voltages and currents. |
| [Lines and cables](https://aimora-dev.github.io/AIMORAResources/wideband-line-parameters/) | Determine electrical parameters from conductor geometry over a frequency range. |
| [Transformers and reactors](https://aimora-dev.github.io/AIMORAResources/transformer-reactor-hierarchy/) | Represent winding connections, coupling and terminal behavior. |
| [Switching and protection](https://aimora-dev.github.io/AIMORAResources/emt-protection-breaker/) | Trace relay logic and breaker operation through an event sequence. |
| [Surges and insulation](https://aimora-dev.github.io/AIMORAResources/surge-insulation-platform/) | Examine travelling waves and voltage stress across equipment terminals. |

[Study availability](https://aimora-dev.github.io/AIMORAResources/generated/availability/) · [Equipment models](https://aimora-dev.github.io/AIMORAResources/model-reference/) · [Results and reporting](https://aimora-dev.github.io/AIMORAResources/results-and-reporting/)

## Inside the platform

```mermaid
flowchart LR
    A["Network and equipment data"] --> B["Study setup"]
    C["Event schedule"] --> B
    B --> D["Calculation"]
    D --> E["Waveforms and reports"]
```

[Platform architecture](https://aimora-dev.github.io/AIMORAResources/architecture-reference/)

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

Email [ahm_elkholy@outlook.com](mailto:ahm_elkholy@outlook.com) for research access, industry licensing or collaboration.

Production access is free for noncommercial research after notification. Industry use requires a paid agreement. See the [access guide](https://github.com/AIMORA-dev/.github/blob/main/ACCESS.md) for what to include and the license terms for each public component.

[Discuss a study](https://github.com/AIMORA-dev/AIMORA.jl/discussions) · [Contribute a case](https://github.com/AIMORA-dev/AIMORAResources/blob/main/CONTRIBUTING.md) · [Report a security concern](https://github.com/AIMORA-dev/.github/blob/main/SECURITY.md)
