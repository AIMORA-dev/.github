# AIMORA

![AIMORA — Electromagnetic transients in Julia](https://raw.githubusercontent.com/AIMORA-dev/.github/main/profile/aimora.svg)

[**Read the manual**](https://aimora-dev.github.io/AIMORAResources/) · [Explore cases](https://github.com/AIMORA-dev/AIMORAResources/tree/main/AIMORACases/examples) · [Compare reference models](https://github.com/AIMORA-dev/AIMORAResources/tree/main/AIMORAReferenceModels/src) · [Discussions](https://github.com/AIMORA-dev/AIMORA.jl/discussions)

AIMORA is a Julia platform for studying power systems. Explore how an inverter responds to a change in power demand, inspect electromagnetic transient (EMT) cases, or compare models with independent calculations.

## Start with a grid-following inverter

The public Julia package includes an average-value inverter model. At 50 ms, the active power reference rises from 0.45 to 0.85 per unit. The reactive power reference stays at 0.10 per unit.

![Input settings for the public inverter example. Active power steps at 50 ms and reactive power remains constant.](https://raw.githubusercontent.com/AIMORA-dev/.github/main/profile/inverter.svg)

<details>
<summary><strong>Try the 150 ms example in Julia</strong> · No private solver required</summary>

```julia
using Pkg
Pkg.add(url = "https://github.com/AIMORA-dev/AIMORA.jl")

using AIMORA
samples = AIMORA.Inverter.simulate_inverter()
AIMORA.Inverter.inverter_summary(samples)
```

Compare the final active and reactive power with the input references above. The model represents average behavior and excludes switching ripple.

[View the model and its assumptions](https://github.com/AIMORA-dev/AIMORA.jl/blob/main/src/models/inverter.jl)

</details>

## Choose a starting point

| I want to… | Start here |
| --- | --- |
| Explore the Julia API and public models | [AIMORA.jl](https://github.com/AIMORA-dev/AIMORA.jl) |
| Find example networks, equipment data and independent checks | [AIMORAResources](https://github.com/AIMORA-dev/AIMORAResources) |
| Work with project files, diagrams and reports | [AIMORAPlatform](https://github.com/AIMORA-dev/AIMORAPlatform) |
| Inspect the client protocol | [AIMORAStudio](https://github.com/AIMORA-dev/AIMORAStudio) |
| Set up the public repositories together | [AIMORAOpenWorkspace](https://github.com/AIMORA-dev/AIMORAOpenWorkspace) |

Check each [case entry](https://github.com/AIMORA-dev/AIMORAResources/blob/main/AIMORACases/examples/catalog.toml) for solver requirements. Some public cases provide inputs for studies that require the private solver.

## Private solver access

The production solver source stays private. We plan to deliver the compiled Windows DLL directly to licensed users. There will be no public solver download.

| Use | Access |
| --- | --- |
| **Noncommercial research** | Free after you [notify us](mailto:ahmed_elkholy@f-eng.tanta.edu.eg?subject=AIMORA%20research%20notification). Please include your name, affiliation if applicable, and a short description of the study. |
| **Industry** | A paid license is required. [Contact us for terms](mailto:ahmed_elkholy@f-eng.tanta.edu.eg?subject=AIMORA%20industry%20license). |

For joint academic and industry projects, [describe the intended use](mailto:ahmed_elkholy@f-eng.tanta.edu.eg?subject=AIMORA%20joint%20project) so we can clarify the applicable terms.

These access arrangements cover the private solver only. Public packages, datasets and third-party materials retain their own licenses and notices.

---

**AIMORA** · Analytical Integration for Multiphase Overvoltage and Response Analysis
[Community support](https://github.com/AIMORA-dev/.github/blob/main/SUPPORT.md) · [Report a security concern privately](https://github.com/AIMORA-dev/.github/blob/main/SECURITY.md)
