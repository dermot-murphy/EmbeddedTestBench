# Kepler reference run: FAIL

| Item | Value |
|---|---|
| Started (UTC) | 20261214T125956Z |
| benchtools | 0.05.0000, commit d62a424d0675caef4745d4f39f0e181fa20af1d6 |
| Kepler plugin | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\plugins\kepler, ref d62a424d0675caef4745d4f39f0e181fa20af1d6 |
| innovateuk-sensor | Sensoteq/innovateuk-sensor at V11.05.0000, commit 533434bb2ccc8b9d043af479c97b66f8dd50276a (clone U:\GitHub\EmbeddedTestBench_Kepler\innovateuk-sensor-V11.05.0000) |
| Firmware | Kepler V11.05.0000, PCB V4X, RELEASE, with bootloader and SoftDevice; sent as the application package KAPPAX_APP_SDK17_PCB_V4X_RELEASE_OTA.zip (SHA-256 76771d1147b579e01617cd7d7508bf3f4fac3f7d37f16f4ff2ce6322e1b2cf4c) by BLE DFU: U:\PrivateWork\Sensoteq\Kepler\reference_images\V11.05.0000\KAPPAX_APP_SDK17_PCB_V4X_RELEASE-plus-bl-and-softdevice.hex |
| Firmware SHA-256 | 75a14e8ebfbcf264c449beeaca5145dd1710c75b4b8eaf581bdeb2e9dde6a102 |
| Firmware version | V11.05.0000 |
| Sensor | 5C168B (CE:CD:99:EE:91:C1) |
| Probe's UICR ID | none: the J-Link is not on the bench (owner, 2026-12-14) (word -) |
| Bench | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\benches\bench_pc.yaml |
| Backup | none: no J-Link; the owner chose to leave 5C168B on V11.05.0000 |

| Step | File | Result | Exit | Folder |
|---|---|---|---|---|
| supply on, BLE DFU, version | kepler_reference_dfu.yaml | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\1_dfu |
| Kepler document | software/test/bench/release_since_v10_00_0000/session_a_c.md | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\2_kepler_01_session_a_c |
| Kepler document | software/test/bench/release_since_v10_00_0000/session_e.md | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\2_kepler_02_session_e |
| Kepler document | software/test/bench/release_since_v10_00_0000/session_v10.md | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\2_kepler_03_session_v10 |
| Kepler document | software/test/bench/release_since_v10_00_0000/session_f_h_k.md | FAIL | 1 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\2_kepler_04_session_f_h_k |
| Kepler spec | software/test/bench/tx_988_routine_start_refusals_nack/tx_988_routine_start_refusals_nack.yaml | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\2_kepler_05_tx_988_routine_start_refusals_nack |
| Kepler spec | software/test/bench/tx_1289_iocntrl_release_on_disconnect/tx_1289_iocntrl_release_on_disconnect.yaml | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\2_kepler_06_tx_1289_iocntrl_release_on_disconnect |
| supply off | supply_off.yaml | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\release-v0-05-0000-3d1be8\results\kepler_reference\20261214T125956Z\3_supply_off |
