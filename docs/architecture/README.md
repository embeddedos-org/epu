# epu: Architecture document set

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## System architecture

Define core accounting, execution domains and interface revisions. Start with the G1-32 integration boundary.

Current scope is architecture planning and host-side configuration checks. See the [project guide](../../README.md).

The paragraphs above are the original scope note for this directory (present at 0ce7ee5) and still apply. The rest of this file adds the sections that the EoS v10.2.1 [architecture template](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture-template.md) requires. The set uses the **short variant** (adoption map row; fixed in embeddedos-org/.github#44). The repository holds twelve profile files, one Python checker and its tests, one CI workflow, the R0.1 decisions and scope notes for thirteen planned areas; this set describes each of them (see the coverage table below).

```mermaid
flowchart LR
  R["README.md (this file)"] --> SO["SYSTEM-OVERVIEW.md"]
  R --> CD["COMPONENT-DESIGN.md"]
  R --> DF["DATA-FLOW.md"]
  R --> DG["DEPENDENCY-GRAPH.md"]
  R --> EF["EXECUTION-FLOW.md"]
  R --> EH["ERROR-HANDLING.md"]
  R --> SA["SECURITY-ARCHITECTURE.md"]
  R --> D["design.md (R0.1 decisions)"]
  R -.-> ORG["embeddedos-org/.github docs/ecosystem"]
  ORG -.->|"catalog, register, flow matrix, diagrams, stages, contracts"| TR["Design-flow traceability (this file)"]
```

## Role in the ecosystem

| Field | Value | Source |
| --- | --- | --- |
| Role | Processor cores and RTL research | [Adoption map](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/adoption-map.md) |
| Layer | L1 (silicon and physical), which names "epu and eFPGA research" | [architecture.md §1.2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md) layer table |
| Ownership | "Processor architecture, ISA, IP, memory and interconnect, candidate RTL, processor verification"; must not become a "mandatory silicon dependency" or "unqualified production control" | architecture.md §2 ownership table |
| Milestones | X1 to X4 parallel research; no product gate depends on them | [Glossary](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/glossary.md); hardware reference §12 |
| EnviroSense | Research only, not on the critical path and not a blocker | ADR-209 |
| Revision in this repository | R0.1 (research and planning) | [`README.md`](../../README.md), [`design.md`](design.md) |

The repository README states the same position: "an optional compute target, not a dependency" ([`README.md`](../../README.md), section "Where it fits in EoS").

## Audited maturity

**Experimental** (Phase 1 audit of 2026-12-15, as printed in the adoption map). ADR-208 decision 4 sets the proposed floor for Experimental as "cataloged or described; architecture set started". This document set does not change the maturity level.

## Document index

| File | Content |
| --- | --- |
| [README.md](README.md) | This entry point, design-flow traceability and link-back |
| [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md) | Purpose, scope, design placement, context, targets |
| [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) | One subsection per subsystem (19), checker internals, planned hardware blocks |
| [DATA-FLOW.md](DATA-FLOW.md) | Profile format, derived tile counts, flow-matrix rows, eFPGA copy |
| [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) | Tooling and pins, CI, organisation neighbours |
| [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Checker, tests, CI, revision ladder and X gates, diagrams 05, 07 and 08 |
| [ERROR-HANDLING.md](ERROR-HANDLING.md) | Checker errors, exit codes, tests per error, pass and fail |
| [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) | Assets, zones, forbidden flows F28 to F34, controls |
| [design.md](design.md) | Existing architecture decisions R0.1 (build dimensions, G1-32 reference path, tile composition, revision evidence ladder) |

### In-repository design documents

Every design document in the repository at 0ce7ee5, reconciled with this set and the organisation design. No repository-local ADR exists.

| Document | Relation to this set | Detail |
| --- | --- | --- |
| [`docs/architecture/design.md`](design.md) | Agrees, with one tracked conflict and two gaps | Tile composition agrees and is tested (`test_reference`). The G1-32 path agrees with ADR-207 decision 1 (local control authority). The sentence "The SDK uses the runtime, which loads packages from the weight manager. Board and FPGA targets supply platform bindings" conflicts with ADR-206 decisions 1 and 3 and EC11 (tracked: [epu#5](https://github.com/embeddedos-org/epu/issues/5), EI33). The revision ladder is not mapped to X1 to X4, and the on-chip path has no zone placement (gaps in [EXECUTION-FLOW.md](EXECUTION-FLOW.md) and [DATA-FLOW.md](DATA-FLOW.md)). The only edit made by this set is a table-separator fix for the linter |
| `docs/architecture/README.md` at 0ce7ee5 (original scope note) | Superseded by this file, with its text kept verbatim in "System architecture" | Extended, not replaced |
| [`README.md`](../../README.md) (project guide) | Agrees | Already places boards in ePhysicalAI-PCB-Hardware-Designs and software support in eos and eAI; its Python 3.9 minimum is not exercised in CI (tracked: [epu#4](https://github.com/embeddedos-org/epu/issues/4)) |
| [`CONTRIBUTING.md`](../../CONTRIBUTING.md) | Agrees | Release tags such as `v0.1.0` are described but not yet used (tracked: EI13) |
| [`platforms/boards/README.md`](../../platforms/boards/README.md), [`software/weights/README.md`](../../software/weights/README.md), [`software/runtime/README.md`](../../software/runtime/README.md) | Conflict with ADR-206 and EC11 | Tracked: [epu#5](https://github.com/embeddedos-org/epu/issues/5), EI33 |
| [`software/sdk/README.md`](../../software/sdk/README.md), [`sim/README.md`](../../sim/README.md) | No placement in the organisation design | Gap in [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) |
| [`specs/isa/README.md`](../../specs/isa/README.md), [`hardware/rtl/README.md`](../../hardware/rtl/README.md), [`hardware/noc/README.md`](../../hardware/noc/README.md), [`hardware/memory/README.md`](../../hardware/memory/README.md), [`hardware/ai/README.md`](../../hardware/ai/README.md), [`platforms/fpga/README.md`](../../platforms/fpga/README.md), [`benchmarks/README.md`](../../benchmarks/README.md), [`research/README.md`](../../research/README.md), [`verification/README.md`](../../verification/README.md) | Agree | Each matches an epu responsibility in architecture.md §2 or ADR-206 decision 2; `platforms/fpga/` stays limited to epu-core prototypes (eFPGA owns fabric and bitstreams) |

### Subsystem coverage

| Subsystem | Path | Where described | Status |
| --- | --- | --- | --- |
| Profile data | `configs/` | [COMPONENT-DESIGN.md §1](COMPONENT-DESIGN.md#1-profile-data-configs), [DATA-FLOW.md](DATA-FLOW.md) | Implemented; described |
| Profile checker | `tools/profiles.py` | [COMPONENT-DESIGN.md §2](COMPONENT-DESIGN.md#2-profile-checker-toolsprofilespy), [ERROR-HANDLING.md](ERROR-HANDLING.md), [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Implemented; described |
| Checker tests | `verification/` | [COMPONENT-DESIGN.md §3](COMPONENT-DESIGN.md#3-checker-tests-verification), [ERROR-HANDLING.md](ERROR-HANDLING.md) | Implemented; described |
| CI | `.github/workflows/profiles.yml` | [COMPONENT-DESIGN.md §4](COMPONENT-DESIGN.md#4-ci-githubworkflowsprofilesyml), [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Implemented; described |
| Architecture decisions and this set | `docs/architecture/` | [COMPONENT-DESIGN.md §5](COMPONENT-DESIGN.md#5-architecture-decisions-and-this-set-docsarchitecture), this file | Document; reconciled above |
| Project guide and policy files | `README.md`, `CONTRIBUTING.md`, `LICENSE`, `.gitignore` | [COMPONENT-DESIGN.md §6](COMPONENT-DESIGN.md#6-project-guide-and-policy-files) | Document; described |
| Instruction set | `specs/isa/` | [COMPONENT-DESIGN.md §7](COMPONENT-DESIGN.md#7-instruction-set-specsisa) | Scope note; described |
| Core and SoC integration | `hardware/rtl/` | [COMPONENT-DESIGN.md §8](COMPONENT-DESIGN.md#8-core-and-soc-integration-hardwarertl) | Scope note; described |
| Network on chip | `hardware/noc/` | [COMPONENT-DESIGN.md §9](COMPONENT-DESIGN.md#9-network-on-chip-hardwarenoc) | Scope note; described |
| Memory subsystem | `hardware/memory/` | [COMPONENT-DESIGN.md §10](COMPONENT-DESIGN.md#10-memory-subsystem-hardwarememory) | Scope note; described |
| AI compute | `hardware/ai/` | [COMPONENT-DESIGN.md §11](COMPONENT-DESIGN.md#11-ai-compute-hardwareai) | Scope note; described |
| Model packages | `software/weights/` | [COMPONENT-DESIGN.md §12](COMPONENT-DESIGN.md#12-model-packages-softwareweights) | Scope note; conflicts with EC11 (tracked) |
| Execution runtime | `software/runtime/` | [COMPONENT-DESIGN.md §13](COMPONENT-DESIGN.md#13-execution-runtime-softwareruntime) | Scope note; conflicts with ADR-207 decision 3 (tracked) |
| Developer tools | `software/sdk/` | [COMPONENT-DESIGN.md §14](COMPONENT-DESIGN.md#14-developer-tools-softwaresdk) | Scope note; no design placement (gap) |
| Simulation | `sim/` | [COMPONENT-DESIGN.md §15](COMPONENT-DESIGN.md#15-simulation-sim) | Scope note; no explicit design placement (gap) |
| FPGA prototypes | `platforms/fpga/` | [COMPONENT-DESIGN.md §16](COMPONENT-DESIGN.md#16-fpga-prototypes-platformsfpga) | Scope note; described |
| Reference boards | `platforms/boards/` | [COMPONENT-DESIGN.md §17](COMPONENT-DESIGN.md#17-reference-boards-platformsboards) | Scope note; conflicts with ADR-206 (tracked) |
| Measurements | `benchmarks/` | [COMPONENT-DESIGN.md §18](COMPONENT-DESIGN.md#18-measurements-benchmarks) | Scope note; described |
| Research records | `research/` | [COMPONENT-DESIGN.md §19](COMPONENT-DESIGN.md#19-research-records-research) | Scope note; described |

## Design-flow traceability

Each row traces epu to one element of the organisation design flow material: the [component catalog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/component-catalog.md), the [capability register](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/capability-register.md), the [flow matrix](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/baseline/flow-matrix.csv), the ecosystem [diagrams](https://github.com/embeddedos-org/.github/tree/master/docs/ecosystem/diagrams), the [end-to-end flow](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md) stages and the [contract index](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/contracts/contract-index.csv). Flow-matrix flows are written "flow Fnn"; register IDs are written bare.

| Kind | Design element | epu's part | Status | Evidence or reason |
| --- | --- | --- | --- | --- |
| Catalog cluster | Silicon/RTL/IP/analog/PDK (epu: RTL and IP) | Implementation home for processor RTL and IP; acceptance via X gates, simulation, coverage, STA, prototype or silicon | Not implemented | Planning data only: [`configs/`](../../configs/), [`design.md`](design.md); [`hardware/rtl/README.md`](../../hardware/rtl/README.md) is a scope note |
| Catalog cluster | Interconnect/clock/reset/DMA (home: ePhysicalAI-PCB-Hardware-Designs and eos) | On-chip NoC and DMA scope notes; architecture.md §2 gives epu "memory and interconnect", the catalog does not name epu | Not implemented | [`hardware/noc/README.md`](../../hardware/noc/README.md), [`hardware/memory/README.md`](../../hardware/memory/README.md); owner mismatch recorded as a gap in [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md) |
| Catalog family | L hardware (ePhysicalAI-PCB-Hardware-Designs, epu, eFPGA, eos, EoSim) | One of five homes | Partial | Profile data and checker exist; no hardware artifact |
| Register | HW28 ASIC synthesis, DFT and physical signoff (conditional epu, X3) | Owner (conditional) | Not implemented | Not applicable at R0.1: X3 needs rights, partner and funding (EI13) |
| Register | HW29 fab, package, silicon characterization (conditional epu and partner, X4) | Owner (conditional) | Not implemented | Not applicable at R0.1: requires X3 |
| Register | V1026 EPU hypothesis and measured comparison (epu and eAI research, X1 to X4) | Co-owner | Not implemented | [`benchmarks/README.md`](../../benchmarks/README.md) lists the record fields; no measurement exists |
| Register | HW23 RTL style, lint and simulation; HW24 assertions, formal, CDC and RDC; HW25 coverage and V&V (owners "hardware research", "hardware verification") | Owner by architecture.md §4.3 ("Processor ISA, ABI, cores, RTL": epu, X1 to X2); the register names no repository | Not implemented | No RTL; owner naming recorded as a gap in [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md) |
| Register | HW03 HSI and register-map versioning (ePhysicalAI-PCB-Hardware-Designs and eos-specs) | Producer of the core HSI under EC04; the register omits epu | Not implemented | [`specs/isa/README.md`](../../specs/isa/README.md) scope note; same gap |
| Register | HW26 FPGA constraints and bitstream (eFPGA research) | Not the owner; `platforms/fpga/` keeps epu-core prototypes only | Not applicable | [`platforms/fpga/README.md`](../../platforms/fpga/README.md) |
| Register | L08 accelerator runtime, J05 accelerator manager, V1016 accelerator delegate ABI (eAI and eos) | Not the owner; hardware side only | Not applicable | [`software/runtime/README.md`](../../software/runtime/README.md) plans overlapping scope (tracked: EI33) |
| Register | V1017 heterogeneous contention and timing (eos, ePhysicalAI-PCB-Hardware-Designs, eAI) | Not the owner; related NoC test intent | Not applicable | [`hardware/noc/README.md`](../../hardware/noc/README.md): "control latency during sustained AI transfers" |
| Flow | flow F24 Z5 CI to Z5 independent signer | Producer of a release candidate (target) | Not implemented | No release path at 0ce7ee5 ([DATA-FLOW.md](DATA-FLOW.md)) |
| Flow | flow F31 CI identity to signing key (forbidden) | Must deny | Partial | No key; `contents: read` in [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml); no negative test |
| Flow | flow F01, flow F02, flow F04, flow F05 | Carry on chip or enable in hardware (target) | Not implemented | [`design.md`](design.md) G1-32 steps 1 to 5; no zone placement in the design (gap in [DATA-FLOW.md](DATA-FLOW.md)) |
| Flow | flow F28, flow F33 (forbidden) | Must deny in hardware (target) | Not implemented | [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) |
| Flow | flow F29, flow F30, flow F32, flow F34 (forbidden) | None, except flow F29 if security IP is integrated | Not applicable | No key store, update path, network or MQTT role planned in epu |
| Diagram | `diagrams/02-ownership-and-dependencies.mmd`, node `HW` "ePhysicalAI-PCB-Hardware-Designs + epu + eFPGA" | Hardware group consuming the contract index and feeding ebuild | Partial | Profile data exists; nothing feeds ebuild yet (EB:B17) |
| Diagram | `diagrams/09-storage-and-silicon.mmd`, node `IP` "ISA, RTL, memory, interconnect: epu cores, eFPGA fabric", edge to `HSI` | Source of the reviewed HSI (EC04) | Not implemented | [`specs/isa/README.md`](../../specs/isa/README.md), [`hardware/rtl/README.md`](../../hardware/rtl/README.md) are scope notes |
| Diagram | `diagrams/08-qualification-lanes.mmd`, node `X` "X1-X4: native, epu, eFPGA research" | Research lane, only qualified outputs reach G9 | Not implemented | Before X1 ([EXECUTION-FLOW.md](EXECUTION-FLOW.md)) |
| Diagram | `diagrams/05-build-dag.mmd`, node `HSI` "Pinned HSI and board bindings" | Upstream HSI producer; the DAG has no RTL node | Not implemented | Gap in [EXECUTION-FLOW.md](EXECUTION-FLOW.md) |
| Diagram | `diagrams/07-update-feedback.mmd`, nodes `ISSUE` and `TEST` | Change control and allowlisted tests; no deployable artifact | Partial | Issues and CI exist; CI outside the allowlist ([epu#1](https://github.com/embeddedos-org/epu/issues/1)) |
| Diagram | `diagrams/01-ecosystem.mmd`, node `SW` "Build: native SDKs, eos, firmware, AI, RTL" | RTL build input (target) | Not implemented | No RTL |
| Diagram | `diagrams/00-end-to-end-flow.mmd`, node `S3` | Owning repository of processor research in stage 3 | Partial | Named in the stage; no epu evidence lane |
| Diagram | `diagrams/04-hardware-authorization.mmd`, `diagrams/06-runtime.mmd` | Zones for the target processor (Z0 and Z3 roles) | Not applicable today | [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) |
| Diagram | `baseline/diagrams/07-engineering.mmd`, node `X` "Parallel EPU hypothesis", then `F`, `G`, `T` | Hypothesis, FPGA verification, go or no-go, ASIC | Partial | Hypothesis only: [`README.md`](../../README.md), [`design.md`](design.md) |
| Diagram | `baseline/diagrams/08-gates.mmd`, nodes `X1` "EPU study X1" to `X4` | Gate chain | Not implemented | Before X1 |
| Diagram | `baseline/diagrams/02-hardware.mmd`, nodes `CPU`, `NPU`, `AX`, `DMA`, `BR`, `MCU` | The candidate block architecture (hardware reference §3.2) that the tiles in [`design.md`](design.md) refine | Not implemented | Scope notes only |
| Stage | Stage 3: hardware design and validation | Owning repository ("processor and fabric research, X1 to X4") | Partial | Named owner; no evidence lane (gap) |
| Stage | Stage 4: native build | EB:B17 adapters "come later"; epu not in the owning repositories | Not implemented | EB:B17 ([ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567)) |
| Stage | Stage 5: verification | RTL checks as an evidence kind | Not implemented | No RTL lane |
| Stage | Stage 12: feedback and change | Issues and ADRs | Partial | Open issues [epu#1](https://github.com/embeddedos-org/epu/issues/1), [epu#3](https://github.com/embeddedos-org/epu/issues/3), [epu#4](https://github.com/embeddedos-org/epu/issues/4), [epu#5](https://github.com/embeddedos-org/epu/issues/5) and [epu#7](https://github.com/embeddedos-org/epu/issues/7); no ADR log |
| Stage | Stages 1, 2, 6 to 11 | None: epu is in no plan, profile, release, factory, deployment or update | Not applicable | ADR-206, ADR-209 |
| Contract | EC04 hardware/software interface | Producer (with ePhysicalAI-PCB-Hardware-Designs and eFPGA) | Not implemented | No HSI artifact |
| Contract | EC06 test receipt | Produces receipts for its own lanes (target) | Not implemented | Logs only (tracked: EI28) |
| Contract | EC11 model bundle and task | None (eAI and eLLM) | Not applicable | Overlapping scope note tracked by EI33 |
| Contract | Profile and roadmap data consumed by eFPGA | Producer | No contract ID | Gap in [DATA-FLOW.md](DATA-FLOW.md) |

## Organisation ADRs

| ADR | Relation | Record in this repository | Status |
| --- | --- | --- | --- |
| [ADR-206](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-206-hardware-silicon-and-low-level-homes.md) Hardware, silicon and low-level homes | Ratify (R) | `decisions/RATIFY-ADR-206.md` (not present) | Not ratified |
| [ADR-209](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-209-envirosense-first-reference-product.md) EnviroSense first reference product | Reference (ref) | `decisions/RATIFY-ADR-209.md` (not present) | Not referenced yet |
| [ADR-205](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-205-separate-draft-evidence-generation-signing-and-field-authority.md), [ADR-207](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-207-runtime-domains-trust-zones-and-local-control-authority.md), [ADR-208](https://github.com/embeddedos-org/.github/blob/master/decisions/ADR-208-typed-evidence-per-target-operation-and-artifact.md) | Cited by these documents (signing, trust zones, evidence) | None required by the adoption map | Proposed at organisation level |

ADR-206 gives epu a specific consequence: publish the roadmap in a pinnable form and add an ADR log and CODEOWNERS.

## Contracts produced and consumed

| Contract | Role of epu | Today |
| --- | --- | --- |
| EC04 Hardware/software interface | Producer (with ePhysicalAI-PCB-Hardware-Designs and eFPGA); consumers are eos (HAL/drivers) and EoSim | No HSI artifact exists here; [`specs/isa/README.md`](../../specs/isa/README.md) is a scope note |
| EC06 Test receipt | Producer for its own evidence lanes (ADR-208) | No receipt; CI logs only |

epu consumes no organisation contract today. EB:B17 also cites EC11 (model bundle and task); the contract index does not list epu as a producer or consumer of EC11. The profile and roadmap data that eFPGA consumes has no contract ID (gap).

## Backlog items owned

| Item | Title | Issue | Role |
| --- | --- | --- | --- |
| EI13 | Silicon and accelerator research interface | [embeddedos-org/epu#3](https://github.com/embeddedos-org/epu/issues/3) | Primary |
| EB:B17 | Silicon and model compilation adapters | [embeddedos-org/ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567) | Co-owner |
| EI28 | Typed results and not-run reporting in component repositories | [embeddedos-org/.github#61](https://github.com/embeddedos-org/.github/issues/61) | Co-owner |
| EI33 | Owners for unassigned components and tracks | [embeddedos-org/.github#63](https://github.com/embeddedos-org/.github/issues/63) | Co-owner |

EI28 and EI33 list epu in their `owner_repo` in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml), and the adoption issue lists them. Other open issue in this repository: [embeddedos-org/epu#1](https://github.com/embeddedos-org/epu/issues/1) (consolidate CI workflows into the allowlisted files; approval-gated PR CI/CD).

## Repository-local ADRs

No ADR directory (`decisions/` or `docs/adr/`) exists at this commit. [`design.md`](design.md) records the R0.1 architecture decisions as prose; it is not a numbered ADR log (reconciled under "In-repository design documents"). When the log is added, local records keep local numbers and must not reuse the organisation range ADR-201 to ADR-210.

## Organisation design

- Package: <https://github.com/embeddedos-org/.github/tree/master/docs/ecosystem>
- End-to-end flow: <https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md>
- Adoption issue: [embeddedos-org/epu#4](https://github.com/embeddedos-org/epu/issues/4)
- Backlog issues: [EI13, epu#3](https://github.com/embeddedos-org/epu/issues/3); [EB:B17, ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567); [EI28, .github#61](https://github.com/embeddedos-org/.github/issues/61); [EI33, .github#63](https://github.com/embeddedos-org/.github/issues/63)

## How to keep the set current

1. When a change touches `configs/`, `tools/`, `verification/` or `.github/workflows/`, or when a planned area gains code, update the matching subsection of [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) and the coverage table in the same pull request.
2. When the organisation design changes (catalog, register, flow matrix, diagrams, stages, contracts), re-check the design-flow traceability table.
3. Re-run the two quick-start checks from the [project guide](../../README.md) and update "Last verified against" with the new commit.
4. Cite only paths that exist on `master`; write "not verified" where evidence is missing.
5. Close a gap row only with a link to the merged change or issue.
6. Keep security findings out of these files (see [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md)).

## Gap tracking

The gaps in this set that no existing backlog item covered are tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) (one checklist; P1 gaps have their own linked issues). Organisation-level gaps found in the same pass became backlog items EI27 to EI35 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml). Gaps found in the second pass (2026-12-16, design-flow traceability) are in the "Second pass" section of [epu#5](https://github.com/embeddedos-org/epu/issues/5); those whose fix belongs in the organisation design are tracked there by EI36 to EI40 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml) or by open decisions OD-13 to OD-16 ([open decisions](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/open-decisions.md)).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| No ADR log and no ratification records for ADR-206 (R) and ADR-209 (ref) | No `decisions/` or `docs/adr/` directory at 0ce7ee5; ADR-206 and ADR-209 ratification tables | [epu#4](https://github.com/embeddedos-org/epu/issues/4) |
| No CODEOWNERS file | No `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` at 0ce7ee5; adoption map row and ADR-206 ask for one; OD-7 | [epu#4](https://github.com/embeddedos-org/epu/issues/4) |
| Profile and roadmap data consumed by eFPGA has no contract-index row | [DATA-FLOW.md](DATA-FLOW.md) gaps | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| Register and roadmap owners for processor RTL work do not name epu (HW03, HW23 to HW25, X01 to X04) | [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md) gaps | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| No evidence lane for epu in stages 3 and 4 or diagram 05 | [EXECUTION-FLOW.md](EXECUTION-FLOW.md) gaps | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| `software/sdk/` and `sim/` have no design placement | [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) gaps | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| EPU tile classes are not placed in trust zones; the on-chip AI-to-controller path has no flow-matrix row | [DATA-FLOW.md](DATA-FLOW.md) gaps | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| Revision ladder R0.1 to R1.0 not mapped to X1 to X4 | [EXECUTION-FLOW.md](EXECUTION-FLOW.md) gaps | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
