# Verification — compliance-active_inference_meta_pragmatic

Run these checks from a clean checkout:

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Versioning | `tests/test_release_metadata.py` compares the planned version across metadata, the lock and the package, and verifies the archive identifiers |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
