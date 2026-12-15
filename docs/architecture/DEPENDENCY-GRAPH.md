# epu: Dependency graph

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Build and runtime dependencies

| Dependency | Version | Where pinned | Used by |
| --- | --- | --- | --- |
| Python | "3.9 or newer" (stated, not verified) | [`README.md`](../../README.md) "Quick start"; not pinned in CI | [`tools/profiles.py`](../../tools/profiles.py), [`verification/test_profiles.py`](../../verification/test_profiles.py) |
| Python standard library: `argparse`, `json`, `pathlib`, `unittest` | Bundled with Python | Not separately pinned | Checker and tests |
| GitHub-hosted runner | `ubuntu-latest` (moving label) | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | CI |
| `actions/checkout` | `v4` (major-version tag) | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | CI |

There are no third-party Python packages, no lock file and no `requirements.txt` or `pyproject.toml` ([`README.md`](../../README.md): "No third-party packages"). No RTL, FPGA or simulator toolchain is used today.

## Organisation repositories consumed and consuming

| Repository | Direction | Relation | Evidence |
| --- | --- | --- | --- |
| embeddedos-org/.github | epu consumes | Organisation design, ADRs, workflow allowlist | This document set; issue [epu#1](https://github.com/embeddedos-org/epu/issues/1) |
| eFPGA | Consumes epu (target) | Pins the epu roadmap by reference (ADR-206) | eFPGA keeps a copied table today (ADR-206 context) |
| ePhysicalAI-PCB-Hardware-Designs | Peer | Co-producer of EC04; owns boards (ADR-206) | Contract index EC04 |
| eos | Consumes (target) | EC04 consumer through `eos/hal` and `eos/drivers` | Contract index EC04; root [`README.md`](../../README.md) "Where it fits in EoS" |
| EoSim | Consumes (target) | EC04 consumer | Contract index EC04 |
| eAI | Peer (target) | Accelerator delegates and weight management for EPU (plan) | Root [`README.md`](../../README.md); EB:B17 |
| ebuild | Peer (target) | Silicon compilation adapters (EB:B17) | EB:B17 |
| embeddedos-stack | Lists epu | Inventory entry; epu is in no profile | embeddedos-stack `ecosystem.json` (local checkout at bf799e0) |

No organisation repository is a build or runtime dependency of epu, and no product profile depends on epu (ADR-209).

## Dependency diagram

```mermaid
graph LR
  PY["Python 3 standard library"] --> CHK["tools/profiles.py"]
  CHK --> TST["verification/test_profiles.py"]
  GHA["actions/checkout v4 on ubuntu-latest"] --> CI["profiles.yml"]
  CI --> CHK
  CI --> TST
  ORG["embeddedos-org/.github (design, allowlist)"] -.-> EPU["epu"]
  EPU -.->|"target: pinned roadmap"| EFPGA["eFPGA"]
  EPU -.->|"target: EC04"| EOS["eos HAL/drivers"]
  EPU -.->|"target: EC04"| EOSIM["EoSim"]
  EBUILD["ebuild (EB:B17)"] -.->|"target: RTL adapter"| EPU
  EAI["eAI"] -.->|"plan: EPU delegates"| EPU
```

## Licence notes

- epu is MIT licensed ([`LICENSE`](../../LICENSE)); contributions are accepted under that licence ([`CONTRIBUTING.md`](../../CONTRIBUTING.md)).
- No third-party code is vendored. Future vendor EDA tooling must be user-installed with licence checks (EB:B17 acceptance criteria); ASIC work needs rights, signoff and a partner (EI13).

## Current state

The only dependencies are a Python 3 interpreter with its standard library and the CI runner and checkout action.

## Target state (v10.2.1)

- Tools used for evidence are pinned to exact versions and recorded in receipts (ADR-208 decision 2).
- RTL simulation or synthesis tooling enters through an ebuild adapter with a pinned fixture (EB:B17).
- eFPGA consumes epu by pinned reference (ADR-206, EI13).
- CI jobs live in the allowlisted workflow files behind the organisation workflow guard and approval gate (ADR-208 decision 5, EI18).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| CI lives in a workflow file outside the organisation allowlist and does not call the workflow guard or approval gate | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml); `governance/workflows.json` in embeddedos-org/.github allows `ci.yml`, `pr-policy.yml`, `codeql.yml`, `scorecard.yml`, `scheduled.yml`, `release.yml`, `docs.yml` | [epu#1](https://github.com/embeddedos-org/epu/issues/1) |
| No release tag that eFPGA could pin | No tags or releases at 0ce7ee5; [`CONTRIBUTING.md`](../../CONTRIBUTING.md) asks for tags such as `v0.1.0`; ADR-206 | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| Python minimum version not exercised in CI | [`README.md`](../../README.md) "Quick start"; [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | [epu#4](https://github.com/embeddedos-org/epu/issues/4) step "Keep README claims consistent with evidence" |
