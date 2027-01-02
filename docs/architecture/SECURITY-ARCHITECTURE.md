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

ADR-207 defines seven trust zones; [architecture.md §5.3](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md) describes them and diagrams [`04-hardware-authorization`](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/diagrams/04-hardware-authorization.mmd) and [`06-runtime`](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/diagrams/06-runtime.mmd) draw them.

| Zone | epu today | epu in the target | Basis |
| --- | --- | --- | --- |
| Z5 engineering and CI | The repository, contributors and the CI job run here | RTL simulation, FPGA and measurement lanes also run here; release review and signing stay outside agent and untrusted CI identity | architecture.md §5.3 row Z5; [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) |
| Z0 device controller and protection | Not applicable | Planned real-time tiles host the deterministic controller that "retains control of physical outputs" ([`design.md`](design.md) step 4) | This set's reading; the design package does not place EPU tiles in zones (gap in [DATA-FLOW.md](DATA-FLOW.md)) |
| Z3 inference | Not applicable | Planned AI tiles host bounded inference jobs ([`design.md`](design.md) step 3) | Same as above |
| Z1, Z2, Z4, Z6 | Not applicable | Not applicable: epu plans no trust service, local service, updater or fleet role; boot and update belong to eBoot and eFirmware | ADR-206, ADR-207 decision 3 |

Diagram 04 (hardware authorization) governs protected hardware generation behind the HardwareGenerationGate; epu produces no protected output today. Diagram 06 shows device control in Z0 and inference in Z3 as separate nodes; on an EPU both would share one chip, which is why ADR-207 decision 10 (isolation needs MPU, MMU, IOMMU, ACL or equivalent enforcement plus tests) becomes a hardware requirement on the memory and interconnect blocks.

```mermaid
flowchart LR
  subgraph z5["Z5: engineering and CI"]
    SRC["GitHub repository: configs, tools, verification, docs"]
    JOB["profiles.yml job validate (contents: read)"]
  end
  subgraph outside["Outside Git (by policy)"]
    PRIV["private keys, restricted hardware files, confidential disclosures"]
  end
  subgraph tgt["Target only: planned EPU (design.md G1-32 path)"]
    RT["real-time tiles: Z0 role"]
    AI["AI tiles: Z3 role"]
    OUT["physical outputs"]
  end
  CONTRIB["Contributor (fork or branch)"] -->|"pull request"| SRC
  SRC -->|"checkout"| JOB
  SRC -.->|"target: pinned reference"| EFPGA["eFPGA"]
  SRC -.-|"excluded by policy"| PRIV
  RT -->|"single owner"| OUT
  AI -->|"result only"| RT
  AI -.-x|"flow F28: required deny"| OUT
```

| Boundary | Crossing | Control |
| --- | --- | --- |
| Contributor to repository | Pull request | Target: reviewed merges and approval-gated PR CI/CD under the organisation policy (EI18, [epu#1](https://github.com/embeddedos-org/epu/issues/1)) |
| Repository to CI runner | Checkout and run of checker and tests | Read-only workflow token (below) |
| Public repository to private material | Commit | Policy and ignore rules (below) |
| epu to consumers (eFPGA, future EC04 consumers) | Pinned reference | Target: pin by immutable identity (ADR-206) |
| AI tiles to real-time tiles and outputs (target) | On-chip interconnect and shared memory | Target: hardware enforcement per ADR-207 decision 10 and the forbidden flows below |

Target: once epu produces an HSI (EC04), its register, privilege, bus and IRQ/DMA semantics feed the eos HAL and drivers, which sit inside the ADR-207 control path.

## Forbidden flows epu must deny (required controls)

The flow matrix marks flows F28 to F34 as forbidden. The table states, for each, the control the design requires of epu and what exists today. Rows marked "not applicable" place no requirement on epu because it plans no component on either side of the flow.

| Flow | Forbidden crossing | Required control for epu | Applies | Present today |
| --- | --- | --- | --- | --- |
| flow F28 | Z3 any to Z0 output or driver | AI tiles and the application CPU get no writable path to output or actuator registers by default; enforced in the interconnect and memory design and shown by a direct-access negative test (hardware reference §3.2; ADR-207 decisions 2 and 10) | Target (silicon) | Design intent only: [`design.md`](design.md) step 4 |
| flow F29 | Z3 any to Z1 key export or audit delete | If security IP is integrated, AI tiles have no path to key storage (ADR-207; hardware reference §3.2 "Security IP") | Target, conditional | Not applicable at R0.1 |
| flow F30 | Z2 ordinary or Z3 any to Z4 activation or slot write | None in epu; boot and update paths are eBoot and eFirmware | Not applicable | Not applicable |
| flow F31 | Z5 coding agent or CI identity to Z5 production signing key | epu CI holds no signing identity; signing runs only in an allowlisted release lane by an independent signer; no agent signs (ADR-205 decisions 8 and 9) | Yes, today | No signing key exists; workflow token is `contents: read` ([`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml)) |
| flow F32 | Z6 cloud or fleet to Z0 actuator | None in epu: no network path; the real-time tiles keep output ownership | Not applicable | Not applicable |
| flow F33 | Z3 model worker to arbitrary network or device node | AI tiles reach only memory and devices granted by an explicit accelerator contract, with IOMMU or equivalent enforcement and a sandbox negative test (flow matrix F33; ADR-207 decision 10) | Target (silicon) | Not applicable at R0.1 |
| flow F34 | MQTT any topic to Z0 raw actuation | None in epu: MQTT runs in `eos/net` (ADR-207 decision 6) | Not applicable | Not applicable |

## Identities, keys and signing (ADR-205)

- epu holds no signing identity and produces no signed artifact at this commit.
- ADR-205 decision 8: signing and evidence lanes run only in `release.yml`, `scheduled.yml` or `ci.yml`; signing identities are never available to pull-request CI.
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
- Release signing by an independent signer under ADR-205; no signing in pull-request CI (flow F31).
- For any silicon or FPGA prototype: the forbidden-flow controls in the table above, with enforcement and negative tests (ADR-207 decision 10).
- Admission rule: every component enters a profile only under the organisation's profile and security rules (ADR-207 decision 9). epu is in no profile today.

## Current state

The repository holds only public planning data, a standard-library checker and one read-only CI job in zone Z5. The controls in the "Controls present today" table are the ones present.

## Target state (v10.2.1)

The design asks for the required controls above to be in place before epu produces an HSI, RTL fixtures or any released artifact, and before any epu output is offered to a product (ADR-205, ADR-206, ADR-207, EI13, EI15).

## Gaps that are not security findings

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| No CODEOWNERS file, so no named owners or reviewers | No `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` at 0ce7ee5; OD-7 | [epu#4](https://github.com/embeddedos-org/epu/issues/4) |
| CI is not yet inside the allowlisted files with the workflow guard and approval gate | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | [epu#1](https://github.com/embeddedos-org/epu/issues/1) |
| The design package does not place EPU tile classes in trust zones, so the zone column above for Z0 and Z3 is this set's reading | [`design.md`](design.md) "G1-32 reference path"; ADR-207; EI30 owner list (no epu) | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) (same gap as in [DATA-FLOW.md](DATA-FLOW.md)) |
