# epu: Execution flow

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Entry points

| Entry point | Command | Defined in |
| --- | --- | --- |
| Validate all profiles | `python3 tools/profiles.py` | [`tools/profiles.py`](../../tools/profiles.py) `main()` |
| Validate all, print one | `python3 tools/profiles.py g1-32` | [`tools/profiles.py`](../../tools/profiles.py) `main()` |
| Unit tests | `python3 -m unittest discover -s verification` | [`verification/test_profiles.py`](../../verification/test_profiles.py) |
| CI | Push or pull request | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) |

There is no boot path, service or library consumed by another repository.

## Main sequence diagrams

Checker run:

```mermaid
sequenceDiagram
  participant U as User or CI
  participant M as profiles.py main()
  participant FS as configs/
  participant V as validate()
  U->>M: python3 tools/profiles.py [profile]
  M->>M: build expected paths from ROADMAP
  M->>FS: rglob *.json
  alt missing or unexpected file
    M-->>U: argparse error, exit 2
  else unknown profile argument
    M-->>U: argparse error, exit 2
  else file set matches
    loop each of 12 profiles
      M->>FS: read and json.loads
      M->>V: validate(data, name, tier, total)
      alt invalid
        V-->>U: ValueError, exit 1
      else valid
        V-->>M: tile counts
        M-->>U: print line (all, or the selected profile)
      end
    end
    M-->>U: Validated 12 profiles, exit 0
  end
```

CI run:

```mermaid
sequenceDiagram
  participant GH as GitHub (push or pull_request)
  participant R as ubuntu-latest runner
  GH->>R: start job validate (contents: read)
  R->>R: actions/checkout@v4
  R->>R: python3 tools/profiles.py
  R->>R: python3 -m unittest discover -s verification
  R-->>GH: job status
```

All twelve profiles are validated even when a single profile is named, as the README states ([`README.md`](../../README.md), "Quick start").

## Build, test and release flow

- Build: none; the repository has nothing to compile.
- Test: the two commands above, in the single job `validate` of [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml), triggered on every push and pull request.
- Release: no `release.yml`, no tags and no GitHub releases. [`CONTRIBUTING.md`](../../CONTRIBUTING.md) describes tagging (for example `v0.1.0`) and recording hardware revisions separately from release tags; this has not been used yet.
- The organisation allowlist names `ci.yml` for push and pull-request checks; `profiles.yml` is not on it (issue [epu#1](https://github.com/embeddedos-org/epu/issues/1)).

## Place in the end-to-end flow

| Stage | Role of epu | Source |
| --- | --- | --- |
| Stage 3: Hardware design and validation | Named owner of "processor and fabric research, X1 to X4" with eFPGA; EI13 is listed in the stage's gates and backlog | [end-to-end flow](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md) |
| Stage 4: Native build | EB:B17 silicon and model adapters are a later item of this stage | End-to-end flow, stage 4 |
| Stage 5: Verification | RTL checks are one of the evidence kinds (ADR-208); processor ISA, ABI, cores and RTL verification is assigned to epu for X1 and X2 | End-to-end flow, stage 5; architecture.md §4 |

epu is outside the release path: X1 to X4 milestones have "no initial release dependency" (architecture.md §12) and no product gate depends on them (glossary).

```mermaid
flowchart LR
  S3["Stage 3: hardware design and validation"] --> S4["Stage 4: native build"] --> S5["Stage 5: verification"] --> S6["Stage 6: composition"]
  X["epu research X1 to X4"] -.->|"only qualified outputs, never mandatory"| S3
  X -.->|"EB:B17 adapters (later)"| S4
  X -.->|"RTL evidence (target)"| S5
```

## Current state

Execution is limited to the host checker and its tests, locally and in CI. The repository does not take part in any end-to-end stage yet.

## Target state (v10.2.1)

- CI moves into the allowlisted `ci.yml` behind the workflow guard and approval gate (ADR-208 decision 5, EI18, [epu#1](https://github.com/embeddedos-org/epu/issues/1)).
- X1: one measured commodity bottleneck; X2: a pinned RTL simulation fixture and an HSI revision (EI13, EB:B17).
- Any release follows the organisation release rules in an allowlisted `release.yml` with independent signing (ADR-205 decision 8).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| CI workflow file is outside the allowlist; no approval gate | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | [epu#1](https://github.com/embeddedos-org/epu/issues/1) |
| No RTL simulation step for X1 and X2 evidence | [`hardware/rtl/README.md`](../../hardware/rtl/README.md), [`sim/README.md`](../../sim/README.md) are scope notes | EB:B17 ([ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567)), EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| No release path or tags | No tags or releases at 0ce7ee5; no `release.yml` | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
