# EPU architecture decisions · R0.1

## One implementation per reusable block

Keep one main branch. A generation selects a configuration. Board wiring belongs to a platform. A design revision records a change in behavior. These dimensions vary independently. For example, g1-256 and g4-256 share a total while using different mixes.

## G1-32 reference path

1. The board adapter timestamps input and transfers a buffer to DSP workers.
2. DSP workers publish features with a sequence number and an expiry time.
3. The runtime checks the model against the available AI workers and submits a bounded job.
4. The real-time controller rejects stale or invalid results and retains control of physical outputs. It must continue running when AI workers stall.
5. The CPU exports counters and errors asynchronously. Network availability is outside the control deadline.

## Composition and boundaries

The initial accounting model groups CPU, real-time and DSP cores in fours and AI cores in eights. G1-32 contains one CPU tile, one real-time tile, two DSP tiles and two AI tiles. A fixed accelerator, vector lane or DMA channel adds zero programmable cores. Revisit tile sizes after workload measurements.

Shared contracts belong in specs/. Hardware and simulation consume the same contracts. The SDK uses the runtime, which loads packages from the weight manager. Board and FPGA targets supply platform bindings. Verification compares observed outputs with independent reference vectors.

## Revisions and evidence

| Stage | Evidence required to advance |
| --- | --- |
| R0.1 planning | Twelve profiles pass structural checks. |
| R0.2 modeling | Record workload traces and compare latency and bandwidth for alternative mixes. |
| R0.3 functional | Replay the same inputs through a reference model and simulator. |
| R0.4–R0.6 RTL and FPGA | Verify one tile, then interconnect behavior under contention. Record prototype coverage. |
| R0.7–R0.9 integration | Measure EoS deadlines, inference quality, recovery and power on a named platform. |
| R1.0 engineering sample | Publish measured results, errata and the exact hardware revision. |

Use Gen 2 to evaluate cluster contention, Gen 3 to compare die partitioning and Gen 4 to measure inter-package traffic. A passing profile check provides no timing, area or silicon evidence.
