# epu: System overview

- Status: Proposed
- Last verified against: master at 0ce7ee5
- Organisation design: EoS v10.2.1 (`.github/docs/ecosystem/`)

## Purpose and scope

epu (Embedded Processing Unit) is the organisation's home for processor architecture research: a proposed heterogeneous processor that combines CPU, real-time, DSP and AI cores ([`README.md`](../../README.md)). Under ADR-206 epu owns processor architecture, ISA, cores and processor verification, while eFPGA owns the configurable fabric and ePhysicalAI-PCB-Hardware-Designs owns boards.

At revision R0.1 the repository holds:

- twelve proposed core-mix profiles across four generations (`configs/gen1/` to `configs/gen4/`);
- a host-side structural checker, [`tools/profiles.py`](../../tools/profiles.py);
- four unit tests for the checker, [`verification/test_profiles.py`](../../verification/test_profiles.py);
- one CI workflow, [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml);
- the R0.1 architecture decisions in [`design.md`](design.md);
- one-paragraph scope notes for planned areas (`specs/isa/`, `hardware/*/`, `software/*/`, `sim/`, `platforms/*/`, `benchmarks/`, `research/`).

## Out of scope

- Any claim of timing, area, power or silicon behaviour. [`design.md`](design.md) states that "a passing profile check provides no timing, area or silicon evidence".
- Board facts, ECAD and MCAD (ePhysicalAI-PCB-Hardware-Designs, ADR-206).
- Configurable fabric (eFPGA, ADR-206).
- HAL and drivers (extend `eos/hal` and `eos/drivers`, ADR-206).
- Model bundles and tensor runtime (eAI, EC11 and ADR-207).
- Being a dependency of any product or release (ADR-206, ADR-209).

## Context diagram

```mermaid
flowchart LR
  subgraph epu["epu (this repository)"]
    CFG["configs/genN/*.json"]
    CHK["tools/profiles.py"]
    DOC["docs/architecture/design.md"]
  end
  DEV["Contributor"] -->|"pull request"| epu
  GHA["GitHub Actions (profiles.yml)"] -->|"runs checker and tests"| CHK
  EFPGA["eFPGA (fabric research)"] -.->|"proposed: pin epu roadmap (ADR-206)"| CFG
  HW["ePhysicalAI-PCB-Hardware-Designs (boards)"] -.->|"target: EC04 co-producer"| EC04["EC04 HSI (not present)"]
  epu -.->|"target: EC04 producer"| EC04
  EC04 -.->|"consumers"| EOS["eos HAL and drivers, EoSim"]
  EBUILD["ebuild (EB:B17 adapters)"] -.->|"target: RTL simulation fixture"| epu
  STACK["embeddedos-stack (inventory)"] -.->|"lists epu"| epu
```

Solid arrows exist today. Dotted arrows are design targets or references held in other repositories.

## Deployment or build targets

There is no hardware, RTL, simulator, runtime or SDK build ([`README.md`](../../README.md), "Status"). The only executable target is the host Python checker, run as `python3 tools/profiles.py` and `python3 -m unittest discover -s verification` from the repository root, on `ubuntu-latest` in CI ([`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml)). The README asks for Python 3.9 or newer; the CI job does not pin a Python version, so the 3.9 minimum is not verified.

## Current state

- Research and planning only, revision R0.1; each profile carries `"status": "proposed"` and `"revision": "R0.1"` (for example [`configs/gen1/g1-32.json`](../../configs/gen1/g1-32.json)).
- The checker validates file set, identity, tier, core classes, tile multiples and roadmap totals ([`tools/profiles.py`](../../tools/profiles.py), function `validate` and `main`). A local run at 0ce7ee5 printed `Validated 12 profiles` and the tests reported `Ran 4 tests ... OK`.
- No release tags and no GitHub releases exist.
- No ADR directory and no CODEOWNERS file exist.

## Target state (v10.2.1)

- epu remains a research home at milestones X1 to X4 and is never mandatory (ADR-206, ADR-209, EI13).
- epu publishes its roadmap in a pinnable form so that eFPGA pins it instead of copying it (ADR-206 ratification consequence, EI13).
- epu becomes a producer of the EC04 hardware/software interface for its cores, with register revision, reset, side effects, privilege, bus, IRQ/DMA, timing, units and errata (contract index EC04 minimum semantics).
- X1 needs one measured commodity bottleneck; X2 needs a verified RTL or FPGA fixture and HSI revision (EI13). EB:B17 needs one pinned RTL simulation or synthesis fixture driven through an ebuild adapter.
- Evidence follows ADR-208: separate dimensions, typed receipts, no borrowed passes.

## Gaps

| Gap | Evidence | Tracked by |
| --- | --- | --- |
| No measured commodity bottleneck or workload trace (X1 baseline, R0.2 modeling) | [`benchmarks/README.md`](../../benchmarks/README.md) and [`research/README.md`](../../research/README.md) are scope notes only; [`design.md`](design.md) revision table | EI13 ([epu#3](https://github.com/embeddedos-org/epu/issues/3)) |
| README states a Python 3.9 minimum that CI does not exercise | [`README.md`](../../README.md) "Quick start"; [`.github/workflows/profiles.yml`](../../.github/workflows/profiles.yml) uses the runner's default `python3` | [epu#4](https://github.com/embeddedos-org/epu/issues/4) step "Keep README claims consistent with evidence" |
| The composer inventory describes epu as a `desktop` entry with `testCommand` `echo "No test command defined"`, while epu has a real check command | embeddedos-stack `ecosystem.json` epu entry (checked in a local checkout at bf799e0); [`README.md`](../../README.md) "Quick start" | EI01 ([embeddedos-stack#66](https://github.com/embeddedos-org/embeddedos-stack/issues/66)), OD-1 |
