# epu: Security architecture

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

Open security findings are tracked through private security advisories (backlog item EI15); this document does not describe them.

## Assets

| Asset | Where | Why it matters |
| --- | --- | --- |
| Profile data and roadmap | [`configs/`](../../configs/), `ROADMAP` in [`tools/profiles.py`](../../tools/profiles.py) | Integrity: eFPGA and planning documents rely on these numbers (ADR-206) |
| Checker and tests | [`tools/profiles.py`](../../tools/profiles.py), [`verification/test_profiles.py`](../../verification/test_profiles.py) | Integrity of the only automated evidence |
| CI definition | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | Integrity of results shown on pull requests |
| Architecture decisions | [`docs/architecture/design.md`](design.md) and this set | Accuracy of public claims (ADR-208 decision 6) |
| Future processor IP, RTL, ISA and HSI | Planned under [`specs/isa/`](../../specs/isa/README.md) and [`hardware/`](../../hardware/rtl/README.md) | Rights, integrity and controlled access (EI13) |
| Confidential invention disclosures and restricted hardware files | Kept outside the repository ([`research/README.md`](../../research/README.md), [`CONTRIBUTING.md`](../../CONTRIBUTING.md)) | Confidentiality |

## Trust boundaries and zones (ADR-207)

epu has no runtime component, so it occupies none of the ADR-207 runtime trust zones Z0 to Z6 today. The boundaries that apply are engineering boundaries:

```mermaid
flowchart LR
  subgraph public["Public: GitHub repository embeddedos-org/epu"]
    SRC["configs, tools, verification, docs"]
  end
  subgraph ci["GitHub-hosted CI runner"]
    JOB["profiles.yml job validate (contents: read)"]
  end
  subgraph outside["Outside Git (by policy)"]
    PRIV["private keys, restricted hardware files, confidential disclosures"]
  end
  CONTRIB["Contributor (fork or branch)"] -->|"pull request"| SRC
  SRC -->|"checkout"| JOB
  SRC -.->|"target: pinned reference"| EFPGA["eFPGA"]
  SRC -.-|"excluded by policy"| PRIV
```

| Boundary | Crossing | Control |
| --- | --- | --- |
| Contributor to repository | Pull request | Target: reviewed merges and approval-gated PR CI/CD under the organisation policy (EI18, [epu#1](https://github.com/embeddedos-org/epu/issues/1)) |
| Repository to CI runner | Checkout and run of checker and tests | Read-only workflow token (below) |
| Public repository to private material | Commit | Policy and ignore rules (below) |
| epu to consumers (eFPGA, future EC04 consumers) | Pinned reference | Target: pin by immutable identity (ADR-206) |

Target: once epu produces an HSI (EC04), its register, privilege, bus and IRQ/DMA semantics feed the eos HAL and drivers, which sit inside the ADR-207 control path. ADR-207 decision 10 then applies: isolation claims need MPU, MMU, IOMMU, ACL or equivalent enforcement plus tests.

## Identities, keys and signing (ADR-205)

- epu holds no signing identity and produces no signed artifact at this commit.
- ADR-205 assigns release signing to an independent release signer under the organisation release rules, running only in `release.yml`, `scheduled.yml` or `ci.yml`; signing identities are never available to pull-request CI.
- ADR-205 decision 9: no autonomous agent invokes an irreversible operation (programming, fuse, erase, signing). This applies to any future FPGA or silicon bring-up work in epu.

## Supply-chain controls

- No third-party Python packages ([`README.md`](../../README.md), "Quick start"); the checker uses only the standard library ([`tools/profiles.py`](../../tools/profiles.py)).
- No vendored third-party code; MIT licence ([`LICENSE`](../../LICENSE)).
- Future vendor EDA tooling is user-installed with licence checks (EB:B17); ASIC work needs rights, signoff and a partner (EI13).

## Controls present today

| Control | Path |
| --- | --- |
| Workflow token limited to `contents: read` | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) |
| Profiles are parsed as data with `json.loads`; profile content is not executed | [`tools/profiles.py`](../../tools/profiles.py) |
| The checker accepts only the exact expected file set under `configs/` | [`tools/profiles.py`](../../tools/profiles.py) `main()` |
| Policy: keep generated outputs, private keys and restricted hardware design files outside Git | [`CONTRIBUTING.md`](../../CONTRIBUTING.md) |
| Policy: keep confidential invention disclosures outside the public repository | [`research/README.md`](../../research/README.md) |
| Ignore rules for `.env`, build outputs, waveforms, bitstreams and binaries | [`.gitignore`](../../.gitignore) |
| Organisation vulnerability reporting policy | [embeddedos-org/.github SECURITY.md](https://github.com/embeddedos-org/.github/blob/master/SECURITY.md) |

## Controls the design requires

- Named owners, at least two CODEOWNERS for any repository in a first profile, and an independent release reviewer (OD-7, ADR-206 ratification consequence for epu).
- CI lanes only in allowlisted workflow files, behind the organisation workflow guard and approval gate, with required jobs that cannot be masked (ADR-208 decision 5, EI18).
- Consumers pin epu by an immutable identity rather than a copied table or mutable name (ADR-206, EI13).
- Protected access to the HSI and its revisions (EI13 acceptance criteria).
- Release signing by an independent signer under ADR-205; no signing in pull-request CI.
- Admission rule: a component with open private P0 or P1 security findings cannot enter any profile until they are fixed or owner-accepted (ADR-207 decision 9, EI15). epu is in no profile today.

## Current state

The repository holds only public planning data, a standard-library checker and one read-only CI job. The controls in the table above are the ones present.

## Target state (v10.2.1)

The design asks for the required controls above to be in place before epu produces an HSI, RTL fixtures or any released artifact, and before any epu output is offered to a product (ADR-205, ADR-206, ADR-207, EI13, EI15).

## Gaps that are not security findings

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| No CODEOWNERS file, so no named owners or reviewers | No `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` at 0ce7ee5; OD-7 | [epu#4](https://github.com/embeddedos-org/epu/issues/4) |
| CI is not yet inside the allowlisted files with the workflow guard and approval gate | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | [epu#1](https://github.com/embeddedos-org/epu/issues/1) |
