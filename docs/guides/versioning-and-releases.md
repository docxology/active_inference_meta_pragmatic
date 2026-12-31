# Versioning and releases

The planned software version is **2026.12.31**. Use `YYYY.MM.DD` for new
development, with an optional numeric suffix for another version on the
same day. The date in this identifier does not announce a release.

Keep `pyproject.toml`, the editable entry in `uv.lock`, `core.__version__`,
the top level of `CITATION.cff`, `codemeta.json`, `.zenodo.json` and the
manuscript configuration aligned with the planned changelog entry. The
root Zenodo file describes software in development. Leave publication dates
unset until a release is authorized.

## Historical records

- The [1.0.0 preprint](https://doi.org/10.5281/zenodo.23397453) was archived
  on 2026-10-15. Its [tagged deposit metadata](https://github.com/docxology/active_inference_meta_pragmatic/blob/eadfa2f030ea068df7ebdddc341829f20b85c713/.zenodo.json)
  and [publication receipt](../release_v1.0.0.md) identify the research archive.
  This is the preferred citation in `CITATION.cff`.
- The [1.0.1 software release](../releases/v1.0.1.md) dates to 2026-12-26.
  Its [maintained preprint metadata](https://github.com/docxology/active_inference_meta_pragmatic/blob/b52a0e494ab1b563db7ad36f2ea45164f74b2096/.zenodo.json)
  still names 1.0.0. It has different bytes from the earlier tagged copy.
- The tracked [research snapshot](https://github.com/docxology/active_inference_meta_pragmatic/tree/1354553f95fa11078d6e5f8b84161cd434414ce1/results)
  predates calendar versioning. Its source digests describe the run that
  produced those files. Preserve its numerical data, figures, reader and
  manifests together. For new work, run the full [rendering workflow](../rendering_pipeline.md)
  in a disposable copy and refresh the research manifest after rendering.

Before release, run the [verification checks](../verification.md), prepare
release notes under `docs/releases/` and obtain explicit maintainer
authorization for a tag or deposit. Preserve existing tags and DOIs.
