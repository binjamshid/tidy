# Disposable synthetic ZIP preflight

From the isolated checkout root, run:

```bash
python3 scripts/verification/synthetic-zip-preflight.py
```

Requires already installed Python 3 and macOS `/usr/bin/ditto`. Uses a private
TemporaryDirectory and removes its synthetic files on success or exception.
Reads the repository LICENSE to preserve its exact MIT text and attribution.
Never reads a built app, extracts an archive, mounts an image, signs, installs,
executes fixture content, accesses credentials or distributes a package.

The invocation exercises `ditto -c -k --norsrc --keepParent` on an inert synthetic
Tidy.app tree, then checks ZIP member layout, exact bytes and Unix file modes.
Four generated negative archives must be rejected: an extra traversal member,
missing license, modified bytes and lost executable mode. These checks supplement
the separate package allowlist candidate; they do not replace its tests.

On 2026-11-15 the initial invocation without `--norsrc` failed the exact member
check because ditto included additional metadata members. Adding `--norsrc`
produced a passing round trip and all four negative cases passed. This deliberately
metadata-free synthetic invocation differs from the current release workflow's
ZIP command; no production packaging behavior has been changed. Real app bundles
may need resource metadata, so this receipt does not justify changing their flags.

This establishes a repeatable ZIP tooling exercise on this host, not byte-for-byte
archive reproducibility, real package validation, signature validity, notarization,
launch acceptance or release readiness. Native DMG acceptance remains unresolved.
No earlier 14-test suite was rerun. Source base: b8b3919ccaf91423af12df681db5ff35b2346146.
