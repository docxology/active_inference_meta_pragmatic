# API reference

The installable package exposes five top-level public modules under [`src/`](../../src):
`core`, `framework`, `analysis`, `visualization`, and `utils`. The wheel requires
Python 3.11 or newer and declares no installed console command; see
[package metadata](../../pyproject.toml). The function-level contracts live in the
[API reference guide](../api_reference.md), and [index.md](index.md) maps each
surface, script and developer guide.

## Package surfaces

| Module | Public surface | Where to read the contracts |
| --- | --- | --- |
| [`core`](../../src/core) | Categorical `GenerativeModel`, `ActiveInferenceFramework`, free-energy and simulation primitives, GNN import/serialization | [API reference](../api_reference.md#categorical-models), [GNN models](../gnn_models.md) |
| [`framework`](../../src/framework) | `QuadrantFramework`, `MetaCognitiveSystem`, `ModelerPerspective`, `CognitiveSecurityAnalyzer` | [API reference](../api_reference.md#framework-and-utilities), [architecture](../architecture.md) |
| [`analysis`](../../src/analysis) | Synthetic data generation, statistics, validation, executed experiments and research pipeline | [API reference](../api_reference.md#statistics), [methods](../methods.md) |
| [`visualization`](../../src/visualization) | Publication figure engines, graphical abstract and figure registries | [Figure readability](../figure_readability.md), [outputs](../output_conventions.md) |
| [`utils`](../../src/utils) | Validation errors, logging, manuscript validation, provenance and template rendering | [API reference](../api_reference.md#documentation-and-publication-integration) |

The installable package is standalone numerical and framework code. Educational
framework and security outputs are explicitly heuristic or illustrative where the
[API reference](../api_reference.md) says so; retained empirical evidence is bounded
to the synthetic tasks in the [methods guide](../methods.md).

## Scripts and research workflow

Repository-level scripts are not packaged console entry points. Their inputs, outputs
and commands are documented in [developer script entry points](../developer/scripts.md):
`01_generate_quadrant_matrix.py` through `05_generate_security_figures.py` create
educational illustrations, `06_insert_all_figures.py` validates references and figures,
`07_analysis_pipeline.py` reproduces the retained research workflow,
`08_render_with_template.py` renders through the pinned external template checkout, and
`09_validate_documentation.py` checks the documentation hub and local links.

## Developer references

- [Developer guides](../developer/README.md): source packages, scripts, utilities and tests.
- [Architecture](../architecture.md): package boundaries, workflow and retained evidence.
- [Testing](../developer/tests.md) and [testing philosophy](../testing_philosophy.md): supported interpreters and checks.
- [Quickstart](../quickstart.md) and [troubleshooting](../troubleshooting.md): setup and failure diagnosis.
