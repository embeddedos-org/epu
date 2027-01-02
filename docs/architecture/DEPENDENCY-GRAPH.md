# epu: Dependency graph

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Build and runtime dependencies

| Dependency | Version | Where pinned | Used by |
| --- | --- | --- | --- |
| Python | "3.9 or newer" (stated, not verified); local verification for this set used 3.15.0 | [`README.md`](../../README.md) "Quick start"; not pinned in CI (no `setup-python` step) | [`tools/profiles.py`](../../tools/profiles.py), [`verification/test_profiles.py`](../../verification/test_profiles.py) |
| Python standard library: `argparse`, `json`, `pathlib` | Bundled with Python | Not separately pinned | [`tools/profiles.py`](../../tools/profiles.py) |
| Python standard library: `json`, `unittest` | Bundled with Python | Not separately pinned | [`verification/test_profiles.py`](../../verification/test_profiles.py) |
| GitHub-hosted runner | `ubuntu-latest` (moving label) | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | CI |
| `actions/checkout` | `v4` (major-version tag, not a commit SHA) | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | CI |

There are no third-party Python packages, no lock file and no `requirements.txt` or `pyproject.toml` ([`README.md`](../../README.md): "No third-party packages"). No RTL, FPGA, EDA or simulator toolchain is used today.

Vendored components: none. `git ls-tree -r 0ce7ee5` lists 35 files, all first-party: profile JSON, one Python module, one test module, one workflow, Markdown documents, `LICENSE` and `.gitignore`.

Inside the repository the dependency chain is short: `verification/test_profiles.py` imports `ROOT` and `validate` from `tools/profiles.py`; `tools/profiles.py` reads `configs/`; the README matrix is a hand-kept copy of `configs/` (see [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md)).

## Organisation repositories consumed and consuming

| Repository | Direction | Relation | Evidence |
| --- | --- | --- | --- |
| embeddedos-org/.github | epu consumes | Organisation design, ADRs, workflow allowlist | This document set; issue [epu#1](https://github.com/embeddedos-org/epu/issues/1) |
| eFPGA | Consumes epu (by copy today; by pin in the target) | Roadmap totals for its compatibility table (ADR-206 decision 2; EI21 "eFPGA consumes the epu roadmap by pinned reference instead of a copied table") | eFPGA `releases/compatibility/epu-targets.json` and `docs/integration/epu-compatibility.md` (local checkout at 6bcd116) carry the same twelve totals with no epu commit |
| eFPGA | Peer (proposed, eFPGA side) | eFPGA proposes a descriptor for hosts that integrate its fabric, with an epu integration directory | eFPGA `integrations/epu/README.md` and `integrations/epu/dependency.example.yaml` (status "example-not-buildable"); nothing in epu references it |
| ePhysicalAI-PCB-Hardware-Designs | Peer | Co-producer of EC04; owns boards (ADR-206) | Contract index EC04 |
| eos | Consumes (target) | EC04 consumer through `eos/hal` and `eos/drivers` | Contract index EC04; root [`README.md`](../../README.md) "Where it fits in EoS" |
| EoSim | Consumes (target) | EC04 consumer | Contract index EC04 |
| eAI | Peer (target) | Accelerator delegates and weight management for EPU (plan); co-owner of register V1026 | Root [`README.md`](../../README.md); EB:B17; capability register V1026 |
| ebuild | Peer (target) | Silicon compilation adapters and pinned EDA recipes (EB:B17; hardware reference §11 "Build, SDK, RTL generation") | EB:B17 |
| embeddedos-stack | Lists epu | Inventory entry; epu is in no profile | embeddedos-stack `ecosystem.json` (local checkout at bf799e0) |

No organisation repository is a build or runtime dependency of epu, and no product profile depends on epu (ADR-209).

## Dependency diagram

```mermaid
graph LR
  PY["Python 3 standard library"] --> CHK["tools/profiles.py"]
  CFG["configs/*.json"] --> CHK
  CHK --> TST["verification/test_profiles.py"]
  GHA["actions/checkout v4 on ubuntu-latest"] --> CI["profiles.yml"]
  CI --> CHK
  CI --> TST
  ORG["embeddedos-org/.github (design, allowlist)"] -.-> EPU["epu"]
  EPU -.->|"copied today; target: pinned roadmap"| EFPGA["eFPGA"]
  EPU -.->|"target: EC04"| EOS["eos HAL/drivers"]
  EPU -.->|"target: EC04"| EOSIM["EoSim"]
  EBUILD["ebuild (EB:B17)"] -.->|"target: RTL adapter"| EPU
  EAI["eAI"] -.->|"plan: EPU delegates, V1026"| EPU
```

## Licence notes

- epu is MIT licensed ([`LICENSE`](../../LICENSE)); contributions are accepted under that licence ([`CONTRIBUTING.md`](../../CONTRIBUTING.md)).
- No third-party code is vendored. Future vendor EDA tooling must be user-installed with licence checks (EB:B17 acceptance criteria); ASIC work needs rights, signoff and a partner (EI13); commercial tools only for a justified target (architecture.md §4.3).
- eFPGA licenses its RTL, IP and physical-design directories differently (eFPGA `LICENSE`); if epu ever consumes eFPGA fabric, that licence applies to the consumed parts. Not applicable at 0ce7ee5.

## Current state

The only dependencies are a Python 3 interpreter with its standard library, the CI runner and the checkout action.

## Target state (v10.2.1)

- Tools used for evidence are pinned to exact versions and recorded in receipts (ADR-208 decision 2).
- RTL simulation or synthesis tooling enters through an ebuild adapter with a pinned fixture (EB:B17).
- eFPGA consumes epu by pinned reference (ADR-206, EI13, EI21).
- CI jobs live in the allowlisted workflow files behind the organisation workflow guard and approval gate (ADR-208 decision 5, EI18).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| CI lives in a workflow file outside the organisation allowlist and does not call the workflow guard or approval gate | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml); `governance/workflows.json` in embeddedos-org/.github allows `ci.yml`, `pr-policy.yml`, `codeql.yml`, `scorecard.yml`, `scheduled.yml`, `release.yml`, `docs.yml` | [epu#1](https://github.com/embeddedos-org/epu/issues/1) |
| No release tag that eFPGA could pin | No tags or releases at 0ce7ee5; [`CONTRIBUTING.md`](../../CONTRIBUTING.md) asks for tags such as `v0.1.0`; ADR-206 | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| The epu-to-eFPGA interfaces (roadmap totals consumed by eFPGA; eFPGA's proposed host-integration descriptor) have no contract-index row | eFPGA `releases/compatibility/epu-targets.json` and `integrations/epu/dependency.example.yaml`; `contract-index.csv` (EC04 consumers are eos and EoSim only); EI29 acceptance criteria | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| Python minimum version not exercised in CI | [`README.md`](../../README.md) "Quick start"; [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | [epu#4](https://github.com/embeddedos-org/epu/issues/4) step "Keep README claims consistent with evidence" |
