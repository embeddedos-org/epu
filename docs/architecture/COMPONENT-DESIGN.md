# epu: Component design

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Component table

"Implemented" means the path holds code or data that the checker reads or runs. "Scope note" means the path holds only a README describing planned work. No CODEOWNERS file exists, so the owner column records the organisation role, not a named person (OD-7). The "Design home" column says where the organisation design places the responsibility: [architecture.md §2](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md) gives epu "processor architecture, ISA, IP, memory and interconnect, candidate RTL, processor verification", and ADR-206 decision 2 gives epu "processor architecture, ISA, cores and processor verification".

| # | Component | Path | Responsibility | State | Owner | Design home |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Profile data | [`configs/`](../../configs/) | Twelve JSON core-mix profiles, one per generation and tier | Implemented | epu maintainers | epu (processor architecture, ADR-206) |
| 2 | Profile checker | [`tools/profiles.py`](../../tools/profiles.py) | Roadmap table, tile sizes, `validate()` and the CLI `main()` | Implemented | epu maintainers | epu |
| 3 | Checker tests | [`verification/`](../../verification/README.md) | Four `unittest` cases for `validate()` | Implemented | epu maintainers | epu (processor verification) |
| 4 | CI | [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) | Runs the checker and the tests on push and pull request | Implemented | epu maintainers | Allowlisted `ci.yml` (ADR-208 decision 5, [epu#1](https://github.com/embeddedos-org/epu/issues/1)) |
| 5 | Architecture decisions and this set | [`docs/architecture/`](README.md) | R0.1 decisions ([`design.md`](design.md)) and the EoS v10.2.1 set | Document | epu maintainers | epu (adoption map row) |
| 6 | Project guide and policy files | [`README.md`](../../README.md), [`CONTRIBUTING.md`](../../CONTRIBUTING.md), [`LICENSE`](../../LICENSE), [`.gitignore`](../../.gitignore) | Status, quick start, profile matrix, contribution and revision rules, MIT licence, ignore rules | Document | epu maintainers | epu |
| 7 | Instruction set | [`specs/isa/`](../../specs/isa/README.md) | Base ISA, extensions, exceptions, conformance vectors | Scope note | epu | epu (ISA, ADR-206) |
| 8 | Core and SoC integration | [`hardware/rtl/`](../../hardware/rtl/README.md) | Cores, reset logic, top-level wiring | Scope note | epu | epu (cores, candidate RTL) |
| 9 | Network on chip | [`hardware/noc/`](../../hardware/noc/README.md) | Endpoints, routing, traffic classes | Scope note | epu | epu (interconnect, architecture.md §2) |
| 10 | Memory subsystem | [`hardware/memory/`](../../hardware/memory/README.md) | Local SRAM, shared regions, DMA ownership, cache maintenance | Scope note | epu | epu (memory, architecture.md §2) |
| 11 | AI compute | [`hardware/ai/`](../../hardware/ai/README.md) | Programmable workers, operators, arithmetic | Scope note | epu | epu RTL; delegate in eAI, driver in eos (hardware reference §11) |
| 12 | Model packages | [`software/weights/`](../../software/weights/README.md) | Model identity, digest, signature, rollback | Scope note | See gaps | eAI and eLLM (EC11) |
| 13 | Execution runtime | [`software/runtime/`](../../software/runtime/README.md) | Capability discovery, package validation, job dispatch | Scope note | See gaps | eAI delegate and eos driver (ADR-207 decision 3; hardware reference §11) |
| 14 | Developer tools | [`software/sdk/`](../../software/sdk/README.md) | Client bindings, diagnostics, samples | Scope note | epu maintainers | Not placed (see gaps) |
| 15 | Simulation | [`sim/`](../../sim/README.md) | Topology checks, functional models, trace replay | Scope note | epu maintainers | Not placed explicitly: processor verification is epu's, system simulation is EoSim's (see gaps) |
| 16 | FPGA prototypes | [`platforms/fpga/`](../../platforms/fpga/README.md) | Constraints, synthesis recipes, reduced tile builds | Scope note | epu with eFPGA | epu cores on an FPGA prototype; fabric and bitstreams are eFPGA's (ADR-206, register HW26) |
| 17 | Reference boards | [`platforms/boards/`](../../platforms/boards/README.md) | Pinouts, boot instructions, board drivers | Scope note | See gaps | ePhysicalAI-PCB-Hardware-Designs and `eos/drivers` (ADR-206 decisions 1 and 3) |
| 18 | Measurements | [`benchmarks/`](../../benchmarks/README.md) | Latency, bandwidth, energy records | Scope note | epu maintainers | epu with eAI (register V1026) |
| 19 | Research records | [`research/`](../../research/README.md) | Public experiments and reproducible results | Scope note | epu maintainers | epu (X1 to X4 research, EI13) |

Vendored or third-party code: none (see [DEPENDENCY-GRAPH.md](DEPENDENCY-GRAPH.md)).

## Public interfaces

| Interface | Form | Defined in | Consumers today |
| --- | --- | --- | --- |
| Profile file | JSON object: `id` (string), `tier` (string), `revision` (string), `status` (string), `cores` (object with integer `cpu`, `rt`, `dsp`, `ai`) | [`configs/gen1/g1-32.json`](../../configs/gen1/g1-32.json) and the other eleven files | The checker; eFPGA keeps a copied table of the totals (see [DATA-FLOW.md](DATA-FLOW.md)) |
| Checker CLI | `python3 tools/profiles.py [profile]`; one optional positional argument, plus argparse's `-h` | [`tools/profiles.py`](../../tools/profiles.py) `main()` | Contributors, CI |
| Checker library | `validate(data, name, tier, total)` returns `{class: tiles}` or raises `ValueError`; module constants `ROOT`, `ROADMAP`, `TILES` | [`tools/profiles.py`](../../tools/profiles.py) | [`verification/test_profiles.py`](../../verification/test_profiles.py) imports `ROOT` and `validate` |

No schema file describes the profile format; its shape is defined by the checker. No HSI, ISA, RTL, runtime or SDK interface exists yet.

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
  subgraph docs["Documents"]
    DES["docs/architecture/design.md"]
    GUIDE["README.md, CONTRIBUTING.md"]
  end
  subgraph planned["Scope notes only"]
    ISA["specs/isa"]
    RTL["hardware/rtl, noc, memory, ai"]
    SW["software/runtime, sdk, weights"]
    SIM["sim"]
    PLAT["platforms/fpga, boards"]
    MEAS["benchmarks, research"]
  end
  MAIN --> RM
  MAIN --> CFG
  MAIN --> VAL
  TST --> VAL
  TST --> CFG
  CI --> MAIN
  CI --> TST
  GUIDE -.->|"matrix copied by hand"| CFG
  DES -.->|"tile rule"| RM
  ISA -.-> RTL
  CFG -.->|"selected profile"| RTL
  CFG -.->|"same profile"| SIM
  RTL -.-> PLAT
  SW -.-> RTL
  RTL -.-> MEAS
```

The dotted arrows follow the planned relations in [`design.md`](design.md) ("Hardware and simulation consume the same contracts", "Board and FPGA targets supply platform bindings"), [`hardware/rtl/README.md`](../../hardware/rtl/README.md) ("Consume the selected profile") and [`sim/README.md`](../../sim/README.md) ("Read the same profile as hardware integration").

## Subsystems

### 1. Profile data: `configs/`

- **Path:** [`configs/gen1/`](../../configs/gen1/g1-32.json) to [`configs/gen4/`](../../configs/gen4/g4-256.json), twelve files named `gN-T.json`, where `N` is the generation and `T` the total programmable core count.
- **Responsibility:** the authoritative core mix of each proposed target ([`README.md`](../../README.md): "Each JSON profile is authoritative for its mix").
- **Public interface:** the JSON shape in the interface table above. Every file has `"revision": "R0.1"` and `"status": "proposed"`.
- **Internal structure:** one directory per generation and three tiers per generation (Core, Pro, Max). The mix per file, as cpu, rt, dsp, ai:

| Generation | Core | Pro | Max |
| --- | --- | --- | --- |
| gen1 | g1-32: 4, 4, 8, 16 | g1-128: 8, 8, 32, 80 | g1-256: 16, 16, 64, 160 |
| gen2 | g2-64: 8, 4, 12, 40 | g2-256: 16, 16, 48, 176 | g2-384: 24, 24, 72, 264 |
| gen3 | g3-128: 8, 8, 24, 88 | g3-512: 32, 24, 96, 360 | g3-768: 48, 32, 144, 544 |
| gen4 | g4-256: 16, 16, 48, 176 | g4-1024: 64, 32, 192, 736 | g4-1536: 96, 48, 288, 1104 |

- **Dependencies:** none; it is data. The totals must match `ROADMAP` in [`tools/profiles.py`](../../tools/profiles.py), and the matrix in [`README.md`](../../README.md) is a hand-maintained copy ([`CONTRIBUTING.md`](../../CONTRIBUTING.md)).
- **Tests:** every file is validated by `main()` on each CI run; [`verification/test_profiles.py`](../../verification/test_profiles.py) loads `g1-32.json` directly.

```mermaid
flowchart LR
  subgraph G1["gen1"]
    A1["g1-32 Core"]
    A2["g1-128 Pro"]
    A3["g1-256 Max"]
  end
  subgraph G2["gen2"]
    B1["g2-64 Core"]
    B2["g2-256 Pro"]
    B3["g2-384 Max"]
  end
  subgraph G3["gen3"]
    C1["g3-128 Core"]
    C2["g3-512 Pro"]
    C3["g3-768 Max"]
  end
  subgraph G4["gen4"]
    D1["g4-256 Core"]
    D2["g4-1024 Pro"]
    D3["g4-1536 Max"]
  end
  RM["ROADMAP: one row per generation"] --> G1
  RM --> G2
  RM --> G3
  RM --> G4
```

[`design.md`](design.md) assigns each later generation a study purpose: Gen 2 for cluster contention, Gen 3 for die partitioning, Gen 4 for inter-package traffic. No file records those studies yet.

### 2. Profile checker: `tools/profiles.py`

- **Path:** [`tools/profiles.py`](../../tools/profiles.py) (46 lines, standard library only). `tools/` has no `__init__.py`; the tests import it as a namespace package with the repository root on the import path.
- **Responsibility:** show that the twelve profiles are structurally consistent with the roadmap and the tile rule, and print logical tile counts.
- **Public interface:** `ROOT` (repository root, `Path(__file__).resolve().parents[1]`); `ROADMAP` (four `(Core, Pro, Max)` totals: `(32,128,256)`, `(64,256,384)`, `(128,512,768)`, `(256,1024,1536)`); `TILES` (`cpu=4, rt=4, dsp=4, ai=8`); `validate(data, name, tier, total)`; `main()`.
- **Internal structure:** `main()` builds the expected path map from `ROADMAP`, compares it with `rglob("*.json")` under `configs/`, checks the optional profile argument, then loads and validates every profile in roadmap order and prints the selected line or all lines. `validate()` checks, in order: `id` and `tier`; `cores` is a dict whose keys equal the `TILES` keys; each count is an `int` (exact type, so `bool` is rejected), positive and a whole multiple of its tile size; the sum equals the roadmap total. It returns `count // tile_size` per class. It does not read `revision` or `status`.
- **Dependencies:** `argparse`, `json`, `pathlib` (Python standard library).
- **Tests:** [`verification/test_profiles.py`](../../verification/test_profiles.py) covers `validate()` with four cases. No unit test calls `main()` (file-set check, argument check, output format); `main()` runs as the first CI step.

```mermaid
flowchart TD
  ARGS["argparse: optional profile"] --> EXP["expected map from ROADMAP: path to name, tier, total"]
  EXP --> SET{"rglob configs/*.json equals expected set?"}
  SET -->|"no"| PE1["parser.error: missing or unexpected profiles"]
  SET -->|"yes"| ARG{"profile argument absent or a known stem?"}
  ARG -->|"no"| PE2["parser.error: unknown profile"]
  ARG -->|"yes"| LOOP["for each expected path in roadmap order"]
  LOOP --> LOAD["json.loads(path.read_text())"]
  LOAD --> V1{"id and tier match?"}
  V1 -->|"no"| X1["ValueError: identity or tier mismatch"]
  V1 -->|"yes"| V2{"cores keys equal TILES keys?"}
  V2 -->|"no"| X2["ValueError: invalid core classes"]
  V2 -->|"yes"| V3{"each count int, positive, multiple of tile?"}
  V3 -->|"no"| X3["ValueError: invalid class tile allocation"]
  V3 -->|"yes"| V4{"sum equals roadmap total?"}
  V4 -->|"no"| X4["ValueError: expected total cores"]
  V4 -->|"yes"| PR["print line if selected or no argument"]
  PR --> LOOP
  LOOP -->|"done"| END["print Validated 12 profiles"]
```

### 3. Checker tests: `verification/`

- **Path:** [`verification/test_profiles.py`](../../verification/test_profiles.py) and the scope note [`verification/README.md`](../../verification/README.md) ("profile checks, reference vectors, fault cases and regression plans").
- **Responsibility:** unit tests for the checker. Reference vectors and fault cases for processor behaviour are planned, not present.
- **Public interface:** `python3 -m unittest discover -s verification`, run from the repository root.
- **Internal structure:** class `Profiles(unittest.TestCase)`; `setUp` loads `configs/gen1/g1-32.json`; helper `check()` calls `validate(self.data, "g1-32", "Core", 32)`. Cases: `test_reference` (expects tiles `cpu=1, rt=1, dsp=2, ai=2`), `test_wrong_total` (adds 8 AI cores), `test_partial_tile_with_correct_total` (`cpu=5, rt=3`), `test_wrong_generation` (`id` becomes `g2-32`).
- **Dependencies:** `unittest`, `json`, `tools.profiles`.
- **Tests:** this is the test suite. A local run at 0ce7ee5 (Python 3.15.0) reported `Ran 4 tests ... OK`.

### 4. CI: `.github/workflows/profiles.yml`

- **Path:** [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml).
- **Responsibility:** run both quick-start checks on every push and pull request.
- **Public interface:** workflow `EPU profiles`, job `validate`.
- **Internal structure:** trigger `[push, pull_request]`; top-level `permissions: contents: read`; `runs-on: ubuntu-latest`; steps `actions/checkout@v4`, `python3 tools/profiles.py`, `python3 -m unittest discover -s verification`. No `setup-python`, no matrix, no `timeout-minutes`, no artifact upload.
- **Dependencies:** GitHub-hosted runner and `actions/checkout`.
- **Tests:** not applicable; see [EXECUTION-FLOW.md](EXECUTION-FLOW.md).

### 5. Architecture decisions and this set: `docs/architecture/`

- **Path:** [`design.md`](design.md) and the eight files of this set.
- **Responsibility:** [`design.md`](design.md) records the R0.1 decisions: independent build dimensions (generation selects a configuration, board wiring belongs to a platform, a design revision records a change in behaviour), the five-step G1-32 reference path, tile composition and the R0.1 to R1.0 evidence ladder. This set adds the organisation view. How the two agree is in the README section "In-repository design documents".
- **Dependencies:** none.
- **Tests:** the G1-32 tile composition in [`design.md`](design.md) ("one CPU tile, one real-time tile, two DSP tiles and two AI tiles") is asserted by `test_reference` in [`verification/test_profiles.py`](../../verification/test_profiles.py). Nothing else in [`design.md`](design.md) is tested.

### 6. Project guide and policy files

- **Paths:** [`README.md`](../../README.md), [`CONTRIBUTING.md`](../../CONTRIBUTING.md), [`LICENSE`](../../LICENSE), [`.gitignore`](../../.gitignore).
- **Responsibility:** state status and scope ("Research / planning (R0.1)"), the quick start, the proposed-core matrix, the repository layout and the place in EoS ("an optional compute target, not a dependency"); contribution rules (change the JSON and the README matrix together, add new targets to `ROADMAP`, keep keys and restricted hardware files outside Git); MIT licence; ignore rules.
- **Dependencies:** the README matrix duplicates `configs/`; nothing checks the copy.
- **Tests:** none.

### 7. Instruction set: `specs/isa/`

- **Path:** [`specs/isa/README.md`](../../specs/isa/README.md).
- **Responsibility (planned):** "the base ISA, optional extensions, exception behavior and executable conformance vectors before choosing a core implementation". [`design.md`](design.md) also puts shared contracts in `specs/`.
- **Public interface:** none yet. Target: the EC04 hardware/software interface for the cores (register revision, reset, side effects, privilege, bus, IRQ/DMA, timing, units and errata, per the contract index) and ISA conformance vectors.
- **Dependencies (target):** consumed by `hardware/rtl/` and `sim/`, and outside the repository by eos (HAL and drivers) and EoSim (EC04 consumers).
- **Tests:** none.

### 8. Core and SoC integration: `hardware/rtl/`

- **Path:** [`hardware/rtl/README.md`](../../hardware/rtl/README.md).
- **Responsibility (planned):** compose reusable cores, reset logic and top-level wiring; consume the selected profile; connect the sibling blocks `noc/`, `memory/` and `ai/`.
- **Public interface:** none yet. Target: RTL and one pinned simulation or synthesis fixture driven through an ebuild adapter (EB:B17).
- **Dependencies (target):** `specs/isa/`, `configs/`, sibling hardware blocks.
- **Tests:** none. Target verification for this artifact class: pinned simulation on a real test fixture, assertions, formal and equivalence checks, CDC and RDC where justified, functional and code coverage ([architecture.md §4.3](https://github.com/embeddedos-org/.github/blob/master/docs/ecosystem/architecture.md); register HW23 to HW25).

### 9. Network on chip: `hardware/noc/`

- **Path:** [`hardware/noc/README.md`](../../hardware/noc/README.md).
- **Responsibility (planned):** endpoints, routing and traffic classes; "test forward progress and control latency during sustained AI transfers".
- **Public interface:** none yet. Target protocol choices and their error, timeout and access rules follow the hardware reference §3.3 (AXI, AHB, APB, NoC and alternatives).
- **Dependencies (target):** `hardware/rtl/`, `hardware/memory/`.
- **Tests:** none.

### 10. Memory subsystem: `hardware/memory/`

- **Path:** [`hardware/memory/README.md`](../../hardware/memory/README.md).
- **Responsibility (planned):** local SRAM, shared regions, DMA ownership and cache maintenance; "test a producer and consumer exchanging one buffer".
- **Public interface:** none yet. Target: the memory map and the DMA and cache ownership that EC04 carries to eos (registers HW06 and HW07 cover the software side and are eos-owned).
- **Dependencies (target):** `hardware/noc/`, `hardware/rtl/`.
- **Tests:** none.

### 11. AI compute: `hardware/ai/`

- **Path:** [`hardware/ai/README.md`](../../hardware/ai/README.md).
- **Responsibility (planned):** programmable workers, supported operators and arithmetic; "compare an integer kernel against a software reference before scaling".
- **Public interface:** none yet. The design separates the accelerator hardware (epu RTL), the kernel driver (eos) and the tensor job interface (eAI delegate) (hardware reference §11, row "AI accelerator"; register V1016 is eAI's).
- **Dependencies (target):** `hardware/memory/`, `hardware/noc/`.
- **Tests:** none.

```mermaid
flowchart TB
  subgraph target["Target: planned hardware blocks from design.md and the scope notes"]
    ISA2["specs/isa: ISA, exceptions, conformance vectors"]
    TOP["hardware/rtl: cores, reset, top level"]
    CPU["CPU tiles, 4 cores each"]
    RTT["real-time tiles, 4 cores each"]
    DSP["DSP tiles, 4 cores each"]
    AIT["AI tiles, 8 cores each"]
    NOC["hardware/noc: endpoints, routing, traffic classes"]
    MEM["hardware/memory: SRAM, shared regions, DMA, cache"]
  end
  PROF["configs: selected profile"] --> TOP
  ISA2 --> TOP
  TOP --> CPU
  TOP --> RTT
  TOP --> DSP
  TOP --> AIT
  CPU --> NOC
  RTT --> NOC
  DSP --> NOC
  AIT --> NOC
  NOC --> MEM
  TOP -.->|"EC04 HSI (target)"| EOS["eos HAL and drivers, EoSim"]
```

Target diagram. The tile sizes come from `TILES` in [`tools/profiles.py`](../../tools/profiles.py); the blocks come from the `hardware/*/README.md` scope notes. None of the blocks exists.

### 12. Model packages: `software/weights/`

- **Path:** [`software/weights/README.md`](../../software/weights/README.md).
- **Responsibility (planned in the repository):** model identity, digest, signature, precision, tensor shapes, runtime compatibility and rollback; large binaries outside Git.
- **Design placement:** model bundles are EC11, produced by eAI and eLLM; model admission and the tensor runtime are eAI's (ADR-207 decision 3). The root [`README.md`](../../README.md) already places weight management in eAI. This planned scope is a tracked gap (EI33).
- **Tests:** none.

### 13. Execution runtime: `software/runtime/`

- **Path:** [`software/runtime/README.md`](../../software/runtime/README.md).
- **Responsibility (planned in the repository):** discover capabilities, validate packages, dispatch jobs and expire stale results; "keep EoS adapters here".
- **Design placement:** accelerator delegate in eAI and driver in eos (hardware reference §11; registers L08 and J05). Package validation is EC11 admission in eAI. Tracked gap (EI33).
- **Tests:** none.

### 14. Developer tools: `software/sdk/`

- **Path:** [`software/sdk/README.md`](../../software/sdk/README.md).
- **Responsibility (planned):** client bindings, diagnostic tools and sample applications that "depend on public runtime interfaces only".
- **Design placement:** none. The hardware reference §11 puts "Build, SDK, RTL generation" in ebuild plus hardware-repository CI, and accelerator delegates in eAI; neither says whether EPU client bindings and diagnostics stay in epu. Recorded as a gap below.
- **Tests:** none.

### 15. Simulation: `sim/`

- **Path:** [`sim/README.md`](../../sim/README.md).
- **Responsibility (planned):** read the same profile as hardware integration; topology checks first, then functional models and trace replay.
- **Design placement:** partial. ADR-206 gives epu "processor verification"; the hardware reference §11 puts "HIL and simulation" in EoSim "plus hardware verification tooling". The design does not say whether an EPU functional model and trace replay belong in epu or EoSim. Recorded as a gap below.
- **Tests:** none.

### 16. FPGA prototypes: `platforms/fpga/`

- **Path:** [`platforms/fpga/README.md`](../../platforms/fpga/README.md).
- **Responsibility (planned):** constraints, synthesis recipes and reduced tile builds; "record how much of the target fits and which units are emulated".
- **Design placement:** an FPGA prototype of epu cores fits X2 ("verified RTL and measured FPGA comparison", hardware reference §12). FPGA constraints and bitstreams as an artifact class are eFPGA's (ADR-206, register HW26). The boundary holds if `platforms/fpga/` keeps only epu-core prototype recipes.
- **Tests:** none.

### 17. Reference boards: `platforms/boards/`

- **Path:** [`platforms/boards/README.md`](../../platforms/boards/README.md).
- **Responsibility (planned in the repository):** pinouts, boot instructions and board-specific drivers; "use E84 for software experiments".
- **Design placement:** board facts are ePhysicalAI-PCB-Hardware-Designs' and drivers are `eos/drivers` (ADR-206 decisions 1 and 3). Tracked gap (EI33).
- **Tests:** none.

### 18. Measurements: `benchmarks/`

- **Path:** [`benchmarks/README.md`](../../benchmarks/README.md).
- **Responsibility (planned):** records with profile, revision, toolchain, workload hash, input shape, run count, p99 latency, deadline misses, bandwidth and energy per inference; estimates labelled separately.
- **Design placement:** register V1026 "EPU hypothesis and measured comparison" (epu with eAI research, X1 to X4) and the X1 exit evidence "measured commodity bottleneck" (EI13).
- **Tests:** none; no measurement exists.

### 19. Research records: `research/`

- **Path:** [`research/README.md`](../../research/README.md).
- **Responsibility (planned):** public experiments, hypotheses and reproducible results; confidential invention disclosures stay outside the public repository.
- **Design placement:** X1 to X4 research (EI13; baseline roadmap rows X01 to X04).
- **Tests:** none.

## Extension points

- New profile or target: add a JSON file and a roadmap entry in `ROADMAP`, and update the README matrix ([`CONTRIBUTING.md`](../../CONTRIBUTING.md)). A new tier name also needs a change to the `("Core","Pro","Max")` tuple in `main()`.
- New core class or tile size: change `TILES` in [`tools/profiles.py`](../../tools/profiles.py) and every profile together; the checker requires exactly the `TILES` keys.
- Planned areas gain code in their existing directories, as listed in the [project guide](../../README.md) "Repository layout", except where the design homes the responsibility elsewhere (subsections 12, 13 and 17).

## Current state

Only profile data, the checker, its tests and CI are implemented. All hardware, specification, software, simulation, platform, measurement and research areas are scope notes ([`README.md`](../../README.md), "Repository layout").

## Target state (v10.2.1)

- Processor architecture, ISA, cores, memory and interconnect, candidate RTL and processor verification stay in epu; board facts move to or stay in ePhysicalAI-PCB-Hardware-Designs; HAL and drivers stay in `eos/hal` and `eos/drivers` (ADR-206; architecture.md §2).
- Model package identity and admission belong to eAI under EC11 (ADR-207 decision 3); artifacts planned in epu that ADR-206 and EC11 assign elsewhere are moved or dropped (EI33).
- One pinned RTL simulation or synthesis fixture (EB:B17) and an EC04 HSI revision for the cores (EI13).
- Conditional later work: ASIC synthesis, DFT and physical signoff (register HW28, X3) and fabrication, packaging and silicon characterization (register HW29, X4), only with rights, signoff, partner and funding (EI13).

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| Scope notes plan artifacts that ADR-206 and EC11 assign to other repositories: board pinouts and board-specific drivers, model package identity, signature and rollback, and EoS adapters in epu | [`platforms/boards/README.md`](../../platforms/boards/README.md), [`software/weights/README.md`](../../software/weights/README.md), [`software/runtime/README.md`](../../software/runtime/README.md), [`README.md`](../../README.md) "Where it fits in EoS"; ADR-206 decisions 1 to 3; contract index EC11 | [epu#5](https://github.com/embeddedos-org/epu/issues/5); EI33 ([.github#63](https://github.com/embeddedos-org/.github/issues/63)) |
| `software/sdk/` and `sim/` have no placement in the organisation design: the design homes the SDK in ebuild and simulation in EoSim, gives epu "processor verification", and does not say whether EPU client bindings, a functional model or trace replay stay in epu | [`software/sdk/README.md`](../../software/sdk/README.md), [`sim/README.md`](../../sim/README.md); hardware reference §11 rows "Build, SDK, RTL generation" and "HIL and simulation"; ADR-206 decision 2; EI33 acceptance criteria name only ADR-206 and EC11 artifacts | tracked in [epu#5](https://github.com/embeddedos-org/epu/issues/5) |
| No RTL and no pinned RTL simulation or synthesis fixture | [`hardware/rtl/README.md`](../../hardware/rtl/README.md) is a scope note; EB:B17 acceptance criteria | EB:B17 ([ebuild#567](https://github.com/embeddedos-org/ebuild/issues/567)), EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| No named owners | No CODEOWNERS file at 0ce7ee5; OD-7 | [epu#4](https://github.com/embeddedos-org/epu/issues/4) |
