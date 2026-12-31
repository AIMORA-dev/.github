# Transformer parameter calculations

The public engineering package converts transformer data to winding matrices.
These tests cover parameter conversion. They do not measure energization current or core saturation.

[Public run](https://github.com/AIMORA-dev/.github/actions/runs/53042811839) · julia version 1.10.14 · Linux x86_64 · AMD EPYC 9V74 80-Core Processor

| Inputs and calculation | Entries | Largest scaled difference | Wall time (s) | Peak RSS (KiB) |
| --- | ---: | ---: | ---: | ---: |
| [Short-circuit test](https://github.com/AIMORA-dev/AIMORAResources/tree/f004f9376be2ce1535ce08f109f6118e5bb05a5e/AIMORACases/examples/transformer_parameters/two_winding_short_circuit) | 8 | 0 | 4.37 | 376276 |
| [Magnetizing branch](https://github.com/AIMORA-dev/AIMORAResources/tree/f004f9376be2ce1535ce08f109f6118e5bb05a5e/AIMORACases/examples/transformer_parameters/saturable_two_winding) | 8 | 0 | 2.61 | 392684 |
| [Sequence tests](https://github.com/AIMORA-dev/AIMORAResources/tree/f004f9376be2ce1535ce08f109f6118e5bb05a5e/AIMORACases/examples/transformer_parameters/multiphase_sequence_tests) | 72 | 0 | 8.76 | 449160 |

## Method

The first case uses a 132/33 kV, 100 MVA pair with 420 kW loss and 10.5% impedance.
The second uses 1.2 Wb-turn and 0.5 A to define the magnetizing branch at 60 Hz.
The third uses positive- and zero-sequence tests on 230/69 kV windings.
Each case link contains the complete inputs, settings and stored matrices.

For each CSV element use |new − stored| / max(1, |stored|) in the file's stated units.
The limit is 1e-8 for each entry and for the corresponding scaled symmetry check.
This measures repeatability at CSV precision. The stored results come from the same
software family. Independent equipment measurements would be needed for physical validation.

Wall time and maximum resident memory cover a fresh Julia process including loading,
compilation, calculation and file export. Each case ran once after environment setup.
These timings describe this runner only.

## Reproduce

Place [AIMORA.jl](https://github.com/AIMORA-dev/AIMORA.jl/tree/0f07e36b57f20a8eb5ae110a2c427380ad755c7d) and
[AIMORAResources](https://github.com/AIMORA-dev/AIMORAResources/tree/f004f9376be2ce1535ce08f109f6118e5bb05a5e) at the linked revisions
beside a checkout of [the script](https://github.com/AIMORA-dev/.github/blob/1495124e0d6c58837dcb53a8e0f257680f32e19c/examples/transformers.py)
named `profile`. From their parent directory on Linux with GNU time, Python 3 and Julia 1.10, run

```sh
julia --project=AIMORA.jl -e 'using Pkg; Pkg.instantiate()'
python3 profile/examples/transformers.py
```

Open `results/report.md` and the corresponding subfolders for the regenerated matrices.
