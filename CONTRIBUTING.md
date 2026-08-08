# Contributing to AIMORA

Thank you for helping improve AIMORA. Start by identifying the repository that owns the change:

- engine APIs and open models: `AIMORA.jl`;
- examples and benchmark inputs: `AIMORACases.jl`;
- equipment data and study facets: `AIMORACatalogs.jl`;
- public documentation: `AIMORADocs`;
- historical reference wrapper or portability: `BPAEMTPReference.jl`.

Use Discussions for design questions or proposals that cross repository boundaries. Use an issue in the owning repository for reproducible defects.

Before a pull request:

1. Keep the change focused and document scientific assumptions, units, bases, provenance, and limitations.
2. Add the smallest test or runnable example that demonstrates the behavior.
3. Run the checks documented by the owning repository.
4. Do not include proprietary source, private evidence, credentials, manufacturer data without redistribution rights, or generated outputs.
5. Explain what changed, why it is correct, and how it was verified.

Scientific parity claims require executable evidence at matching variables, stages, units, mutation order, and tolerances. Synthetic tests may validate a contract but must not be presented as historical equivalence.

## Contribution licence

By submitting a contribution, you certify that you have the right to provide it and agree that you retain your copyright while granting Ahmed Elkholy a perpetual, worldwide, irrevocable, nonexclusive, royalty-free right to use, reproduce, modify, distribute, sublicense, and offer the contribution under this repository's PolyForm Noncommercial terms and under separately negotiated commercial agreements. Clearly identified third-party material is accepted only with compatible written redistribution and commercial-use rights; submitting it does not override its original licence.
