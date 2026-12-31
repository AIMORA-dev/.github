# AIMORA public preview

## Unreleased

The public preview connects the [manual](https://aimora-dev.github.io/AIMORAResources/), [inverter exercise](examples/Inverter.ipynb), [numerical evidence](https://github.com/AIMORA-dev/AIMORA.jl/blob/main/VERIFICATION.md) and [engineering case gallery](https://github.com/AIMORA-dev/AIMORAResources/blob/main/GALLERY.md).

| Component | Preview notes |
| --- | --- |
| Public model API | [Engine](https://github.com/AIMORA-dev/AIMORA.jl/blob/main/CHANGELOG.md) |
| Project, formats and reporting | [Platform](https://github.com/AIMORA-dev/AIMORAPlatform/blob/main/CHANGELOG.md) |
| Examples and documentation | [Resources](https://github.com/AIMORA-dev/AIMORAResources/blob/main/CHANGELOG.md) |
| Client protocol | [Studio](https://github.com/AIMORA-dev/AIMORAStudio/blob/main/CHANGELOG.md) |
| Pinned contributor checkout | [Workspace](https://github.com/AIMORA-dev/AIMORAOpenWorkspace/blob/main/CHANGELOG.md) |

Use the [citation metadata](CITATION.cff) and identify the specific commits used. The pinned contributor checkout and the standalone inverter comparison use different revisions. [License terms](ACCESS.md) depend on the component. This preview contains no production distribution.

## Compatibility and evidence

| Task | Revisions and environment | Evidence |
| --- | --- | --- |
| Run the standalone inverter | Engine `4748c7f`, resources `5c4c791`, Julia 1.10.14 on Linux | [Five operating points and two step sizes](https://github.com/AIMORA-dev/AIMORA.jl/actions/runs/52977365579) |
| Convert transformer parameters | Engine `0f07e36`, resources `f004f93`, Julia 1.10.14 on Linux | [Six exported matrices, timing and memory](examples/transformers.md) |
| Inspect five saved EMT waveforms | Comparison code `d17ea25`, resources `5c4c791`, Python standard library | [Seven checks, limits and reproduction steps](examples/comparisons.md) |
| Reproduce the contributor environment | Engine `8a5630e`, platform `06e3a39`, resources `90db83d`, Studio `7e6c0d2` | [Workspace instructions and exact pins](https://github.com/AIMORA-dev/AIMORAOpenWorkspace/tree/3aa8705#compatibility) |

Keep the workspace revisions together because its setup scripts depend on the directory layout. These checks cover separate tasks. They do not establish compatibility across arbitrary revisions or qualify a production solver.
