# Tests

The checked-in CI matrix lists Python 3.11 through 3.14. GitHub currently marks the workflow disabled. The retained reproduction uses Python 3.12. The repository's `.python-version` selects 3.15.2 for local work. The GNN source pin selects v5.2.0 for Python 3.12 through 3.14 and v4.1.0 for Python 3.11 and 3.15. [GNN model contract](../gnn_models.md) · [Research quickstart](../quickstart.md) · [CI workflow](../../.github/workflows/ci.yml)

## Focused check on Python 3.15

Install the locked development and research dependencies from the repository root. Use a clean GNN checkout at the revision printed by the second command. The third command checks the finite-state probability, free-energy, and synthetic sensing APIs. [Upstream GNN source](https://github.com/ActiveInferenceInstitute/Generalized_Notation_Notation)

```bash
uv sync --locked --python 3.15.2 --extra dev --extra research
uv run --locked --no-sync --python 3.15.2 python -c 'from core.gnn import upstream_pin; print(upstream_pin()["revision"])'
GNN_ROOT=/path/to/pinned/gnn MPLBACKEND=Agg uv run --locked --no-sync --python 3.15.2 \
  pytest tests/test_generative_models.py tests/test_free_energy_principle.py \
  tests/test_active_inference.py tests/test_active_sensing.py tests/test_gnn_models.py
uv run --locked --no-sync --python 3.15.2 python scripts/09_validate_documentation.py
```

## Research validation

The full local run on stock Linux x86-64 CPython 3.15.2 passed 633 tests with 94.25% coverage against the 90% gate. All six standalone stages passed, including the default synthetic runs, MathML manuscript generation, and provenance verification. The sdist and wheel built offline, and the unpacked wheel passed an import and GNN model smoke test.

Use the locked development and research extras from the focused setup above, including Linux wheels compatible with CPython 3.15. The local run verified all 26 applicable dependency versions from `uv.lock`, including pandas 3.0.6 and FontTools 4.66.1, and used the GNN v4.1.0 source pin. Run the full suite and standalone pipeline from the repository root with the same `GNN_ROOT`. Choose a fresh output directory for the standalone run.

```bash
GNN_ROOT=/path/to/pinned/gnn MPLBACKEND=Agg uv run --locked --no-sync --python 3.15.2 \
  pytest --cov=src --cov-report=term-missing
GNN_ROOT=/path/to/pinned/gnn MPLBACKEND=Agg uv run --locked --no-sync --python 3.15.2 \
  python scripts/07_analysis_pipeline.py --output-dir /path/to/fresh-results
```

The testing guide lists the manuscript and package checks. Publication PDF and HTML validation uses the separate pinned Template environment. [Testing and validation](../testing_philosophy.md) · [Rendering pipeline](../rendering_pipeline.md)
