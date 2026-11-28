# ECR-001 — Established-reference calibration correction

**Status:** Authorized for investigation, incremental implementation and verification; not deployment.  
**Baseline:** threshold-onset release.  
**Authority:** AGENTS.md, HANDOFF.md §6, TASKS.md and STATUS.md. This request supplements those files; it does not supersede their safeguards. Derived from the original engineering handoff and migration tasks. The full earlier chat is not independently verified here; no previous candidate is certified.

## 1. Objective and evidence

Correct the failure to recover an established ON reference that no longer matches a stable signal, without sacrificing fast readiness or touch rejection. Also eliminate the Comp advisory compiler warning as a separately reviewable change.

Recorded observations (HANDOFF.md):

| Event | Evidence |
|---|---|
| Nov 27 15:47 BS L2 | SAME_READY 6550 ms; negative overlong peaks 107/109; CALIBRATE_DEFER ref 2518.6, median 2411.2, plausible0; AUTO SUCCESS to 2399.8. |
| Nov 27 19:34–35 MS L2 | CALIBRATE_DEFER ref 2490.4, median 2121.2, plausible0 at 19:34:35.761; SAME_READY 1300 ms; negative overlong peaks 391/383/395; AUTO SUCCESS to 2103.9 at 19:35:15.505. |
| Nov 28 07:43 BS L2 | SAME_READY 12602 then 13100 ms; PROVISIONAL_REBASE 2370.5 to 2466.6; next L2 ready 1300 ms. |

These are firmware observations, not confirmed physical touch counts. Origin of MS 2490.4 and any held-touch contamination remain unknown. Inspect original diagnostic log in docs/ if available; identify gaps explicitly.

## 2. Establish baseline before editing

- Read AGENTS.md, HANDOFF.md, TASKS.md and STATUS.md. Inspect Git status and preserve user changes. Verify baseline archive SHA-256 `a17f08a4ae914d3d829dab50802eeb1114149dae7423baead29155973f9a861e` and shared YAML SHA-256 `b36fc9a1dbdde5eab2626206ec01d25371e811f9adf8c344dc29c7259737961c`. If archive is absent locally, record that limitation and verify available source against the baseline tag. Do not overwrite the tag.
- Verify production/reference equality and unchanged four lamp configurations. Run existing suites serially using `./run_regression.sh` with `.venv` activated; retain fresh results. Historical 355 passes are not fresh certification.
- Record `.venv-esphome/bin/esphome version`; validate and compile all four lamps using dummy local secrets, retaining compiler output and warnings. No deployment. Do not upgrade tools without approval.
- Reproduce BS and MS L2 failure paths in native harness before firmware edits. Trace first visit, relay transitions, reference updates, recovery and offset learning; trace trusted prediction readiness as well as CALIBRATE_DEFER. Document findings and uncertainty. If exact reproduction is impossible, document the nearest reproduction and why; do not claim success.

## 3. Implementation requirements

The handoff identifies CALIBRATE_DEFER in the parsed YAML lambda around lines 703–715: `relay_state != 0 && ready && have_reference && !provisional_reference[relay_state]` returns to idle even when `plausible_update` is false. Inspect actual source; this is a starting hypothesis for the complete defect, not a mandate to change just one condition.

Reuse the protected provisional verification/rebase path (approximately seven-second stability path) for established references with persistent stable disagreement, both polarities. Preserve the matching-reference fast path. Prevent repeated rearming against the same wrong reference and premature readiness. Preserve held-touch, hand marker, raw/filtered agreement, relay age, polarity and rebound protections. Do not mark every noisy sample provisional, lower thresholds, or learn a large shift without stable non-touch evidence. Keep paired offsets and persistence eligibility coherent. A stable held contact may be observationally ambiguous; document limitations and use conservative safeguards.

Review actual recovery timing. Add bounded event-driven diagnostics for extended wait-release (>5 s) and extended calibration: relay, reference, raw/smooth/center, spread, direction, peak, release threshold and blocking reason. Avoid repeated INFO spam; isolate this change if scope expands.

For Comp warning, inspect `std::strstr("${touch_state_expression}", "power_switch") != nullptr`. Proposed equivalent: `std::string("${touch_state_expression}").find("power_switch") != std::string::npos`. Verify includes, semantics and actual compiler warning elimination; no per-lamp edits.

## 4. Required tests and acceptance

Add targeted cases, retaining pre-patch reproduction and post-patch evidence:

- Established wrong reference, positive and negative disagreement, L1/L2/L3; stable correction and subsequent revisit.
- Genuine held touch, unstable/transient samples and rebound are not learned as reference; no false relay action or premature readiness during correction.
- Accurate reference retains fast readiness; first visit, provisional prediction, early OFF and double tap remain intact.
- Paired offsets and conservative persistence remain correct; Comp single-level path and advisory behavior remain intact.
- Assert readiness, reference values, relay actions and diagnostic events where practical. Verify diagnostics bounded and no additional routine flash writes.

Synchronize exact candidate package to regression/reference. Preserve every original test and expectation; do not use TOUCH_CANDIDATE for release verification. Run serially: behavior 196, persistence 35 (+1 existing Comp skip), responsiveness 31, away 40, peak 8, onset 16, static 29. Total 355 original passes plus all new targeted tests. If adding tests changes runner counts, update wrapper expectations transparently and report original and added counts separately. Never weaken existing assertions.

Run ESPHome config and compile before and after for bs_lamp.yaml, ms_side_touch_lamp.yaml, master_bedroom_lamp.yaml and comp_room_lamp.yaml. Compare warnings, confirm Comp warning resolved, no new warnings attributable to patch. Preserve caches. Native results do not certify actual ESPHome compilation or hardware behavior.

## 5. Scope boundaries

Incremental changes only; stable package filename `packages/touch_engine_adaptive.yaml`. Preserve all existing features and four production lamp YAMLs, including BLE proxy configuration, thresholds, gesture behavior, first-visit prediction, advisory, touch power control and conservative persistence. No architecture rewrite, unrelated enhancements, production credentials, or OTA/upload. Master Wi-Fi/BLE investigation is separate. If a required design decision exceeds this scope, request approval.

## 6. Execution, checkpoint and deliverables

Update STATUS.md after every meaningful step: commands, exit codes, source hashes, changed files, test result paths, findings, blockers and exact next action. Split long suites as needed and resume rather than restarting all work. Investigate failures rather than repeatedly rerunning without explanation. Report progress and ask for input only when blocked by a concrete dependency or decision.

Deliver after required verification: complete four-lamp release ZIP, standalone shared YAML, incremental diff, fresh regression and ESPHome results, and `IMPLEMENTATION_REPORT.md` with actual changes, rationale, deviations, test counts, warnings, versions, Git commit/hash, limitations and physical test plan. Exclude secrets, generated binaries and temporary files. Do not overwrite baseline archive. If verification is incomplete, label candidate unverified and identify missing work; do not present as a certified release.

Physical verification requires user approval: BS first, then MS, repeated brightness cycles and normal-use logs; compare readiness, overlong events, reference corrections and false actions. Master separate. No claims of physical validation until observed.
