# Changelog

All notable changes to `active_inference_meta_pragmatic` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). New software
versions use [calendar versioning](docs/guides/versioning-and-releases.md).

## [Unreleased]

## [2026.12.31] (planned)

### Changed

- Align the software, manuscript configuration and deposit metadata with
  the planned version. Preserve the 1.0.0 preprint DOI, the 1.0.1 software
  release and the earlier research outputs with their original manifests.

### Fixed

- Keep rankings and Holm-adjusted comparisons available when a pairwise
  t-test has zero variance (#37). Exact constants no longer produce spurious
  significance from floating-point roundoff. ANOVA reports missing values
  when all groups are constant.
- Read the standalone HTML title and byline from YAML so the preview keeps
  the manuscript identity with either quoted or unquoted values.

## [1.0.1] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
