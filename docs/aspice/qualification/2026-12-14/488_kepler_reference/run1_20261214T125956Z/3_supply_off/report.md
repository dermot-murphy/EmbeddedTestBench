# Bench test report: Kepler reference run (DFU) - supply off

| Field | Value |
|---|---|
| Result | **PASS** |
| Bench | Bench PC (Windows) |
| Specification | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\supply_off.yaml |
| benchtools | 0.05.0000 at d62a424d0675 |
| Started | 2026-12-14T13:30:40+00:00 |
| Duration | 0.52 s |
| Tests | 1 passed, 0 failed, 0 errored, 0 skipped (of 1) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| psu | PSU | Gpd3303D | GPD-3303D | V1.09 | COM11 |

## All tests

### The supply's output is off, tracking independent

Result: **PASS** | Duration: 0.524 s

| Measurement | Value | Limit | Result |
|---|---|---|---|
| output_off | 0 | = 0 | PASS |
| still_independent | independent | = "independent" | PASS |

