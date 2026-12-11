# Personal MIT Tidy release candidate checklist

Prepared 2026-11-15 against source b8b3919. This is an operator record template,
not release acceptance or permission to execute release actions.

## Read-only source preflight

Run from the isolated candidate checkout. This command does not build, sign,
mount, install, access credentials, or publish:

```bash
git rev-parse --show-toplevel
git rev-parse HEAD
git status --porcelain=v1
git diff --check
bash -n scripts/make-release.sh
```

Record the absolute checkout path, full SHA, dirty status, command exits, date,
and operator. Resolve unexpected changes before choosing a release SHA. This
preflight checks source identity and shell syntax only.

## Assemble the candidate evidence record

- [ ] Record the chosen version, bundle version and positive integer build number.
  The release workflow requires the tag with its leading `v` removed to equal
  `CFBundleShortVersionString`. Never infer this from the filename alone.
- [ ] Record the independent package allowlist candidate SHA and its focused test
  receipt. Confirm that candidate is included in the eventual release revision;
  this checklist does not replace or reimplement its gate.
- [ ] Preserve the MIT license and copyright attribution (currently Ajraba04).
  Record the packaged license location and inspect the eventual artifacts for it.
- [ ] Record verification evidence for correctness, native UI and universal
  architecture at the chosen SHA. A preflight pass is not that evidence.
- [ ] Retain the exact Xcode, Swift, XcodeGen and runner versions, architecture
  results, artifact SHA-256 values and source SHA beside the candidate. CI chooses
  the latest installed Xcode dynamically; its runner label alone cannot reproduce
  the toolchain. Reproduction means recorded inputs and equivalent validation,
  not a promise of byte-identical archives.
- [ ] Record ZIP and DMG results separately. The prior native DMG creation/mount
  attempt failed with `Device not configured`; keep DMG acceptance unresolved
  until a separately authorized native check succeeds. Do not retry it here.
- [ ] Attach supported-host installation, launch, upgrade and recovery evidence
  when separately authorized. Record OS and artifact hash for each observation.

## Execution boundary

Stop here for this preparation task. Do not invoke `scripts/make-release.sh`:
although its build disables signing, the script later runs ad-hoc `codesign` and
creates a DMG. Pushing a `v*` tag triggers the release workflow, which can access
signing secrets, sign/notarize, and publish automatically. Neither route is a
read-only verification invocation.

Signing, notarization, publication, pushes, installation and secret access require
separate owner authorization outside this task. Keep the candidate uncommitted
and local for review. No release readiness claim follows from this checklist.

## Preparation receipt

The read-only preflight above was executed successfully on 2026-11-15 in the
isolated `t3/tidy-release-reproducibility` worktree at b8b3919. The initial checkout
was clean. Only this checklist was added; no package, app build or native DMG
check was run. The actual full SHA and final diff status are retained in the
session tool output. The separate allowlist candidate was not inspected here.
