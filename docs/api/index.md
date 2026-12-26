# API index — active_inference_meta_pragmatic

The repository is verified with Python 3.11 or newer and has no installed console
command; see [package metadata](../../pyproject.toml). Public imports use the
top-level modules below from [`src/`](../../src). Function-level contracts are in
[../api_reference.md](../api_reference.md).

## Package modules

| Unit | Location | Contracts and guides |
| --- | --- | --- |
| `core` | [`src/core`](../../src/core) | [API reference](../api_reference.md#categorical-models), [GNN models](../gnn_models.md) |
| `framework` | [`src/framework`](../../src/framework) | [API reference](../api_reference.md#framework-and-utilities), [architecture](../architecture.md) |
| `analysis` | [`src/analysis`](../../src/analysis) | [API reference](../api_reference.md#statistics), [methods](../methods.md) |
| `visualization` | [`src/visualization`](../../src/visualization) | [Figure readability](../figure_readability.md), [outputs](../output_conventions.md) |
| `utils` | [`src/utils`](../../src/utils) | [API reference](../api_reference.md#documentation-and-publication-integration) |

## Scripts and verification

| Interface | Entry | Documented in |
| --- | --- | --- |
| Research pipeline | `scripts/07_analysis_pipeline.py` | [Developer scripts](../developer/scripts.md), [architecture](../architecture.md) |
| Figure and reference checks | `scripts/06_insert_all_figures.py` | [Developer scripts](../developer/scripts.md), [figure readability](../figure_readability.md) |
| Template rendering | `scripts/08_render_with_template.py --template-root PATH` | [Developer scripts](../developer/scripts.md), [rendering pipeline](../rendering_pipeline.md) |
| Documentation validation | `scripts/09_validate_documentation.py` | [Developer scripts](../developer/scripts.md), [documentation index](../documentation-index.md) |
| Test suite | `tests/` with `pytest --cov=src --cov-report=term-missing` | [Developer tests](../developer/tests.md), [testing philosophy](../testing_philosophy.md) |
