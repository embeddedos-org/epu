# epu: Data flow

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Data objects and formats

| Object | Format | Where | Cross-repository contract |
| --- | --- | --- | --- |
| Core-mix profile | UTF-8 JSON object: `id` (for example `"g1-32"`), `tier` (`"Core"`, `"Pro"` or `"Max"`), `revision` (`"R0.1"`), `status` (`"proposed"`), `cores` with integer `cpu`, `rt`, `dsp`, `ai` | [`configs/`](../../configs/) (12 files, `configs/genN/gN-T.json`) | None. eFPGA consumes the totals by copy (below); no EC ID covers them (gap) |
| Roadmap totals | Python list `ROADMAP` of four `(Core, Pro, Max)` tuples | [`tools/profiles.py`](../../tools/profiles.py) | None |
| Tile sizes | Python dict `TILES`: `cpu=4, rt=4, dsp=4, ai=8` | [`tools/profiles.py`](../../tools/profiles.py) | None |
| Profile matrix copy | Markdown table "Proposed programmable cores" | [`README.md`](../../README.md) | None; maintained by hand ([`CONTRIBUTING.md`](../../CONTRIBUTING.md)) |
| Checker report | Plain text on stdout: `<id> <tier> <total> cores \| tiles {'cpu': n, 'rt': n, 'dsp': n, 'ai': n}` per printed profile, then `Validated 12 profiles` | [`tools/profiles.py`](../../tools/profiles.py) `main()` | Not an EC06 receipt |
| Test result | `unittest` text output on stderr, ending `Ran 4 tests ... OK` | [`verification/test_profiles.py`](../../verification/test_profiles.py) | Not an EC06 receipt |
| Hardware/software interface | Not present | [`specs/isa/README.md`](../../specs/isa/README.md) (scope note) | EC04 (target; epu is a listed producer) |
| Measurement record | Not present; planned fields: profile, revision, toolchain, workload hash, input shape, run count, p99 latency, deadline misses, bandwidth, energy per inference | [`benchmarks/README.md`](../../benchmarks/README.md) | EC06 fields (target) |

Logical tile counts derived by the checker (local run of `python3 tools/profiles.py` at 0ce7ee5), as cpu, rt, dsp, ai tiles:

| Generation | Core | Pro | Max |
| --- | --- | --- | --- |
| gen1 | g1-32: 1, 1, 2, 2 | g1-128: 2, 2, 8, 10 | g1-256: 4, 4, 16, 20 |
| gen2 | g2-64: 2, 1, 3, 5 | g2-256: 4, 4, 12, 22 | g2-384: 6, 6, 18, 33 |
| gen3 | g3-128: 2, 2, 6, 11 | g3-512: 8, 6, 24, 45 | g3-768: 12, 8, 36, 68 |
| gen4 | g4-256: 4, 4, 12, 22 | g4-1024: 16, 8, 48, 92 | g4-1536: 24, 12, 72, 138 |

These are logical accounting units. [`design.md`](design.md): "A passing profile check provides no timing, area or silicon evidence." ADR-208 decision 8: counts are not support.

The G1-32 reference data path in [`design.md`](design.md) (board input, DSP features with sequence number and expiry, bounded AI job, real-time controller retaining output control, asynchronous CPU telemetry) is a design description only; no code implements it. Its relation to the flow matrix is in the next section.

## Flow-matrix rows epu takes part in

The baseline [flow matrix](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/flow-matrix.csv) is written for runtime zones Z0 to Z6. epu has no runtime component, so it produces or carries no flow today. Two kinds of participation apply: its CI runs in Z5, and its planned processor would carry on-chip flows that the G1-32 path in [`design.md`](design.md) describes.

| Flow | Source to destination | Required authority or constraint | Negative acceptance | epu role | Status and evidence |
| --- | --- | --- | --- | --- | --- |
| flow F24 | Z5 CI to Z5 independent signer | Source digest, tests, role separation | Unapproved candidate rejected; no key export | Producer of a candidate (target) | Not implemented: no release candidate, no `release.yml`, no tags at 0ce7ee5 |
| flow F31 | Z5 coding agent or CI identity to Z5 production signing key | DENY | Self-sign or self-approve attempt rejected | Must deny | Partial: no signing key exists and the workflow token is `contents: read` ([`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml)); no negative test |
| flow F01 | Z0 capture to Z0 control | Validated sample, calibration, clock | Reject invalid or stale; protective fallback | Carry on chip (target): board adapter timestamps input, DSP workers publish features with sequence number and expiry ([`design.md`](design.md) steps 1 and 2) | Not implemented; design statement only |
| flow F04 | Z0 capture to Z3 inference worker | Bounded read buffer or granted handle; scope, lifetime, no write to controller memory | Deny invalid handles and stale completion | Carry on chip (target): features to a bounded AI job ([`design.md`](design.md) step 3); DMA and shared-region ownership in [`hardware/memory/README.md`](../../hardware/memory/README.md) | Not implemented |
| flow F02 | Z0 control to Z0 output driver | Single output owner; limits and protection | Deny other bus masters; watchdog and fault test | Hardware enabler (target): the real-time controller "retains control of physical outputs" ([`design.md`](design.md) step 4) | Not implemented |
| flow F05 | Z0 device publisher to Z2 broker or eventd | ACL, schema, epoch, freshness | Broker loss, duplicate, malformed event | Hardware enabler (target): "the CPU exports counters and errors asynchronously; network availability is outside the control deadline" ([`design.md`](design.md) step 5) | Not implemented |
| flow F28 | Z3 any to Z0 output or driver | DENY | Direct access negative test | Must deny in hardware (target): AI tiles have no writable path to output drivers (hardware reference §3.2) | Not implemented; see [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) |
| flow F33 | Z3 model worker to arbitrary network or device node | DENY unless an explicit separate provider or accelerator contract | Sandbox negative test | Must deny in hardware (target): AI tiles reach only what an accelerator contract grants | Not implemented |

[`design.md`](design.md) step 4 (the real-time controller consumes AI results and rejects stale or invalid ones) has no row in the flow matrix: the nearest rows send inference output to Z2 (flow F15), not to a Z0 controller on the same chip. This, and the absence of any mapping from EPU tiles to zones, is recorded as a gap below.

## Flow diagram

```mermaid
flowchart LR
  CFG["configs/genN/*.json"] -->|"json.loads"| MAIN["tools/profiles.py main()"]
  RM["ROADMAP (in profiles.py)"] -->|"expected path, id, tier, total"| MAIN
  MAIN -->|"per profile"| VAL["validate()"]
  TILES["TILES (in profiles.py)"] --> VAL
  VAL -->|"tile counts"| OUT["stdout report"]
  VAL -->|"ValueError"| ERR["stderr traceback, exit 1"]
  OUT --> LOG["GitHub Actions job log"]
  CFG -.->|"copied by hand"| RMD["README.md matrix"]
  CFG -.->|"copied today; target: pinned by commit or tag"| EFPGA["eFPGA releases/compatibility/epu-targets.json"]
```

Target on-chip data path, from [`design.md`](design.md) "G1-32 reference path" (target diagram; the zone labels are this set's reading of the flow matrix, not a design-package placement):

```mermaid
flowchart LR
  BRD["board adapter: timestamped input"] -->|"flow F01 analogue"| DSPW["DSP workers: features, sequence number, expiry"]
  DSPW -->|"flow F04 analogue: bounded job"| AIW["AI workers"]
  DSPW --> RTC["real-time controller"]
  AIW -->|"result; no flow-matrix row"| RTC
  RTC -->|"flow F02 analogue: single owner"| OUTP["physical outputs"]
  RTC --> CPUX["CPU: counters and errors"]
  CPUX -.->|"flow F05 analogue, asynchronous"| NET["network, outside the control deadline"]
  AIW -.-x|"flow F28: denied"| OUTP
```

## Persistence

- Profiles and the roadmap are versioned in Git only. There are no tags and no GitHub releases at this commit (`git tag` and `git ls-remote --tags origin` return nothing), so the only stable identity is a commit SHA.
- The checker writes nothing to disk. CI uploads no artifacts ([`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml)).
- [`.gitignore`](../../.gitignore) excludes Python caches, build outputs (`build/`, `out/`), waveforms (`*.vcd`, `*.fst`), bitstreams and binaries (`*.bit`, `*.bin`) and `.env`, consistent with ADR-208 decision 7 (large media not committed to Git).
- Outside this repository, eFPGA holds a copy of the roadmap totals: `releases/compatibility/epu-targets.json` and `docs/integration/epu-compatibility.md` in eFPGA (local checkout at 6bcd116) list the same four generations and twelve totals with no epu commit reference.

## Provenance and evidence records produced (ADR-205, ADR-208)

- No provenance record, signature or EC06 receipt is produced. Evidence today is the CI job log for the structural check.
- Under ADR-208 decision 1 this covers the "cataloged or described" and "host test" dimensions for the checker only. It is not simulation, hardware or qualification evidence for any processor design, and [`design.md`](design.md) says so.
- ADR-205 activities (protected generation, release signing, factory, field) do not apply to epu at R0.1.

## Current state

Data moves only from the twelve JSON files and the in-code roadmap through the checker to text output. No data leaves the repository through a contract; the eFPGA copy is made by hand.

## Target state (v10.2.1)

- The roadmap is published in a pinnable form that eFPGA references by commit rather than copying (ADR-206 decision 2; ADR-206 verification row "eFPGA roadmap reference resolves to a pinned epu commit"; EI13; EI21).
- An EC04 HSI revision for the cores, with the minimum semantics in the contract index (EI13).
- Verification and research results carry ADR-208 receipt fields (EC06): exit status, completeness, result, required or advisory, tool versions and artifact digests; measurements follow the fields in [`benchmarks/README.md`](../../benchmarks/README.md) and register V1026 ("Full sensor-to-output latency/energy/quality against commodity").
- An evidence store, retention and owner are named (ADR-208 decision 7, EI18).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| Roadmap not published in a pinnable, versioned form: totals live in Python source, no tags exist, and eFPGA keeps a copied table | `ROADMAP` in [`tools/profiles.py`](../../tools/profiles.py); no tags at 0ce7ee5; eFPGA `releases/compatibility/epu-targets.json`; ADR-206 decision 2 | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| The profile and roadmap data that eFPGA consumes has no contract-index row and no schema, and EI29 does not list it among unlisted interfaces | [`configs/gen1/g1-32.json`](../../configs/gen1/g1-32.json), `ROADMAP` in [`tools/profiles.py`](../../tools/profiles.py); `contract-index.csv` (no row); EI29 acceptance criteria; ADR-203 (domain-owned schemas) | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| No mapping of EPU tile classes to trust zones: the G1-32 path puts control on the real-time tile and inference on AI tiles, but the flow matrix and ADR-207 describe flows across device and process boundaries only, have no row for an on-chip inference result reaching a Z0 controller, and EI30 does not list epu | [`design.md`](design.md) "G1-32 reference path"; `flow-matrix.csv` rows F02, F04, F15, F28; ADR-207 decision 10; EI30 owner list | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| No EC04 HSI artifact | [`specs/isa/README.md`](../../specs/isa/README.md) is a scope note; [`design.md`](design.md) says "Shared contracts belong in specs/"; contract index EC04 | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| No typed evidence record (EC06) or named evidence store for the check | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) produces logs only; ADR-208 decisions 2 and 7 | [epu#5](https://github.com/embeddedos-org/epu/issues/5); EI28 ([.github#61](https://github.com/embeddedos-org/.github/issues/61)) |
