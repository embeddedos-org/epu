# Profile format · R0.1

Each file under [configs/](../configs/) describes one proposed core mix. The path is `configs/gen<N>/<id>.json`. [tools/profiles.py](../tools/profiles.py) checks the files; the [project guide](../README.md) lists what it verifies.

| Field | Type | Meaning |
|---|---|---|
| `id` | string | `g<generation>-<total cores>`, the same as the file name without `.json` |
| `tier` | string | `Core`, `Pro` or `Max`: the first, second or third total of that generation |
| `revision` | string | Architecture revision that the profile belongs to, now `R0.1` |
| `status` | string | `proposed` for every profile at R0.1 |
| `cores` | object | Number of programmable cores in each class |

`cores` has exactly these four keys. Each value is a count of cores, not tiles, and is a positive whole multiple of the tile size.

| Key | Class | Cores per tile |
|---|---|---:|
| `cpu` | CPU | 4 |
| `rt` | Real-time | 4 |
| `dsp` | DSP | 4 |
| `ai` | AI | 8 |

The four counts add up to the total in `id`. Fixed accelerators, vector lanes and DMA channels are not counted (see [architecture decisions](../docs/architecture/design.md)).

A total alone does not identify a mix: `g1-256`, `g2-256` and `g4-256` all have 256 cores. Refer to a profile by its `id` and `revision`.
