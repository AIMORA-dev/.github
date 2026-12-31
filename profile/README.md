# AIMORA

![AIMORA waveform cover](https://raw.githubusercontent.com/AIMORA-dev/.github/main/profile/waveform.png)

AIMORA is a **power system simulation platform** for electromagnetic transient studies. Model electrical networks, schedule switching events and examine how voltages and currents change across equipment.

**[Explore a switching study](https://aimora-dev.github.io/switching/)** · [Documentation](https://aimora-dev.github.io/AIMORAResources/) · [Case library](https://aimora-dev.github.io/AIMORAResources/generated/case-library/) · [Access and licensing](https://github.com/AIMORA-dev/.github/blob/main/ACCESS.md)

## Capacitor bank switching

Which breaker pole sees the highest recovery voltage? In Case 0007, all three poles receive an opening command at 1 ms. The bank retains charge as the supply voltage swings. **Pole C reaches 2.515 pu at 44.45 ms.**

<p align="center">
  <a href="https://aimora-dev.github.io/switching/"><img src="https://aimora-dev.github.io/AIMORAResources/generated/breaker-voltage.svg" width="610" alt="Archived simulation of voltages across poles A, B and C over 50 milliseconds. Pole C has the largest positive crest."></a>
</p>

[Replay the archived simulation](https://aimora-dev.github.io/switching/) in your browser, or [open the notebook](https://github.com/AIMORA-dev/.github/blob/main/examples/Switching.ipynb) to see how the recording window affects the peak you find.

## Engineering studies

| Study | Explore |
| --- | --- |
| [Surges and insulation](https://aimora-dev.github.io/AIMORAResources/generated/tower-surge/) | Find the voltage across a tower insulator during a lightning strike on a 230 kV line. |
| [Lines and cables](https://aimora-dev.github.io/AIMORAResources/generated/cable-scan/) | Follow the change in cable impedance with frequency. |
| [Switching transients](https://aimora-dev.github.io/AIMORAResources/generated/rlc-step/) | Change the resistance in a series RLC circuit and plot the capacitor voltage. |
| [Transformers and reactors](https://aimora-dev.github.io/AIMORAResources/transformer-reactor-hierarchy/) | Choose a model using the available winding and terminal test data. |
| [Protection](https://aimora-dev.github.io/AIMORAResources/emt-protection-breaker/) | Trace a trip signal from relay measurements to breaker operation. |

[All worked examples](https://aimora-dev.github.io/AIMORAResources/example-catalog/) · [Study availability](https://aimora-dev.github.io/AIMORAResources/generated/availability/) · [Engineering records](https://aimora-dev.github.io/AIMORAResources/benchmark-guide/)

## Working with AIMORA

[Set up a project](https://github.com/AIMORA-dev/AIMORA.jl#set-up-a-project) · [API reference](https://aimora-dev.github.io/AIMORAResources/api/) · [Discuss a study](https://github.com/AIMORA-dev/AIMORA.jl/discussions) · [First contributions](https://github.com/AIMORA-dev/AIMORAResources/labels/good%20first%20issue) · [Get help](https://github.com/AIMORA-dev/.github/blob/main/SUPPORT.md)

<details>
<summary><strong>Platform architecture and repositories</strong></summary>

```mermaid
flowchart LR
    A["Network model"] --> B["Study setup"]
    C["Event schedule"] --> B
    B --> D["Calculation"]
    D --> E["Waveforms and reports"]
```

| Repository | Purpose |
| --- | --- |
| [AIMORAResources](https://github.com/AIMORA-dev/AIMORAResources) | Network cases, equipment catalogs, reference calculations and the manual |
| [AIMORA.jl](https://github.com/AIMORA-dev/AIMORA.jl) | Network models, study configuration and results |
| [AIMORAPlatform](https://github.com/AIMORA-dev/AIMORAPlatform) | Project files, network diagrams, data exchange and reports |
| [AIMORAStudio](https://github.com/AIMORA-dev/AIMORAStudio) | Message definitions for client applications |
| [AIMORAOpenWorkspace](https://github.com/AIMORA-dev/AIMORAOpenWorkspace) | Pinned component versions for contributors |
| [Website](https://github.com/AIMORA-dev/aimora-dev.github.io) | Platform overview and interactive studies |
| [Community](https://github.com/AIMORA-dev/.github) | Contribution guides, licensing and public example checks |

[Architecture reference](https://aimora-dev.github.io/AIMORAResources/architecture-reference/) · [Contribution guide](https://github.com/AIMORA-dev/.github/blob/main/CONTRIBUTING.md) · [Security policy](https://github.com/AIMORA-dev/.github/blob/main/SECURITY.md)

</details>

[Roadmap](https://github.com/AIMORA-dev/.github/blob/main/ROADMAP.md) · [Release notes and compatibility](https://github.com/AIMORA-dev/.github/blob/main/CHANGELOG.md) · [Cite AIMORA](https://github.com/AIMORA-dev/.github/blob/main/CITATION.cff)

AIMORA was launched by [Ahmed Elkholy](https://github.com/ahmelkholy) and [Mohamed Numira](https://github.com/MohamedNumair). [Website](https://aimora-dev.github.io/) · [LinkedIn](https://www.linkedin.com/company/aimora-dev/)

## Contact us

[Apply for a research license](https://aimora-access.ahmelkholy.workers.dev/research) with your university email. Approved noncommercial research is free. Industry access requires confirmed payment. [View licensing terms](https://github.com/AIMORA-dev/.github/blob/main/ACCESS.md). Use [AIMORA Center](https://aimora-access.ahmelkholy.workers.dev/contact) for access, licensing or research collaboration.
