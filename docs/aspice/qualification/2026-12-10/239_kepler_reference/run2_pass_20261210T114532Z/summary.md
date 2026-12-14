# Kepler reference run: PASS

| Item | Value |
|---|---|
| Started (UTC) | 20261210T114532Z |
| benchtools | 0.04.0000, commit ac68912f76525223166a58254f3849411f21fa43 |
| Kepler plugin | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\plugins\kepler, ref ac68912f76525223166a58254f3849411f21fa43 |
| innovateuk-sensor | Sensoteq/innovateuk-sensor at V11.05.0000, commit 533434bb2ccc8b9d043af479c97b66f8dd50276a (clone U:\GitHub\EmbeddedTestBench_Kepler\innovateuk-sensor-V11.05.0000) |
| Firmware | Kepler V11.05.0000, PCB V4X, RELEASE, with bootloader and SoftDevice: U:\PrivateWork\Sensoteq\Kepler\reference_images\V11.05.0000\KAPPAX_APP_SDK17_PCB_V4X_RELEASE-plus-bl-and-softdevice.hex |
| Firmware SHA-256 | 75a14e8ebfbcf264c449beeaca5145dd1710c75b4b8eaf581bdeb2e9dde6a102 |
| Firmware version | V11.05.0000 |
| Sensor | 5C168B (CE:CD:99:EE:91:C1) |
| Probe's UICR ID | 5C168B (word 005c168b) |
| Bench | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\benches\bench_pc.yaml |
| Backup | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\1_before\backup\20261210T114551Z |

| Step | File | Result | Exit | Folder |
|---|---|---|---|---|
| backup, reference image, version | specs\qualification\kepler_reference.yaml | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\1_before |
| Kepler document | software/test/bench/release_since_v10_00_0000/session_a_c.md | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\2_kepler_01_session_a_c |
| Kepler document | software/test/bench/release_since_v10_00_0000/session_e.md | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\2_kepler_02_session_e |
| Kepler document | software/test/bench/release_since_v10_00_0000/session_v10.md | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\2_kepler_03_session_v10 |
| Kepler document | software/test/bench/release_since_v10_00_0000/session_f_h_k.md | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\2_kepler_04_session_f_h_k |
| Kepler spec | software/test/bench/tx_988_routine_start_refusals_nack/tx_988_routine_start_refusals_nack.yaml | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\2_kepler_05_tx_988_routine_start_refusals_nack |
| Kepler spec | software/test/bench/tx_1289_iocntrl_release_on_disconnect/tx_1289_iocntrl_release_on_disconnect.yaml | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\2_kepler_06_tx_1289_iocntrl_release_on_disconnect |
| restore and restore check | specs\qualification\kepler_reference_restore.yaml | PASS | 0 | U:\GitHub\EmbeddedTestBench\.claude\worktrees\kepref-run\results\kepler_reference\20261210T114532Z\3_restore |

Restore check:

| Check | Value | Limit | Result |
|---|---|---|---|
| images_verified | 1.0 | = 1 | PASS |
| flash_as_backed_up | 1.0 | = 1 | PASS |
| uicr_as_backed_up | 1.0 | = 1 | PASS |
| sensor_found | 1.0 | = 1 | PASS |
| version_as_before | V11.04.0000-455-G343680195 | = "V11.04.0000-455-G343680195" | PASS |
| sha_as_before | 343680195 | = "343680195" | PASS |
| id_as_before | 0x5C168B | = "0x5C168B" | PASS |
| config_as_before | FACTORY | = "FACTORY" | PASS |
