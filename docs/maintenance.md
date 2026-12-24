# active_inference_meta_pragmatic — canonical backlog

Open, owner-local work only. Completed work belongs in [the changelog](changelog.md) and Git history.

## Workflowz review — 2026-11-10

- [ ] **AIMP-001 — P2. Complete hosted Python 3.15.2 research qualification.** The locked local run on stock Linux x86-64 CPython 3.15.2 passed 633 tests with 94.25% coverage, all six standalone stages, and the manuscript, documentation, and package checks. Hosted CI remains disabled and its checked-in matrix lists Python 3.11 through 3.14. The recorded research environment uses Python 3.12. Before changing that recorded environment, exercise Python 3.15.2 in hosted CI and verify the research edition with its pinned inputs. Maintain the Python 3.11 package floor and the separate pinned Template interpreter. See the [developer tests](developer/tests.md) and [testing and validation](testing_philosophy.md).

- [x] **AIMP-002 — P2. Report unavailable skewness and excess kurtosis as `None`.** Descriptive and per-algorithm statistics preserve each usable estimate, including genuine zero skewness. The 41 statistical tests passed on stock CPython 3.14.10 and 3.15.2, covering two-point and constant samples, numerical failures, and defined moments. See the [statistics API](api_reference.md#statistics) and [implementation](../src/analysis/statistical_analysis.py).

- [x] **AIMP-003 — P3: Remove the superseded automatic manuscript insertion path.** Deleted `src/utils/markdown_integration.py` and its dedicated test module, removed the `utils.MarkdownIntegration` export, and updated utility guidance. Explicit authored figure placement remains authoritative, and the provenance manifest records no entry for the removed files.
