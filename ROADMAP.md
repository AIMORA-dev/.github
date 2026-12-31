# Public roadmap

These are priorities for review. No delivery dates or future capabilities are guaranteed.

| Priority | What an external reviewer should be able to verify |
| --- | --- |
| Improve public examples | Resolve the six import failures in the [public run report](https://aimora-dev.github.io/AIMORAResources/public-case-run/) and document which network cases run with the public installation. |
| Extend switching studies | Record breaker currents and a longer voltage trace for [Case 0007](https://aimora-dev.github.io/switching/) to examine current interruption and the next crest on pole A. |
| Expand transient benchmarks | Pair each [archived network case](https://github.com/AIMORA-dev/AIMORAResources/blob/main/GALLERY.md) with a clearly identified independent solution, matching units and an error criterion set before comparison. |
| Prepare public releases | Record tested package combinations, publish release notes, and archive tagged public versions after review. |
| Improve access | Document installation and support for licensed users while keeping the public examples reproducible on their own. |

## Independent review

Contributors can check a case without access to the production solver. Select a published trace and report the case revision, channel name, units, time window, reference equation or measurement, and discrepancy. A reproduction on a different operating system is also useful. State whether the result was simulated, measured or computed from a reference equation.

[Open a discussion](https://github.com/AIMORA-dev/AIMORA.jl/discussions) for study proposals. Send reproducible defects to the relevant repository and remove confidential data first.
