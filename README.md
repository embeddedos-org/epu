# EPU · Embedded Processing Unit

Proposed home **embeddedos-org/epu** · Architecture revision R0.1

One source tree supports four generations and twelve configurations. Start with **g1-32**. The runnable portion checks profile consistency and reports tile counts. Hardware, firmware and simulation directories describe planned work.

## Quick start

From the extracted epu directory, use Python 3.9 or newer. No third-party packages are required.

```sh
python3 tools/profiles.py
python3 tools/profiles.py g1-32
python3 -m unittest discover -s verification
```

## Source map

| Original proposal | Location | Scope |
|---|---|---|
| epu | [docs/architecture/](docs/architecture/) | System architecture |
| epu-isa | [specs/isa/](specs/isa/) | Instruction set |
| epu-rtl | [hardware/rtl/](hardware/rtl/) | Core and SoC integration |
| epu-noc | [hardware/noc/](hardware/noc/) | Network on chip |
| epu-memory | [hardware/memory/](hardware/memory/) | Memory subsystem |
| epu-ai | [hardware/ai/](hardware/ai/) | AI compute |
| epu-weights | [software/weights/](software/weights/) | Model packages |
| epu-runtime | [software/runtime/](software/runtime/) | Execution runtime |
| epu-sdk | [software/sdk/](software/sdk/) | Developer tools |
| epu-sim | [sim/](sim/) | Simulation |
| epu-fpga | [platforms/fpga/](platforms/fpga/) | FPGA prototypes |
| epu-verification | [verification/](verification/) | Verification |
| epu-benchmarks | [benchmarks/](benchmarks/) | Measurements |
| epu-boards | [platforms/boards/](platforms/boards/) | Reference boards |
| epu-research | [research/](research/) | Research records |

The root README introduces the program. [Architecture decisions](docs/architecture/design.md) govern all modules. The tools directory holds host utilities. The configs directory contains only target data. GitHub Actions runs the same checks for every proposed change.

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

Each JSON profile is authoritative for its mix. The roadmap totals are checked independently. See [contribution and revision rules](CONTRIBUTING.md) before changing the matrix.
