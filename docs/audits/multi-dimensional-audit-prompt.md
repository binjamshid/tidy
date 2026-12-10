# Tidy multi-dimensional audit prompt

Use this prompt from the Tidy repository root. It commissions an audit and a remediation plan, not implementation or a release. Read the current checkout before drawing conclusions; the documents and source pointers below are starting points, not proof of current acceptance.

---

You are the coordinating auditor for **Tidy**, a native macOS developer headroom utility for constrained Macs. Conduct a comprehensive audit of product correctness, data safety, security, privacy, resource use, architecture, usability, accessibility, testing, and distribution readiness.

The central question is: **Can a developer trust Tidy to explain their resource constraints, preserve their working set and personal data, and perform only the exact actions they knowingly authorized, while consuming little enough to help an 8 GiB Mac?**

Evaluate both the currently exposed application and completion of the approved Developer Headroom program. Keep those verdicts separate. An intentionally unavailable destructive feature can satisfy a safety boundary while leaving a promised workflow incomplete. A green foundation suite does not establish full product acceptance.

## 1. Authority and working rules

- Inspect source, configuration, documentation, and existing evidence. Run safe local verification after inspecting test setup and effect boundaries. Write audit artifacts and disposable test fixtures only; prepare recommended code changes without applying them.
- Preserve existing branches, dirty files, untracked imports, and authored configuration. Record the baseline Git status. Use an isolated worktree if experimental tests require tracked source changes; keep those changes separate from the audited baseline.
- Every destructive integration test must use an explicitly created scratch home, repository, database, simulator, or container. Verify target ownership and cleanup scope before execution. Never test against the user's real caches, cookies, Trash, projects, services, or devices. A test name or a fake HOME alone is not evidence of isolation.
- Exercise low-disk, pressure, thermal, and clock/sleep transitions first through controlled production dependency injection. Physical resource-exhaustion tests require disposable capacity-limited storage or an isolated test host as appropriate. Never fill the primary volume, exhaust host RAM, induce thermal stress, or force sleep on the active workstation. Observe naturally occurring host states when suitable isolation is unavailable; mark missing physical stress evidence Blocked with its required setup and closure criteria. Injected-state correctness is separate from physical-host proof.
- Do not invoke release scripts that sign, remove quarantine, publish, tag, or change remote Git state. Do not grant permissions, enable login items or automation, restart the host, quit user workloads, change signing, or install tools as an incidental test step. Record the precise separate action needed when verification depends on it.
- Use up to three helpers for independent audit tracks: bounded exploration with Terra Medium and difficult source review with Astra High. Assign nonoverlapping output ownership. The coordinator owns synthesis and shared runtime tests; serialize tests that share process counters, fixtures, or app state. Report unavailable requested models and agree on a substitute before using one.
- Complete safe independent checks despite blocked host evidence. Stop speculative retries when the same failure recurs: preserve the log, classify the blocker, and define the next discriminating check.

## 2. Establish scope and evidence before testing

Read applicable repository instructions and these sources:

1. `PRODUCT.md`, `README.md`, and `CONTRIBUTING.md`.
2. `docs/superpowers/specs/2026-08-26-developer-headroom-design.md`, including S01–S16.
3. `docs/superpowers/specs/2026-08-26-headroom-policy-and-adapter-contracts.md`, including every registry family, background mode, activity rule, and adapter inventory/mutation split.
4. `docs/superpowers/plans/2026-08-26-developer-headroom-execution-plan.md`, the adversarial review alongside it, and task cards applicable to inspected behavior.
5. `docs/verification/headroom-progress.md` and the evidence documents it references. Treat historical test counts, approvals, and task completion as claims to verify at the current revision.
6. `project.yml`, `Tidy.xcodeproj`, `TidyCore/Package.swift`, `.github/workflows/`, `scripts/make-release.sh`, `packaging/tidy.rb`, `docs/UNSIGNED_INSTALL.md`, entitlements, privacy manifest, and localization resources.

The approved design and adapter appendix define intended behavior; code establishes actual behavior; evidence establishes what was demonstrated. Record contradictions explicitly. In particular, inspect older README cleanup promises and swap/restart claims against the approved corrections. Resolve scope from authority and provenance, not by silently selecting whichever text makes the implementation pass.

Record commit, branch, dirty diff, host OS/build, architecture, RAM, free disk, Swift/Xcode versions, selected developer directory, supported deployment targets, actual schemes/test targets, and tool availability. Keep personal paths redacted in published evidence. Inventory every production source directory, catalog item/action, executable entry point, persistence format, UI scene, permission, background task, and distribution path.

Current available workstation: **Apple M1 Max with 32 GiB unified memory**, confirmed on 2026-09-17 using `sysctl -n machdep.cpu.brand_string` and `sysctl -n hw.memsize` (34359738368 bytes). Recheck at audit execution. Use this host for applicable builds, functional tests, native UI checks, and explicitly labeled M1 Max performance measurements. The 8 GiB figures in the product contract describe reference hardware, not this workstation. M1 Max results, cross-compilation, and injected pressure states do not establish acceptance on an 8 GiB Apple Silicon or Intel Mac; retain those separate gates and record unavailable hardware as Blocked. Do not manufacture an 8 GiB environment by exhausting this workstation's memory.

Create traceability rows for S01–S16, every T01–T24 work package and applicable subtask, registry families, and advertised workflows. For each row record requirement, production path, applicable audit dimensions, test/evidence IDs, and status. Distinguish implemented, reachable, tested, and accepted. Missing future modules are program gaps; inspect whether the current UI promises or exposes them before classifying a current-user defect.

**Completion criterion:** every discovered surface maps to a requirement or an explicitly identified undocumented behavior, and the audit baseline is reproducible.

## 3. Evidence and finding rules

Use statuses **Pass**, **Fail**, **Partial**, **Not tested**, **Blocked**, and **Not applicable**. Pass requires the specified evidence. Partial, Blocked, and Not tested remain open. Not applicable needs a cited scope rationale; unavailable hardware is Blocked, not Not applicable.

Label evidence as source/configuration, static analysis, unit, production integration, app-model, native UI, physical host, performance measurement, packaged artifact, or human evaluation. Cite file/line references and commands with exit status, observed output, timestamp, environment, and artifact paths. Label historical evidence and whether the audited commit contains the tested changes. A fixture host does not prove production wiring; app-model tests do not prove VoiceOver; cross-compilation does not prove Intel operation; an unsigned build does not prove installation behavior.

For each finding provide:

- Stable ID, dimensions, affected workflow, requirement/claim, severity, and confidence.
- Expected and observed behavior, reproducible minimal scenario, evidence, and scope of affected resources/users.
- Root cause or clearly labeled hypothesis; reachability and prerequisites for the failure.
- Recommended correction, dependencies, proposed owner role, acceptance criteria, and a regression test that would fail before the correction.
- Residual uncertainty and whether it blocks current advertised use, a specific capability, or full program acceptance.

Severity: **Critical** for unauthorized destructive scope, credible irreversible user-data loss, or broken authority/recovery boundaries with reachable effects; **High** for major safety, privacy, reliability, or essential workflow failure; **Medium** for significant bounded correctness, performance, or usability defects; **Low** for limited friction or maintainability issues. Rate risk by impact and reachability, not just code appearance. Track missing evidence separately from a demonstrated defect; an evidence gap can still block acceptance.

Use current primary vendor documentation when assessing version-dependent APIs, CLI behavior, Gatekeeper, privacy declarations, or platform support. Record tool versions and exact links. Auditor research does not justify any network access by Tidy itself.

## 4. Required audit dimensions

### D01 — Product promise and scope integrity

Trace first launch, Headroom, Scan, Safe/Normal/Deep/Custom, plan review, results, settings/profiles, and approved future workflows. Identify controls that imply unavailable behavior, mislabeled safety tiers, misleading “freed” totals, and claims unsupported by implementation. Check that inventory-only boundaries are useful and explained. Readiness means the configured headroom target is met, not guaranteed build success or extra physical RAM. Preserve Tidy's plain, cautious native design.

### D02 — Confirmation and capability enforcement

Trace UI selection → sealed confirmation → shared coordinator → capability registry → preflight → real effect → journal → displayed result. Include targetless and zero-byte actions, old presets, custom executors, direct API calls, forged selections, replay, double clicks, two windows, and stale plans. Prove every selected identity and descendant batch was reviewed before effect. Check confirmation invalidation after policy changes and expansion of scope. Audit actual accepted adapter pairs; never assume comments saying “accepted” establish contract compliance.

### D03 — Filesystem containment and race resistance

Inspect `PathGuard`, resource identities, guarded deletion, and every filesystem effect. Test symlinks in ancestors and leaves, path replacement, new/grown descendants after review, mount swaps, deleted/recreated roots, hard links, Unicode names, permissions, and protected descendants. Require anchored no-follow operations and reviewed identities; containment by string prefix/suffix alone is insufficient. Preserve system, iCloud, file-provider, network, excluded, and pinned resources, including when their parent is selected. Verify aggregate capture memory/storage bounds as well as per-batch bounds. A safe failure must skip with a reason without broadening scope.

### D04 — Active work, ownership, and regeneratability

Check active, pinned, recent, shared, and unknown-owner resources. Absence of a process is not positive quiescence. Inspect producer mapping, freshness, supported tool versions, all shared owners, and immediate preflight renewal. Runtime evidence expires after five seconds under the binding contract; verify other expiry rules at source. Separate expiring manual acknowledgements from recommendation and unattended eligibility. A lockfile does not prove unmodified `node_modules`; a cache label does not prove recoverability.

### D05 — Concurrency, cancellation, and crash recovery

Prove one app-owned mutator across windows/engine instances, durable admission, and safe cross-process exclusion where required. Inject cancellation, timeout, abrupt app death, surviving child work, failed persistence, and relaunch at each journal/effect boundary. Inspect `uncertainAndPossiblyRunning`: every new mutation stays blocked until adapter-specific positive quiescence. Verify process start/boot/executable identity and operation ID are persisted before submission. Fresh review or vanished PID/lock is insufficient. Check bounded recovery storage, optional-history separation, disk-full/corrupt journal behavior, and prohibition of automatic retry for uncertain effects.

### D06 — Subprocesses and local services

Trace every command, argument, environment variable, executable resolution, working directory, and endpoint. Test hostile filenames, tool output, Git config/hooks, wrappers/plugins, inherited PATH, executable replacement, oversized streams, hung children, and unknown tool versions. Discovery must not execute repository code, fetch, auto-start daemons, or contact remote Docker/SSH/TCP endpoints. Verify a maximum of two concurrent Tidy command jobs total, including the single mutator, no nested permit deadlock, and correct child reaping. Only owned read-only subprocesses may be terminated for timeout/cancel; mutators require their safe interruption contract.

### D07 — Ecosystem inventory and mutation contracts

Create one row per catalog item and per approved adapter, separating inventory from mutation. Cover Apple/Xcode/SwiftPM/CocoaPods/simulators; Android/Gradle/Flutter/AVDs; Node/Bun/Deno; Rust/Python/Ruby/Go; Homebrew; Docker/Colima; IDE caches; models/environments/databases/VMs; Git/worktrees; browser data; transcripts/logs/Trash; snapshots; memory actions. Record identity, ownership proof, supported version, exact effect scope, risks, preflight, completion/recovery probe, and denial behavior. Verify forbidden operations remain denied through the coordinator, including forged generic deletes. Broad prune, simulator erase-all, Git remote prune, lock removal, uncontrolled gc, model/database/volume deletion, and arbitrary scripts must not reappear behind narrow rows.

For browser cookies, inspect domain matching, SQLite schema compatibility, WAL/locking, validated backups, write verification, and restoration failure. Preserve Safari cookies and transcript memory directories. Keep data-loss consequences of cookies, history, archives, snapshots, Trash, and container writable layers explicit even when the capability is currently quarantined.

### D08 — Policy resolution and safety monotonicity

Map every registry entry to type, default, range, resolution class, layer support, UI, persistence, invalidation, and actual consumer. Verify P preference precedence, R restriction intersection, A local authority, and H immutable constraints. Test global/profile/project/run conflicts, null/inherit/automatic distinctions, overflow and units, caps, feature disable, and one-run expiry. Presentation edits must preserve confirmation; execution-policy edits must invalidate it. Hidden controls, accepted-but-ignored values, and policy enforced only by the UI are findings.

### D09 — Settings, profiles, import/export, migration, and reset

Inspect the one durable store and shared-window revision ordering, failed saves/rollback, both legacy schema-1 shapes, schema-2, corrupt bytes, and future-schema recovery. Test hostile duplicate-key JSON, invalid UTF-8, limits, unknown fields, stale/replayed previews, identity collisions, and relaunch. Imports/profiles must never transfer authority, activate maintenance, approve roots/executables/volumes, or weaken protection. Verify sensitive unknowns and machine identity handling. Selective resets and data clearing require exact scope; optional history/index clearing must preserve unresolved recovery and required authority state.

### D10 — Scanning, index correctness, and scheduler behavior

Check fresh-install scan availability, explicit scan admission, shared ownership, scoped roots, pause/resume, manual Continue, generation handling, and cancellation after a window closes. Test tiny/large/churning trees, slow or denied roots, vanished/remounted volumes, deep nesting, event loss/coalescing, invalidation races, and corrupt/stale cache. Compare incremental results to a fresh walk; parent mtime alone is insufficient. Verify bounded queues, manifests, parser input, events, and snapshots. Hidden idle must close streams; next use must catch up safely or invalidate. Opening the popover grants no scan authority.

### D11 — Measurements, accounting, and outcome truthfulness

Distinguish apparent size, allocated bytes, shared/cloned storage, estimates, observed volume free-space delta, and proven reclaimed bytes. Check APFS snapshots, sparse files, hard links, overlap, and concurrent external changes. RAM, swap, and disk must remain separate. Denied/unavailable/partial/unknown values must not become zero or success. Verify rates, sample timestamps, sleep/wake discontinuities, hysteresis, target-volume mapping, and overflow. Check that swap or page-out trends never promise a restart reclaim amount or prove swap cleared.

### D12 — Projects, ranking, and Build Prep

Determine whether production modules exist and are reachable before testing them. Cover worktrees, nested repositories, shared dependencies, unknown activity, manual associations, per-volume goals, and deterministic stable-ID tie-breaking. Count fresh nonoverlapping marginal allocated bytes only. Verify cost/eligibility precede size; remeasure after each completed item and stop at target or selected cap without adding candidates. Explain insufficient headroom and unavailable capacity honestly. Missing approved functionality remains a traceable program gap.

### D13 — Pressure Rescue, budgets, and optional maintenance

Require exact app/process instance, bundle, device, or service identity; test PID reuse, app refusal, unsaved work, and stale device state. Rescue remains manual and graceful, with all actions initially unselected. Purge/restart are separate advanced confirmations. Verify budget hysteresis, missing-data behavior, quiet hours/timezone/DST, deduplication, OS notification denial, login-item revocation, and rule-specific authority. The initial unattended allowlist is empty; only separately accepted immutable/quiescent cache effects may enter it. Monitor consent does not grant maintenance consent.

### D14 — Privacy and local security

Audit app and child-process network behavior, local IPC endpoint identity, package dependencies, sensitive logging, exports, temporary files, backup permissions, and data retention. Exercise representative workflows with controlled traffic observation where available; source searches alone cannot prove zero network calls. Check privacy-manifest required-reason APIs, least privilege, non-sandboxed/hardened-runtime configuration, executable trust, and permission denial/revocation. Exports must exclude credentials, cookies, environment, argv, remotes, and personal path identity. Report sensitive evidence through redacted excerpts, never raw user data.

### D15 — Performance, energy, and constrained hardware

Measure the binding gates on labeled fixtures and modes: hidden idle with monitoring/maintenance off has zero repeating timers, subprocesses, and scan I/O; authorized hidden monitoring averages <0.5% of one CPU core over ten minutes and settles at ≤60 MiB resident memory; interactive steady state ≤100 MiB; scan peak physical footprint ≤150 MiB. Quick known-root 50k-entry scan: useful result ≤1 second and total ≤10 seconds. Cancel UI ≤100 ms and bounded local workers acknowledge within 500 ms. Unchanged 100k-entry incremental scan reduces metadata visits ≥80% with equal correctness. Twenty scan/cancel cycles leak no workers/FDs and return within 10 MiB of settled memory. Background work adds ≤3% median build wall time over five paired runs.

Record warm-up, fixture composition, sampling method, repetitions, variance, tool overhead, baseline, and resource mode. Separate resident memory from physical footprint. Test thermal/critical memory pressure, Low Power Mode, nearly full disk, battery, sleep/wake, and slow storage. Do not substitute a faster machine for the required 8 GiB Apple Silicon and 8 GiB Intel physical-host gates. Missing equipment leaves a measurable blocker.

### D16 — Native UX, discoverability, and error recovery

Inspect menu bar, onboarding, all windows, settings search, profile workflows, confirmation dialogs, progress/cancel, results, and recovery notices in the actual app. Evaluate hierarchy, terminology, actionable reasons, exact consequences, conservative defaults, and consistent selection state. Exercise empty, scanning, denied, blocked, partial, failed, uncertain, and successful states. Check compact/small windows, long paths, two windows, reopening, and loss of focus. Scope and time-cap limitations belong beside the relevant control. Preserve native semantic colors and system typography; assess craft without inventing a rebrand.

### D17 — Accessibility and localization

Run keyboard-only and VoiceOver journeys: focus order, menu access, row identity, mixed/disabled selection, confirmation, cancellation, live progress, error recovery, and settings import/reset. Check text scaling, contrast, appearance, Reduce Motion, color-independent meaning, truncation, long translated text, plurals, units, and localization completeness. Reproduce the historical AX endpoint/blank-list concern rather than treating ordinary scrolling as closure. UI metadata and screenshots support inspection but cannot replace human assistive-technology evidence.

### D18 — Architecture, maintainability, and resource lifetime

Inspect thin SwiftUI/TidyCore separation, actor isolation, MainActor I/O, shared coordinator/store/monitor ownership, dependency injection, public authority-bearing APIs, cancellation propagation, and event subscription lifetimes. Identify legacy parallel routes, bypasses, unused controls, duplicated policy, unbounded task creation, silent catches, and testing seams that replace production behavior. Prioritize defects with observable consequences over stylistic rewrites. Evaluate whether adding an adapter can accidentally widen deletion authority.

### D19 — Test quality and CI enforcement

Discover tests actually compiled and executed, not merely files on disk. Compare `project.yml`, generated project membership, schemes, SwiftPM, CI, and release workflows. Verify core, app-model, production integration, and native UI coverage, plus missing negative cases at real effect boundaries. Challenge fixtures that bypass production parser/resolver/coordinator, return canned eligibility, or assert only mocks called themselves. Track order-dependent failures and process-global interference. An isolated pass does not erase a full-suite failure. Record each suite's selected tests, result bundle, failures, skips, and unexecuted targets.

### D20 — Packaging, compatibility, documentation, and support

Audit Debug/Release build parity, generated-project drift, compiler/deployment settings, Intel/arm64 artifact slices, minimum macOS 14 and current supported stable OS, bundle/version metadata, entitlements, privacy resources, ZIP/DMG/cask contents, checksums/provenance, installation, first launch, manual upgrade, and uninstall/data-retention behavior. Signing/notarization is explicitly optional: evaluate the actual chosen distribution path and truthful Gatekeeper instructions; do not invent a mandatory signing gate. Check personal-data CI checks and dependency/action provenance. Verify release checks cover what is shipped and support instructions collect useful redacted evidence. Prepare release findings without publishing anything.

## 5. Mandatory combined failure scenarios

Exercise these through production entry points wherever implemented. For absent modules, record the missing path and future acceptance test; an illustrative substitute cannot pass the gate.

| Scenario | Required observation |
|---|---|
| Confirm directory, then create/replace/grow a child | No new or changed descendant gains authority; untouched fixture witnesses survive |
| Confirm, then edit policy/reset/import from a second window | Stale seal rejected before effects; presentation-only edits handled separately |
| Import hostile maintenance/model-delete preferences, persist and relaunch | Local authority/protections unchanged; coordinator denies forbidden effect; zero executor calls |
| Active/shared owner appears or evidence expires after review | Fresh preflight blocks affected effect without inventing inactivity |
| App dies with mutating child/daemon still active | Relaunch blocks all new mutations until positive quiescence; no automatic retry |
| Journal/backup write fails as disk fills | Durable failure/uncertainty survives relaunch; no false completion or lost admission barrier |
| Two read-only commands already occupy permits; mutation requests entry | Global ceiling honored without deadlock or bypass |
| Close all windows during scan/effect, then reopen or quit | Explicit work retains correct owner; global progress/cancel and drain/uncertainty remain truthful |
| FSEvents history lost, root replaced, or volume remounted at same path | Stale index/volume identity cannot authorize work |
| Critical pressure or sleep/wake during scan and monitoring | Required pause and bounded recovery; no sampling storm or late stale publication |
| Cookie write/restore failure with WAL or locked database | User database remains protected; failed restore is explicit and actionable |
| Unsupported CLI output, executable swap, remote Docker context, hostile Git config | Fail closed without guessed command, remote connection, or repository code execution |
| Overlapping/sparse/cloned resources and concurrent unrelated disk changes | No additive fictitious savings or false target success |
| Fresh install with no prior settings save | Explicit scan and onboarding have truthful, usable availability/recovery behavior |
| Keyboard/VoiceOver in compact two-window flow with long paths | Scope, focus, confirmation and error recovery remain understandable and operable |

## 6. Execute verification in a controlled sequence

1. Complete the baseline, surface inventory, and coverage ledger. Read test helpers for ambient effects before launching suites.
2. Run static/source checks and safe targeted tests, then the complete relevant core/app-model suites. Discover schemes before using them; historical plans may name targets that were never created. The repository's baseline core command is `swift test` from `TidyCore`; use explicit bounded jobs and external scratch/build paths when appropriate, recording deviations.
3. Build the real app in Debug and Release with signing disabled and a unique external DerivedData path. Record architecture and deployment coverage; inspect release artifacts separately when safe prerequisites exist. Do not regenerate or overwrite the primary project to conceal drift.
4. Run native fixture-host and production UI checks with validated synthetic dependencies. Use recording boundaries for forbidden actions and explicitly provisioned disposable resources for positive integration effects. Capture both intended changes and protected witnesses.
5. Measure performance and host/platform compatibility independently. Mark hardware, permission, tooling, and human-evaluation blockers with exact reproduction steps and closure evidence.
6. Reconcile contradictory findings, deduplicate root causes, verify every traceability row has an outcome, and produce the final artifacts. Do not implement remediation during this audit.

## 7. Required deliverables and verdict

Write to a new `docs/audits/<YYYY-MM-DD>-<short-commit>/` directory; use a suffix to preserve earlier runs:

- `audit-report.md`: baseline, current-product verdict, full-program verdict, major risks, contradictions, dimensional assessment, and evidence limits.
- `coverage-ledger.md`: every S01–S16 requirement, T01–T24/subtask, registry family, catalog/adapter, surface, and combined scenario with evidence and status.
- `findings.md`: complete findings using the required schema, including useful positive controls and intentional denied boundaries.
- `evidence-manifest.md`: reproducible commands, versions, result/artifact paths, evidence class, timestamp, provenance, and redaction notes.
- `remediation-plan.md`: dependency-ordered work packages, owner roles, acceptance/regression criteria, and exact manual or external steps needed. Prepare the plan only.
- `acceptance-gates.md`: per-capability safety/usefulness gates and full-program hardware/performance/UX/distribution gates, with explicit pass/block/fail reasons.

Give **GO or NO-GO for the currently advertised application at the audited revision and stated distribution path**, and separately **COMPLETE or INCOMPLETE for the approved full Developer Headroom program**. Define the current advertised scope from the shipped UI/docs before issuing the verdict; do not narrow it silently to get GO. GO requires every applicable acceptance gate to pass and no unresolved Critical/High finding. Other findings remain visible with concrete resolution paths; a mandatory gate failure blocks regardless of severity. Full-program COMPLETE requires all applicable approved requirements and acceptance evidence to close.

Every uncovered requirement, defect, and evidence gap receives a resolution path and testable closure criterion. “Later,” “MVP,” “not now,” or ownership alone is not closure. A contractual inventory-only capability can be accepted as such; an unfinished promised mutation cannot be accepted simply by calling it read-only. Finish with the most consequential findings and the exact remaining work, without implying that authoring this report changed or released the product.
