# epu: Architecture document set

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## System architecture

Define core accounting, execution domains and interface revisions. Start with the G1-32 integration boundary.

Current scope is architecture planning and host-side configuration checks. See the [project guide](../../README.md).

The paragraphs above are the original scope note for this directory and still apply. The rest of this file adds the sections that the EoS v10.2.1 [architecture template](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture-template.md) requires. The set uses the **short variant**: the repository holds twelve profile files, one Python checker and its tests, and scope notes for planned work (see [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md)).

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
```

## Role in the ecosystem

| Field | Value | Source |
| --- | --- | --- |
| Role | Processor cores and RTL research | [Adoption map](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/adoption-map.md) |
| Layer | L1 (silicon and physical), which names "epu and eFPGA research" | [architecture.md §1](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md) layer table |
| Milestones | X1 to X4 parallel research; no product gate depends on them | [Glossary](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/glossary.md) |
| EnviroSense | Research only, not on the critical path and not a blocker | ADR-209 |
| Revision in this repository | R0.1 (research and planning) | [`README.md`](../../README.md), [`design.md`](design.md) |

The repository README states the same position: "an optional compute target, not a dependency" ([`README.md`](../../README.md), section "Where it fits in EoS").

## Audited maturity

**Experimental** (Phase 1 audit of 2026-12-15, as printed in the adoption map). ADR-208 sets the proposed floor for Experimental as "cataloged or described; architecture set started". This document set does not change the maturity level.

## Document index

| File | Content |
| --- | --- |
| [README.md](README.md) | This entry point and link-back |
| [SYSTEM-OVERVIEW.md](SYSTEM-OVERVIEW.md) | Purpose, scope, context, targets |
| [COMPONENT-DESIGN.md](COMPONENT-DESIGN.md) | Directories, the checker and planned blocks |
| [DATA-FLOW.md](DATA-FLOW.md) | Profile JSON, roadmap, checker output |
| [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md) | Tooling, CI and organisation neighbours |
| [EXECUTION-FLOW.md](EXECUTION-FLOW.md) | Checker, tests, CI and end-to-end stages |
| [ERROR-HANDLING.md](ERROR-HANDLING.md) | Checker errors, exit codes, pass and fail |
| [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md) | Assets, boundaries, controls |
| [design.md](design.md) | Existing architecture decisions R0.1 (build dimensions, G1-32 reference path, tile composition, revision evidence ladder) |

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

epu consumes no organisation contract today. EB:B17 also cites EC11 (model bundle and task); the contract index does not list epu as a producer or consumer of EC11.

## Backlog items owned

| Item | Title | Issue | Role |
| --- | --- | --- | --- |
| EI13 | Silicon and accelerator research interface | [embeddedos-org/epu#3](https://github.com/embeddedos-org/epu/issues/3) | Primary |
| EB:B17 | Silicon and model compilation adapters | [embeddedos-org/ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567) | Co-owner |

Other open issue in this repository: [embeddedos-org/epu#1](https://github.com/embeddedos-org/epu/issues/1) (consolidate CI workflows into the allowlisted files; approval-gated PR CI/CD).

## Repository-local ADRs

No ADR directory (`decisions/` or `docs/adr/`) exists at this commit. [`design.md`](design.md) records the R0.1 architecture decisions as prose; it is not a numbered ADR log. When the log is added, local records keep local numbers and must not reuse the organisation range ADR-201 to ADR-210.

## Organisation design

- Package: <https://github.com/embeddedos-org/.github/tree/master/docs/ecosystem>
- End-to-end flow: <https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/end-to-end-flow.md>
- Adoption issue: [embeddedos-org/epu#4](https://github.com/embeddedos-org/epu/issues/4)
- Backlog issues: [EI13, epu#3](https://github.com/embeddedos-org/epu/issues/3); [EB:B17, ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567)

## How to keep the set current

1. When a change touches `configs/`, `tools/`, `verification/` or `.github/workflows/`, or when a planned area gains code, update the matching file here in the same pull request.
2. Re-run the two quick-start checks from the [project guide](../../README.md) and update "Last verified against" with the new commit.
3. Cite only paths that exist on `master`; write "not verified" where evidence is missing.
4. Close a gap row only with a link to the merged change or issue.
5. Keep security findings out of these files (see [SECURITY-ARCHITECTURE.md](SECURITY-ARCHITECTURE.md)).

## Gap tracking

The gaps in this set that no existing backlog item covered are tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) (one checklist; P1 gaps have their own linked issues). Organisation-level gaps found in the same pass became backlog items EI27 to EI35 in the [ecosystem backlog](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/backlog/ecosystem-backlog.yaml).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| No ADR log and no ratification records for ADR-206 (R) and ADR-209 (ref) | No `decisions/` or `docs/adr/` directory at 0ce7ee5; ADR-206 and ADR-209 ratification tables | [epu#4](https://github.com/embeddedos-org/epu/issues/4) |
| No CODEOWNERS file | No `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` at 0ce7ee5; adoption map row and ADR-206 ask for one; OD-7 | [epu#4](https://github.com/embeddedos-org/epu/issues/4) |
| The adoption map row names no architecture variant (full, standard or short); this set assumes the short variant | `adoption-map.md` epu row, "Architecture documents" column | fixed in embeddedos-org/.github#44 (short variant) |
