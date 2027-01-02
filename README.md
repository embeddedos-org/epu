# EPU · Embedded Processing Unit

Architecture planning for the EPU, a proposed heterogeneous processor for EmbeddedOS (EoS) that combines CPU, real-time, DSP and AI cores. Architecture revision R0.1.

## Status

**Research / planning (R0.1).** No hardware, RTL, simulator, runtime or SDK code exists yet.

What exists and runs today:

- Twelve proposed core-mix profiles (JSON) across four generations.
- A host-side Python checker (`tools/profiles.py`) that validates those profiles and reports logical tile counts.
- Unit tests for the checker. GitHub Actions runs the checker and its tests on pushes to `master` and on tags, and on a pull request once it has an approving review.

The other directories hold short scope notes that describe planned work. A passing profile check is a structural check only. It provides no timing, area or silicon evidence (see [architecture decisions](docs/architecture/design.md)).

## What it does

- **One tree, many configurations.** Four generations (`gen1` to `gen4`), each with three tiers (Core, Pro, Max), give twelve profiles. Start with **g1-32**.
- **Core accounting by tile.** CPU, real-time and DSP cores are grouped in tiles of four. AI cores are grouped in tiles of eight. Fixed accelerators, vector lanes and DMA channels do not count as programmable cores.
- **Profile validation.** `tools/profiles.py` checks that:
  - exactly the twelve expected profile files exist under `configs/`;
  - each profile's `id` and `tier` match its roadmap slot, and its `revision` and `status` are `R0.1` and `proposed`;
  - each profile lists exactly the `cpu`, `rt`, `dsp` and `ai` core classes, each a positive whole number of tiles;
  - the core counts add up to the roadmap total for that slot;
  - no profile has a field other than `id`, `tier`, `revision`, `status` and `cores`.
- **Reference data path (design only).** The [architecture decisions](docs/architecture/design.md) describe the G1-32 path from board input through DSP feature extraction and bounded AI jobs to a real-time controller that keeps control of physical outputs when AI workers stall.

## Where it fits in EoS

EPU is a hardware research track in EoS (physical hardware layer). It is an optional compute target, not a dependency: EoS products must keep a working path without it. In the EoS design plan, reference boards belong in `ePhysicalAI-PCB-Hardware-Designs`, and EPU software support belongs in `eos` (drivers, real-time control plane) and `eAI` (accelerator delegates, weight management). This is a plan, not something built in this repository.

## Quick start

Requires Python 3.9 or newer. No third-party packages. Run from the repository root.

```sh
python3 tools/profiles.py                       # validate all 12 profiles, print tile counts
python3 tools/profiles.py g1-32                 # validate all, print one profile
python3 -m unittest discover -s verification    # run the checker's unit tests
```

Expected output ends with `Validated 12 profiles`, and the unit test output ends with `OK`.

## Proposed programmable cores

| Profile | Tier | CPU | Real-time | DSP | AI | Total |
|---|---|---:|---:|---:|---:|---:|
| [g1-32](configs/gen1/g1-32.json) | Core | 4 | 4 | 8 | 16 | **32** |
| [g1-128](configs/gen1/g1-128.json) | Pro | 8 | 8 | 32 | 80 | **128** |
| [g1-256](configs/gen1/g1-256.json) | Max | 16 | 16 | 64 | 160 | **256** |
| [g2-64](configs/gen2/g2-64.json) | Core | 8 | 4 | 12 | 40 | **64** |
| [g2-256](configs/gen2/g2-256.json) | Pro | 16 | 16 | 48 | 176 | **256** |
| [g2-384](configs/gen2/g2-384.json) | Max | 24 | 24 | 72 | 264 | **384** |
| [g3-128](configs/gen3/g3-128.json) | Core | 8 | 8 | 24 | 88 | **128** |
| [g3-512](configs/gen3/g3-512.json) | Pro | 32 | 24 | 96 | 360 | **512** |
| [g3-768](configs/gen3/g3-768.json) | Max | 48 | 32 | 144 | 544 | **768** |
| [g4-256](configs/gen4/g4-256.json) | Core | 16 | 16 | 48 | 176 | **256** |
| [g4-1024](configs/gen4/g4-1024.json) | Pro | 64 | 32 | 192 | 736 | **1024** |
| [g4-1536](configs/gen4/g4-1536.json) | Max | 96 | 48 | 288 | 1104 | **1536** |

All profiles are marked `"status": "proposed"` at revision R0.1. Each JSON profile is authoritative for its mix. The roadmap totals are kept separately in `tools/profiles.py` and checked against the files. See the [contribution and revision rules](CONTRIBUTING.md) before changing the matrix.

## Repository layout

Each area except `configs/` and `tools/` has a short README describing its planned scope. Unless noted, the area contains no implementation yet.

| Area | Location | Scope | Contents today |
|---|---|---|---|
| System architecture | [docs/architecture/](docs/architecture/) | Core accounting, execution domains, interface revisions | [Architecture decisions R0.1](docs/architecture/design.md) |
| Instruction set | [specs/isa/](specs/isa/) | Base ISA, extensions, exceptions, conformance vectors | Planned |
| Core and SoC integration | [hardware/rtl/](hardware/rtl/) | Reusable cores, reset logic, top-level wiring | Planned |
| Network on chip | [hardware/noc/](hardware/noc/) | Endpoints, routing, traffic classes | Planned |
| Memory subsystem | [hardware/memory/](hardware/memory/) | Local SRAM, shared regions, DMA ownership | Planned |
| AI compute | [hardware/ai/](hardware/ai/) | Programmable workers, operators, arithmetic | Planned |
| Model packages | [software/weights/](software/weights/) | EPU requirements for model packages (managed in `eAI`) | Planned |
| Execution runtime | [software/runtime/](software/runtime/) | Capability discovery, package validation, job dispatch | Planned |
| Developer tools | [software/sdk/](software/sdk/) | Client bindings, diagnostics, samples | Planned |
| Simulation | [sim/](sim/) | Topology checks, functional models, trace replay | Planned |
| FPGA prototypes | [platforms/fpga/](platforms/fpga/) | Constraints, synthesis recipes, reduced tile builds | Planned |
| Reference boards | [platforms/boards/](platforms/boards/) | Boards used in EPU experiments (designs live in `ePhysicalAI-PCB-Hardware-Designs`) | Planned |
| Verification | [verification/](verification/) | Profile checks, reference vectors, fault cases | Profile checker unit tests |
| Measurements | [benchmarks/](benchmarks/) | Latency, bandwidth, energy records | Planned |
| Research records | [research/](research/) | Public experiments and reproducible results | Planned |
| Target data | [configs/](configs/) | Profile JSON files only | 12 profiles |
| Host utilities | [tools/](tools/) | Profile checker | `profiles.py` |

CI is defined in [.github/workflows/ci.yml](.github/workflows/ci.yml) and runs `python3 tools/profiles.py` and the unit tests, as in the quick start. [pr-policy.yml](.github/workflows/pr-policy.yml) checks that each pull request closes an issue in this repository.

## Documentation

- [Architecture decisions R0.1](docs/architecture/design.md): build dimensions, G1-32 reference path, tile composition, and the evidence required to advance from R0.1 planning to an R1.0 engineering sample.
- [Profile format](specs/profile-format.md): the fields of a profile JSON file.
- [Contributing](CONTRIBUTING.md): branch naming, how to change a profile or add a target, and what stays out of Git.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: change the JSON profile and this README's matrix together, add any new target to the roadmap in `tools/profiles.py`, and run both quick-start checks before opening a pull request. Include the profile ID, revision, affected paths and evidence type in the pull request.

## License

MIT License. Copyright (c) 2026 EmbeddedOS (EoS) Research Foundation. See [LICENSE](LICENSE).
