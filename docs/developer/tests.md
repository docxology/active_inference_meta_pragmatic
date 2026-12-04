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

Use `MPLBACKEND=Agg uv run pytest --cov=src --cov-report=term-missing` in the selected locked environment with its matching `GNN_ROOT`. The repository coverage gate is 90%. Tests exercise real computations and temporary files, including exact support, soft evidence, asymmetric transitions, paired statistics, and manuscript inputs. The testing guide lists the reproduction, manuscript, and package checks required alongside coverage. [Testing and validation](../testing_philosophy.md)

Use the separate pinned Template environment to check publication PDF and HTML outputs. [Rendering pipeline](../rendering_pipeline.md)
