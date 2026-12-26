# API documentation maintenance

Follow the [documentation guidance](../AGENTS.md) and keep the [API
reference](../api_reference.md) as the function-level contract. Verify each
public name against the package `__all__` exports in [`src/`](../../src) and the
source module before changing this index. Installed imports use top-level
packages (`core`, `framework`, `analysis`, `visualization`, `utils`); repository
scripts are checkout tools, not installed console entry points.

Keep this directory limited to documentation. Update
[`docs/README.md`](../README.md) and the
[documentation index](../documentation-index.md) when adding or moving API
pages, and run `python scripts/09_validate_documentation.py` after editing
links. Preserve the distinction between implemented interfaces, heuristic
illustrations, retained synthetic evidence and publication metadata.
