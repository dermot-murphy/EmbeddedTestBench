# Bench test report: Kepler J-Link backup and restore

| Field | Value |
|---|---|
| Result | **ERROR** |
| Bench | Bench PC (Windows) |
| Specification | specs/_guard_other.yaml |
| benchtools | 0.04.0000 at ad758b2218e5 |
| Parameters | backup_dir = results/bench_471_472/guard_refuses/backup, reply_timeout_s = 45.0, scan_s = 60.0, sensor_address = E4:69:B9:0F:6B:3C, sensor_id = 5C314E |
| Plugin | kepler at ad758b2218e5 (U:\GitHub\EmbeddedTestBench\.claude\worktrees\bench-471-472\plugins\kepler) |
| Started | 2026-12-10T18:47:45+00:00 |
| Duration | 63.80 s |
| Tests | 0 passed, 0 failed, 0 errored, 0 skipped (of 0) |

## Instruments

| Alias | Event | Driver | Model | Firmware | Resource |
|---|---|---|---|---|---|
| dongle | BLE | NordicDongle | PCA10059 | 1.8.0 (built 2026-11-17T09:36:12Z) | COM10 |
| probe | JLINK | JLinkProbe | J-Link | J-Link ARM V8 compiled Nov 28 2014 13:44:46 | jlink:// |

## Suite setup failed

```
setup step 'dongle.command': an expectation was not met
```

No test was run: every measurement after an unknown setup would be meaningless.

