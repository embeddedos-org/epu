# epu: Data flow

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Data objects and formats

| Object | Format | Where | Cross-repository contract |
| --- | --- | --- | --- |
| Core-mix profile | JSON: `id`, `tier`, `revision`, `status`, `cores.cpu`, `cores.rt`, `cores.dsp`, `cores.ai` | [`configs/`](../../configs/) (12 files) | None today. The roadmap is consumed by eFPGA (ADR-206); no EC ID covers it |
| Roadmap totals | Python list `ROADMAP` of per-generation totals for Core, Pro, Max | [`tools/profiles.py`](../../tools/profiles.py) | None |
| Tile sizes | Python dict `TILES` (cpu 4, rt 4, dsp 4, ai 8) | [`tools/profiles.py`](../../tools/profiles.py) | None |
| Checker report | Plain text on stdout: one line per profile with tile counts, then `Validated 12 profiles` | [`tools/profiles.py`](../../tools/profiles.py) `main()` | Not an EC06 receipt |
| Test result | `unittest` text output | [`verification/test_profiles.py`](../../verification/test_profiles.py) | Not an EC06 receipt |
| Hardware/software interface | Not present | [`specs/isa/README.md`](../../specs/isa/README.md) (scope note) | EC04 (target) |

The G1-32 reference data path in [`design.md`](design.md) (board input, DSP features with sequence number and expiry, bounded AI job, real-time controller retaining output control, asynchronous CPU telemetry) is a design description only; no code implements it.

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
  CFG -.->|"target: pinned by commit or tag"| EFPGA["eFPGA (ADR-206)"]
```

## Persistence

- Profiles and the roadmap are versioned in Git only. There are no release tags or GitHub releases at this commit, so the only stable identity is a commit SHA.
- The checker writes nothing to disk. CI uploads no artifacts ([`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml)).
- [`.gitignore`](../../.gitignore) excludes build outputs (`build/`, `out/`), waveforms (`*.vcd`, `*.fst`) and binaries (`*.bit`, `*.bin`), consistent with ADR-208 decision 7 (large media not committed).

## Provenance and evidence records produced (ADR-205, ADR-208)

- No provenance record, signature or EC06 receipt is produced. Evidence today is the CI job log for the structural check.
- Under ADR-208 this is the "cataloged or described" and "host test" dimensions for the checker only. It is not simulation, hardware or qualification evidence for any processor design, and [`design.md`](design.md) says so.
- ADR-205 activities (protected generation, release signing, factory, field) do not apply to epu at R0.1.

## Current state

Data moves only from the twelve JSON files and the in-code roadmap through the checker to text output. No data leaves the repository through a contract.

## Target state (v10.2.1)

- The roadmap is published in a pinnable form that eFPGA references by commit rather than copying (ADR-206; ADR-206 verification row "eFPGA roadmap reference resolves to a pinned epu commit", EI13).
- An EC04 HSI revision for the cores, with the minimum semantics in the contract index (EI13).
- Verification and research results carry ADR-208 receipt fields (EC06): exit status, completeness, result, required or advisory, tool versions and artifact digests; measurements follow the fields listed in [`benchmarks/README.md`](../../benchmarks/README.md).
- An evidence store, retention and owner are named (ADR-208 decision 7, EI18).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| Roadmap not published in a pinnable, versioned form: totals live in Python source, no release tags exist, and eFPGA keeps a copied table | `ROADMAP` in [`tools/profiles.py`](../../tools/profiles.py); no tags at 0ce7ee5; eFPGA `docs/integration/epu-compatibility.md`; ADR-206 decision 2 | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| No EC04 HSI artifact | [`specs/isa/README.md`](../../specs/isa/README.md) is a scope note; [`design.md`](design.md) says "Shared contracts belong in specs/"; contract index EC04 | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| No typed evidence record (EC06) or named evidence store for the check | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) produces logs only; ADR-208 decisions 2 and 7; EI18 owner list does not include epu | [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
