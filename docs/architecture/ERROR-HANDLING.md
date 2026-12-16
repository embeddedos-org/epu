# epu: Error handling

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Error model and codes

The checker in [`tools/profiles.py`](../../tools/profiles.py) defines no exception classes of its own. It reports through three channels: `argparse`'s `parser.error` (usage message on stderr, exit 2), an uncaught `ValueError` raised by `validate()` (traceback on stderr, exit 1) and normal completion (exit 0). The exit codes below were observed in local runs at 0ce7ee5 (Python 3.15.0) and on a scratch copy of the tree with deliberately changed profiles and an extra file; the repository itself was not modified.

| Condition | Raised by | Message | Exit code | Unit test |
| --- | --- | --- | --- | --- |
| All twelve profiles valid | `main()` | `Validated 12 profiles` | 0 | `test_reference` (for `validate()` on `g1-32`) |
| Missing or unexpected JSON file anywhere under `configs/` (the search is recursive, so a nested extra file also fails) | `parser.error` in `main()` | `missing or unexpected profiles {...}` | 2 | None |
| Unknown profile argument | `parser.error` in `main()` | `unknown profile` | 2 | None |
| `id` or `tier` mismatch | `validate()` | `<name> identity or tier mismatch` | 1 (uncaught `ValueError`) | `test_wrong_generation` |
| `cores` missing, not an object, or classes not exactly `cpu`, `rt`, `dsp`, `ai` | `validate()` | `<name> invalid core classes` | 1 | None |
| Count not an `int` (a JSON `true` is rejected), not positive, or not a whole multiple of the tile size | `validate()` | `<name> invalid <class> tile allocation` | 1 | `test_partial_tile_with_correct_total` |
| Sum differs from the roadmap total | `validate()` | `<name> expected <total> cores` | 1 | `test_wrong_total` |
| Malformed JSON | `json.loads` | `JSONDecodeError` traceback | 1 | None |
| Top-level JSON value is not an object | `data.get` in `validate()` | `AttributeError` traceback | 1 | None |

The checker stops at the first invalid profile, in roadmap order. `revision` and `status` are not checked.

There are no EC17 status or error codes because epu has no runtime component.

```mermaid
flowchart TD
  A["start main()"] --> B{"file set equals roadmap?"}
  B -->|"no"| E2["argparse error: exit 2"]
  B -->|"yes"| C{"profile argument known?"}
  C -->|"no"| E2
  C -->|"yes"| D["load and validate each profile in roadmap order"]
  D -->|"ValueError, JSONDecodeError or AttributeError"| E1["traceback: exit 1"]
  D -->|"all valid"| OK["Validated 12 profiles: exit 0"]
```

## Timeouts and retries

None. The checker reads twelve small local files. The CI job sets no `timeout-minutes` and no retry ([`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml)), so the GitHub default job limit applies.

## Pass, fail and not run (ADR-208)

- Pass: exit 0 from both CI steps. It means the twelve profiles are structurally consistent with `ROADMAP` and `TILES`, nothing more. [`design.md`](design.md) and the root [`README.md`](../../README.md) state that a passing check provides no timing, area or silicon evidence.
- Fail: any non-zero exit from either step.
- Not run: if the first step fails, the second does not run and GitHub shows it as skipped; no step uses `continue-on-error` or `|| true` ([`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml)), consistent with ADR-208 decision 5.
- ADR-208 decision 3 for future lanes: an unexpected timeout, missing tool, skipped step, stale bytes or stub is never a pass, and a pass in one evidence dimension (host checks) is never borrowed for another (simulation, hardware).

## Recovery and rollback

Profiles are plain files in Git; recovery is a revert. [`CONTRIBUTING.md`](../../CONTRIBUTING.md) asks that a mix change also updates the README matrix and that a new target adds a `ROADMAP` entry. A profile file and `ROADMAP` that disagree are caught by the file-set and total checks; the README matrix is not checked.

The G1-32 reference path in [`design.md`](design.md) describes the intended runtime fault behaviour: DSP features carry a sequence number and an expiry time; the real-time controller rejects stale or invalid results, retains control of physical outputs and keeps running when AI workers stall; network availability is outside the control deadline. This matches ADR-207 decision 1 (the controller owns its outputs when the gateway, network or model is lost) and the negative acceptance of flow F01 and flow F04 ("reject invalid/stale", "deny invalid handles and stale completion"), but it is a design statement only; no code implements it.

## Logging

The checker prints to stdout and lets Python print usage errors and tracebacks to stderr. CI keeps the job log under GitHub's default retention; no logs or artifacts are uploaded.

## Current state

Errors are reported by exit code and message only. No structured result or receipt is produced.

## Target state (v10.2.1)

- Future verification lanes (RTL simulation, FPGA, benchmarks) record ADR-208 result values (pass, fail, blocked, not run, unsupported, cancelled), execution completeness and expected versus unexpected timeout in EC06 receipts (EI28).
- A future HSI states error and errata semantics as EC04 requires ("unknown rev; access, range and cache ownership failures" are its negative tests).
- The runtime fault behaviour in [`design.md`](design.md) is verified against ADR-207 and the flow-matrix negative acceptance before any claim is made about it.

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| The research-only label (`"status": "proposed"`, `"revision": "R0.1"`) is present in all twelve profiles, but the checker does not assert it | [`tools/profiles.py`](../../tools/profiles.py) `validate()` checks `id`, `tier` and `cores`; [`configs/gen1/g1-32.json`](../../configs/gen1/g1-32.json); adoption map action "keeps a research-only label" | [epu#4](https://github.com/embeddedos-org/epu/issues/4) (key adoption action) |
| No typed result record for the checker or tests | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml); ADR-208 decision 2 | [epu#5](https://github.com/embeddedos-org/epu/issues/5); EI28 ([.github#61](https://github.com/embeddedos-org/.github/issues/61)) |
