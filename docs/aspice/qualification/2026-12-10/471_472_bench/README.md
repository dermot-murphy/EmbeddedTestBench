# #471 and #472: the UICR guard and the flash time on hardware, 2026-12-10

Run on the bench PC on 2026-12-10, on the owner's instruction: "Do tests as needed to get both tickets ready to close pending merge". The owner's decisions for this run are quoted on #471 and #472:

- the J-Link was attached to 5C1712 for this test, "Temporary, for testing";
- the destructive run was approved: "Yes, run it";
- 5C1712 was powered by the J-Link only: "J-Link only".

## Set-up

| Item | Value |
|---|---|
| Probe | J-Link OB, S/N 682395790, `jlink://`, gdb backend; GDB from arm-gnu-toolchain-14.2 |
| Sensor on the probe | 5C1712, BLE `D1:8D:3B:4C:19:96`. UICR CUSTOMER[0] read `005c1712` before the run |
| Sensor power | the J-Link only; the PPK2 and the GPD-3303D outputs were off |
| Dongle | PCA10059 on COM10 |
| Code | a local merge of `origin/develop` (d149bf5), `fix/471-jlink-unit-5c168b` (c9ebc3a) and `fix/472-gdb-flash-time` (8bcee80); not pushed |
| Bench file | `benches/bench_pc.yaml` |

Before the run, an independent backup was taken with `nrfjprog --readcode ... --readuicr`. It and the run's own backup files are kept off the repository, in `U:\GitHub\EmbeddedTestBench_Backups\5C1712\`. No `.hex` file is in this folder.

## `guard_refuses/`: the guard stops a run whose sensor is not on the probe (#471)

This is a copy of `specs/kepler_backup_restore.yaml` whose `sensor_address` and `sensor_id` name the battery sensor 5C314E (`E4:69:B9:0F:6B:3C`). The probe is on 5C1712.

- Setup read the probe's ID: `probe_sensor_id` = 5C1712, PASS.
- 5C314E answered `RD ID` with `0x5C314E`. `the_sensor_is_the_one_on_the_probe` failed: "0x5C314E" != required "0x5C1712".
- The run ended in ERROR in setup. Nothing was backed up, erased or flashed. 5C314E was only scanned, linked to and asked `RD ID`.

An earlier attempt named 5C168B, whose supply was off. It also stopped in setup, before the comparison, because the link to an unpowered sensor failed. It was not kept.

## `run_gdb/`: backup, erase, restore and the restore check on 5C1712 (#471, #472)

A copy of `specs/kepler_backup_restore.yaml` with only `backup_dir` changed: **PASS, 4 of 4, in 171.58 s**.

- The guard passed: the probe read 5C1712, and the sensor at `D1:8D:3B:4C:19:96` answered `RD ID` with 0x5C1712.
- The restore check passed: `version_as_before` V11.04.0000-455-G343680195, `sha_as_before` 343680195, `id_as_before` 0x5C1712, `config_as_before` FACTORY.
- The flash time (#472). The restore's flash of the flash region logged:

  ```
  flashed 821888 bytes in 23 section(s) in 28.22 s (load, programming and symbols)
  ```

  In `events.log`:
  - `load` returned in 0.23 s;
  - the 4-byte read after it (`-data-read-memory-bytes 0x0 4`) was answered in 0.01 s, from the GDB Server's cache;
  - `-file-exec-and-symbols` took 27.96 s, until the "flashed" line.

  The programming happens at the symbol load. #479 therefore drops the read and stops the clock after the symbol load.
