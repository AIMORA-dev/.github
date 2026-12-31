# AIMORA public preview

## Unreleased

The public preview connects the [manual](https://aimora-dev.github.io/AIMORAResources/), [switching study](https://aimora-dev.github.io/switching/), [numerical evidence](https://github.com/AIMORA-dev/AIMORA.jl/blob/main/VERIFICATION.md) and [engineering case gallery](https://github.com/AIMORA-dev/AIMORAResources/blob/main/GALLERY.md).

| Component | Preview notes |
| --- | --- |
| Public model API | [Engine](https://github.com/AIMORA-dev/AIMORA.jl/blob/main/CHANGELOG.md) |
| Project, formats and reporting | [Platform](https://github.com/AIMORA-dev/AIMORAPlatform/blob/main/CHANGELOG.md) |
| Examples and documentation | [Resources](https://github.com/AIMORA-dev/AIMORAResources/blob/main/CHANGELOG.md) |
| Client protocol | [Studio](https://github.com/AIMORA-dev/AIMORAStudio/blob/main/CHANGELOG.md) |
| Pinned contributor checkout | [Workspace](https://github.com/AIMORA-dev/AIMORAOpenWorkspace/blob/main/CHANGELOG.md) |

Use the [citation metadata](CITATION.cff) and identify the specific commits used. Each study identifies the revisions used for its checks. [License terms](ACCESS.md) depend on the component. This preview contains no production distribution.

## Compatibility and evidence

| Task | Revisions and environment | Evidence |
| --- | --- | --- |
| Inspect three breaker poles | Notebook and renderer `8788cc8`, resources `5c4c791`, Python 3.12 | [Archive checks and notebook run](https://github.com/AIMORA-dev/.github/actions/runs/53046314998) |
| Run eight worked lessons | Resources `fdfe404`, one analytical circuit and seven saved records | [Documentation build](https://github.com/AIMORA-dev/AIMORAResources/actions/runs/53045349905) |
| Run the standalone inverter | Engine `4748c7f`, resources `5c4c791`, Julia 1.10.14 on Linux | [Five operating points and two step sizes](https://github.com/AIMORA-dev/AIMORA.jl/actions/runs/52977365579) |
| Convert transformer parameters | Engine `0f07e36`, resources `f004f93`, Julia 1.10.14 on Linux | [Six exported matrices, timing and memory](examples/transformers.md) |
| Inspect five saved EMT waveforms | Comparison code `d17ea25`, resources `5c4c791`, Python standard library | [Seven checks, limits and reproduction steps](examples/comparisons.md) |
| Reproduce the contributor environment | Engine `8a5630e`, platform `06e3a39`, resources `90db83d`, Studio `7e6c0d2` | [Workspace instructions and exact pins](https://github.com/AIMORA-dev/AIMORAOpenWorkspace/tree/3aa8705#compatibility) |

Keep the workspace revisions together because its setup scripts depend on the directory layout. These checks cover separate tasks. They do not establish compatibility across arbitrary revisions or qualify a production solver.

## Known limitations

The [public case audit](https://aimora-dev.github.io/AIMORAResources/public-case-run/) covers 14 scripts. Eight produced files. Six stopped during imports. The [case gallery](https://github.com/AIMORA-dev/AIMORAResources/blob/ab04e7b/GALLERY.md#records-under-review) identifies two separate records with unresolved questions about event timing and voltage scaling. The guided lessons can read archived data independently of the original network scripts.
