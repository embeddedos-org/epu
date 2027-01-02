# epu: Execution flow

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Entry points

| Entry point | Command | Defined in |
| --- | --- | --- |
| Validate all profiles | `python3 tools/profiles.py` | [`tools/profiles.py`](../../tools/profiles.py) `main()` |
| Validate all, print one | `python3 tools/profiles.py g1-32` | [`tools/profiles.py`](../../tools/profiles.py) `main()` |
| Help | `python3 tools/profiles.py -h` (argparse; description is the module docstring) | [`tools/profiles.py`](../../tools/profiles.py) |
| Unit tests | `python3 -m unittest discover -s verification` (from the repository root, so `tools.profiles` resolves) | [`verification/test_profiles.py`](../../verification/test_profiles.py) |
| CI | Workflow `EPU profiles`, job `validate`, on every push and pull request | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) |

There is no boot path, service, simulator or library consumed by another repository.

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
    loop each of 12 profiles in roadmap order
      M->>FS: read and json.loads
      M->>V: validate(data, name, tier, total)
      alt invalid
        V-->>U: ValueError traceback, exit 1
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

All twelve profiles are validated even when a single profile is named, as the README states ([`README.md`](../../README.md), "Quick start"). The second CI step runs only if the first succeeds (GitHub default step behaviour; no `if:` or `continue-on-error` in the workflow).

## Build, test and release flow

- Build: none; the repository has nothing to compile.
- Test: the two commands above, in the single job `validate` of [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml), triggered on every push and pull request. The runner's default `python3` is used; no version is pinned.
- Release: no `release.yml`, no tags and no GitHub releases. [`CONTRIBUTING.md`](../../CONTRIBUTING.md) describes tagging (for example `v0.1.0`) and recording hardware revisions separately from release tags; this has not been used yet.
- The organisation allowlist names `ci.yml` for push and pull-request checks; `profiles.yml` is not on it (issue [epu#1](https://github.com/embeddedos-org/epu/issues/1)).

| CI step | ADR-208 evidence dimension | What a pass means |
| --- | --- | --- |
| `python3 tools/profiles.py` | Host test (structural check of data) | The twelve profiles match `ROADMAP` and `TILES` |
| `python3 -m unittest discover -s verification` | Host test | `validate()` accepts the reference and rejects three changed copies of `g1-32` |
| (none) | Simulation, hardware, qualification | Not run; no lane exists |

## Revision ladder and research gates

[`design.md`](design.md) defines revisions R0.1 to R1.0; the organisation uses research gates X1 to X4 (EI13; baseline [roadmap](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/roadmap.md) rows X01 to X04; hardware reference §12). [`design.md`](design.md) does not map one to the other. The mapping below is this set's proposed reading for maintainers to confirm; it is not a decision.

| Revision ([`design.md`](design.md)) | Evidence to advance ([`design.md`](design.md)) | Nearest gate | Gate exit evidence (design package) |
| --- | --- | --- | --- |
| R0.1 planning (current) | Twelve profiles pass structural checks | Before X1 | Not applicable |
| R0.2 modeling | Workload traces; latency and bandwidth for alternative mixes | X1 | Reference workload, measured commodity bottleneck; legal, IP and safety constraints identified |
| R0.3 functional | Same inputs through a reference model and simulator | X1 (register and RTL experiment) | As X1 |
| R0.4 to R0.6 RTL and FPGA | One tile, then interconnect under contention; prototype coverage | X2 | Verified RTL and measured FPGA comparison against a conventional baseline |
| R0.7 to R0.9 integration | EoS deadlines, inference quality, recovery and power on a named platform | X2 (measured comparison); X4 for silicon | Register V1026: full sensor-to-output comparison; silicon distinct from FPGA |
| R1.0 engineering sample | Measured results, errata, exact hardware revision | X3 then X4 | Funded tapeout authorization and signoff (X3); actual silicon and system evidence (X4) |

## Place in the end-to-end flow

| Stage | Role of epu | Source |
| --- | --- | --- |
| Stage 3: Hardware design and validation | Named owning repository for "processor and fabric research, X1 to X4" with eFPGA; the stage's evidence lane names an eFPGA RTL simulation job and no epu job | [end-to-end flow](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md), stage 3 rows "Owning repos" and "Evidence and CI lane" |
| Stage 4: Native build | EB:B17 silicon and model adapters "come later" in this stage; epu is not in the stage's owning repositories | End-to-end flow, stage 4 rows "Gates and backlog" and "Owning repos" |
| Stage 5: Verification | "CAD, RTL and model checks" are one evidence kind; processor ISA, ABI, cores and RTL verification is assigned to epu for X1 and X2 | End-to-end flow, stage 5 "Purpose"; architecture.md §4.3 |
| Stage 12: Feedback and change | Research results and issues feed the issue, ADR and plan loop like any repository | End-to-end flow, stage 12 |

epu is outside the release path: X1 to X4 have "no initial release dependency" (architecture.md §12.1) and only qualified outputs can feed G9 (diagram 08).

```mermaid
flowchart LR
  S3["Stage 3: hardware design and validation"] --> S4["Stage 4: native build"] --> S5["Stage 5: verification"] --> S6["Stage 6: composition"]
  X["epu research X1 to X4"] -.->|"only qualified outputs, never mandatory"| S3
  X -.->|"EB:B17 adapters (later)"| S4
  X -.->|"RTL evidence (target)"| S5
  S12["Stage 12: feedback and change"] -.-> X
```

## Place in the ecosystem diagrams 05, 07 and 08

| Diagram | Node | epu's place | Status |
| --- | --- | --- | --- |
| [`diagrams/05-build-dag.mmd`](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/diagrams/05-build-dag.mmd) | `HSI` "Pinned HSI and board bindings" | Upstream producer of the core HSI (EC04) that feeds firmware builds | Not implemented; no HSI. The DAG has no RTL simulation or synthesis node, so EB:B17's fixture has no place in it (gap) |
| [`diagrams/07-update-feedback.mmd`](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/diagrams/07-update-feedback.mmd) | `ISSUE` "Triage + issue + org ADR + change-impact analysis", `TEST` "Build, affected tests and evidence in allowlisted workflows" | epu ships no deployable artifact, so staging, trial and commit nodes do not apply; changes pass through issue, ADR and allowlisted tests | Partial: issues and CI exist; CI is not in an allowlisted file ([epu#1](https://github.com/embeddedos-org/epu/issues/1)) |
| [`diagrams/08-qualification-lanes.mmd`](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/diagrams/08-qualification-lanes.mmd) | `X` "X1-X4: native, epu, eFPGA research" | Research lane; dotted edge to G9 "only qualified outputs" | Not started: no X1 evidence |
| [`baseline/diagrams/07-engineering.mmd`](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/diagrams/07-engineering.mmd) | `X` "Parallel EPU hypothesis", then `F`, `G`, `T` | Hypothesis, FPGA verification and benchmark, benefit, funding and signoff decision, ASIC | Hypothesis stage only ([`README.md`](../../README.md), [`design.md`](design.md)) |
| [`baseline/diagrams/08-gates.mmd`](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/diagrams/08-gates.mmd) | `X1` "EPU study X1" to `X4` | Gate chain X1 to X4, dotted to G9 | Before X1 |

```mermaid
flowchart LR
  subgraph today["Today"]
    PR["push or pull request"] --> CI["profiles.yml job validate"]
  end
  subgraph target["Target lanes (EI13, EB:B17)"]
    X1N["X1: measured commodity bottleneck, workload trace"] --> X2N["X2: pinned RTL simulation fixture via ebuild adapter, FPGA comparison, HSI revision"]
    X2N --> X3N["X3: conditional ASIC feasibility and signoff"]
    X3N --> X4N["X4: conditional first silicon"]
  end
  CI -.->|"host-test evidence only"| X1N
  X2N -.->|"EC04 HSI"| DAG["diagram 05: Pinned HSI and board bindings"]
  X4N -.->|"only qualified outputs"| G9["diagram 08: G9 profile expansion"]
```

## Current state

Execution is limited to the host checker and its tests, locally and in CI. The repository takes part in no end-to-end stage yet and is before X1.

## Target state (v10.2.1)

- CI moves into the allowlisted `ci.yml` behind the workflow guard and approval gate (ADR-208 decision 5, EI18, [epu#1](https://github.com/embeddedos-org/epu/issues/1)).
- X1: one measured commodity bottleneck; X2: a pinned RTL simulation fixture and an HSI revision (EI13, EB:B17).
- Any release follows the organisation release rules in an allowlisted `release.yml` with independent signing (ADR-205 decision 8).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| CI workflow file is outside the allowlist; no approval gate | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | [epu#1](https://github.com/embeddedos-org/epu/issues/1) |
| No evidence lane for epu in the design flow: stage 3's evidence lane names only an eFPGA RTL job, stage 4's owning repositories omit epu, diagram 05 has no RTL simulation or synthesis node, and the EI13 issue lists its evidence lane as "TBD" | End-to-end flow stages 3 and 4; `diagrams/05-build-dag.mmd`; [epu#3](https://github.com/embeddedos-org/epu/issues/3) field "Evidence lane"; EB:B17 acceptance "one pinned RTL simulation/synthesis fixture" | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| No RTL simulation step for X1 and X2 evidence | [`hardware/rtl/README.md`](../../hardware/rtl/README.md), [`sim/README.md`](../../sim/README.md) are scope notes | EB:B17 ([ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567)), EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| The R0.1 to R1.0 revision ladder in `design.md` is not mapped to gates X1 to X4; this file proposes a mapping that maintainers have not confirmed | [`design.md`](design.md) "Revisions and evidence"; EI13 gates X1 to X4 | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| No release path or tags | No tags or releases at 0ce7ee5; no `release.yml` | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
