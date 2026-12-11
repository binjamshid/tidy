# ZIP contract reconciliation — 2026-11-15

Base: b8b3919ccaf91423af12df681db5ff35b2346146, isolated branch
`t3/tidy-release-reproducibility`. Existing work preserved.

## Reviewed inputs

Read only the supplied candidate's scripts/release/package.py,
scripts/release/test_package.py and scripts/make-release.sh. The supplied directory
has no Git metadata, so the reported 213ff19 revision and prior 14-test receipt
cannot be independently authenticated here. No prior tests were rerun.
The inspected package.py SHA-256 is
3319a23807a1be6730950ce6d29f8d2792b514a595575a5d65f0e208e6c910d1.
The adapter pins those bytes before executing the reviewed Python in memory;
it never writes into the candidate, imports its pycache or executes app content.

## Verified invocation

From this isolated checkout:

```bash
python3 scripts/verification/check-zip-contract.py scripts/release/opt-in/package.py
```

Uses installed Python, /usr/bin/ditto and /usr/bin/xattr only. All generated app
files and archives live in a disposable private temporary directory. LICENSE is
read from this checkout and preserved byte for byte, with no change to MIT rights
or attribution. The executable fixture is inert text and is never run.

## Results and implication

The current release script uses `ditto -c -k --keepParent`. On this host its
synthetic output contained 15 entries, all with extra fields or sidecar paths;
the reviewed strict candidate rejected it with `too many ZIP members`.
The candidate rejects ZIP extra fields and __MACOSX sidecars intentionally.
The previous --norsrc synthetic exercise therefore does not validate this real
release command's compatibility with that candidate.

The candidate already replaces ditto with its allowlisted Python writer. The new
adapter verified that writer against the same inert bundle, then changed file
timestamps and added a synthetic extended attribute. Both candidate ZIPs were
byte-identical and the strict verifier accepted them. This checks a host metadata
variation missing from the prior 14 tests, rather than duplicating their basic
same-input determinism case. It does not promise identical compression across
Python/zlib versions or validate real bundle resource-fork requirements.

No production script change is appropriate in isolation: adopting the candidate
writer also requires its reviewed allowlist, license embedding and integration
steps. This branch intentionally does not partially transplant that candidate.
The adapter fails if the inspected code hash or local ZIP command changes, so a
future reconciliation cannot silently claim this receipt applies to new inputs.

Fresh invocation passed; git diff --check passed. No build, extraction, mount,
signing, notarization, installation, distribution, upload or secret access.
DMG creation/mount acceptance remains unresolved and entirely outside this check.
