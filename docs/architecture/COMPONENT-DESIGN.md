# epu: Component design

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Component table

"Implemented" means the path holds code or data used by the checker. "Scope note" means the path holds only a README describing planned work. No CODEOWNERS file exists, so the owner column records the organisation role, not a named person (OD-7).

| Component | Path | Responsibility | State | Owner |
| --- | --- | --- | --- | --- |
| Profile data | [`configs/`](../../configs/) | Twelve JSON profiles, one per generation and tier | Implemented | epu maintainers |
| Profile checker | [`tools/profiles.py`](../../tools/profiles.py) | Roadmap table (`ROADMAP`), tile sizes (`TILES`), `validate()` and CLI `main()` | Implemented | epu maintainers |
| Checker tests | [`verification/test_profiles.py`](../../verification/test_profiles.py) | Four `unittest` cases against `g1-32` | Implemented | epu maintainers |
| CI | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | Runs checker and tests on push and pull request | Implemented | epu maintainers |
| Architecture decisions | [`docs/architecture/design.md`](design.md) | Build dimensions, G1-32 reference path, tile composition, revision ladder | Document | epu maintainers |
| Instruction set | [`specs/isa/`](../../specs/isa/README.md) | Base ISA, extensions, exceptions, conformance vectors | Scope note | epu (ADR-206) |
| Core and SoC integration | [`hardware/rtl/`](../../hardware/rtl/README.md) | Cores, reset, top-level wiring | Scope note | epu (ADR-206) |
| Network on chip | [`hardware/noc/`](../../hardware/noc/README.md) | Endpoints, routing, traffic classes | Scope note | epu (ADR-206) |
| Memory subsystem | [`hardware/memory/`](../../hardware/memory/README.md) | SRAM, shared regions, DMA ownership | Scope note | epu (ADR-206) |
| AI compute | [`hardware/ai/`](../../hardware/ai/README.md) | Programmable workers, operators, arithmetic | Scope note | epu (ADR-206) |
| Model packages | [`software/weights/`](../../software/weights/README.md) | Model identity, digest, signature, rollback | Scope note | See gaps (EC11 is eAI's) |
| Execution runtime | [`software/runtime/`](../../software/runtime/README.md) | Capability discovery, package validation, job dispatch | Scope note | See gaps |
| Developer tools | [`software/sdk/`](../../software/sdk/README.md) | Client bindings, diagnostics, samples | Scope note | epu maintainers |
| Simulation | [`sim/`](../../sim/README.md) | Topology checks, functional models, trace replay | Scope note | epu maintainers |
| FPGA prototypes | [`platforms/fpga/`](../../platforms/fpga/README.md) | Constraints, synthesis recipes, reduced tile builds | Scope note | epu with eFPGA |
| Reference boards | [`platforms/boards/`](../../platforms/boards/README.md) | Pinouts, boot instructions, board drivers | Scope note | See gaps (boards are ePhysicalAI-PCB-Hardware-Designs) |
| Measurements | [`benchmarks/`](../../benchmarks/README.md) | Latency, bandwidth, energy records | Scope note | epu maintainers |
| Research records | [`research/`](../../research/README.md) | Public experiments and results | Scope note | epu maintainers |

## Public interfaces

| Interface | Form | Defined in |
| --- | --- | --- |
| Profile file | JSON object with keys `id`, `tier`, `revision`, `status`, `cores` (`cpu`, `rt`, `dsp`, `ai`) | [`configs/gen1/g1-32.json`](../../configs/gen1/g1-32.json) and the other eleven files |
| Checker CLI | `python3 tools/profiles.py [profile]` | [`tools/profiles.py`](../../tools/profiles.py) `main()` |
| Checker library | `validate(data, name, tier, total)` returns tile counts or raises `ValueError`; `ROOT`, `ROADMAP`, `TILES` | [`tools/profiles.py`](../../tools/profiles.py); imported by [`verification/test_profiles.py`](../../verification/test_profiles.py) |

No schema file describes the profile format; its shape is defined by the checker. No HSI, ISA, RTL or runtime interface exists yet.

## Component diagram

```mermaid
flowchart TB
  subgraph implemented["Implemented"]
    CFG["configs/genN/gN-T.json (12 files)"]
    RM["tools/profiles.py: ROADMAP and TILES"]
    VAL["tools/profiles.py: validate()"]
    MAIN["tools/profiles.py: main() CLI"]
    TST["verification/test_profiles.py"]
    CI[".github/workflows/profiles.yml"]
  end
  subgraph planned["Scope notes only"]
    ISA["specs/isa"]
    RTL["hardware/rtl, noc, memory, ai"]
    SW["software/runtime, sdk, weights"]
    SIM["sim"]
    PLAT["platforms/fpga, boards"]
  end
  MAIN --> RM
  MAIN --> CFG
  MAIN --> VAL
  TST --> VAL
  TST --> CFG
  CI --> MAIN
  CI --> TST
  ISA -.-> RTL
  RTL -.-> SIM
  RTL -.-> PLAT
  SW -.-> RTL
```

The dotted arrows follow the planned relations in [`design.md`](design.md) ("Hardware and simulation consume the same contracts", "Board and FPGA targets supply platform bindings").

## Extension points

- New profile or target: add a JSON file and a roadmap entry in `ROADMAP`, and update the README matrix ([`CONTRIBUTING.md`](../../CONTRIBUTING.md)).
- New core class or tile size: change `TILES` in [`tools/profiles.py`](../../tools/profiles.py) and every profile together; the checker requires exactly the `TILES` keys.
- Planned areas gain code in their existing directories, as listed in the [project guide](../../README.md) "Repository layout".

## Current state

Only profile data, the checker, its tests and CI are implemented. All hardware, specification, software, simulation and platform areas are scope notes ([`README.md`](../../README.md), "Repository layout").

## Target state (v10.2.1)

- Processor architecture, ISA, cores and processor verification stay in epu; board facts move to or stay in ePhysicalAI-PCB-Hardware-Designs; HAL and drivers stay in `eos/hal` and `eos/drivers` (ADR-206).
- Model package identity and admission belong to eAI under EC11; epu-specific accelerator delegates are planned in eAI per the root README ("Where it fits in EoS") and ADR-207 decision 4.
- One pinned RTL simulation or synthesis fixture (EB:B17) and an EC04 HSI revision for the cores (EI13).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| Scope notes plan artifacts that ADR-206 and EC11 assign to other repositories: board pinouts and board-specific drivers, model package identity, signature and rollback, and EoS adapters in epu; the root README already places boards in ePhysicalAI-PCB-Hardware-Designs and software support in eos and eAI | [`platforms/boards/README.md`](../../platforms/boards/README.md), [`software/weights/README.md`](../../software/weights/README.md), [`software/runtime/README.md`](../../software/runtime/README.md), [`README.md`](../../README.md) "Where it fits in EoS"; ADR-206 decisions 1 to 3; contract index EC11 | [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| No RTL and no pinned RTL simulation or synthesis fixture | [`hardware/rtl/README.md`](../../hardware/rtl/README.md) is a scope note; EB:B17 acceptance criteria | EB:B17 ([ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567)), EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| No named owners | No CODEOWNERS file at 0ce7ee5; OD-7 | [epu#4](https://github.com/embeddedos-org/epu/issues/4) |
