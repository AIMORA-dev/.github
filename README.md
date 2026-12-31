# AIMORA community

[Organization profile](profile/README.md) · [Engineering manual](https://aimora-dev.github.io/AIMORAResources/) · [Access and licensing](ACCESS.md)

AIMORA is a power system simulation platform. This repository maintains the public profile and shared guidance for contributors.

| I need to… | Where to go |
| --- | --- |
| Discuss a model or propose a study | [Engineering discussions](https://github.com/AIMORA-dev/AIMORA.jl/discussions) |
| Report a reproducible problem | [Support guide](SUPPORT.md) |
| Submit documentation, a test or a model | [Contribution guide](CONTRIBUTING.md) |
| Report a security issue privately | [Security policy](SECURITY.md) |

The profile diagrams show the [public inverter model](https://github.com/AIMORA-dev/AIMORA.jl/blob/4748c7fa8559fd1da5111065f556172cf211e33a/src/models/inverter.jl) and selected samples from the [archived power trace](https://github.com/AIMORA-dev/AIMORAResources/blob/5c4c791d6bc0278a43962ff109e6b8f85cad67f0/AIMORACases/examples/emt/inverter/outputs/inverter_timeseries.csv). Keep the units, axis ranges and revision links with the figures when updating them.

## Licence

This repository's AIMORA-authored content is distributed under the PolyForm Noncommercial License 1.0.0. Research, education, personal study, public-interest noncommercial use, and other purposes permitted by that licence are free; commercial use requires a separate written agreement with Ahmed Elkholy <ahmed_elkholy@f-eng.tanta.edu.eg>. There is no licence key, activation, telemetry, or technical feature restriction. Clearly identified third-party material retains its own terms, and copies received under an earlier licence retain those prior grants.

## Public teaching material

[Inverter notebook](examples/Inverter.ipynb) · [Short demonstration](examples/inverter.mp4) · [LinkedIn company page](https://www.linkedin.com/company/aimora-dev/)

The [media workflow](.github/workflows/waveforms.yml) renders two kinds of material. The decorative banner layers phase-shifted traces from the balanced source example and changes their envelopes for the composition. It carries no quantitative meaning. The video plots actual recorded active power and its command from 49 to 60 ms in the public inverter study. Playback is slowed down. The axis shows simulation time.
