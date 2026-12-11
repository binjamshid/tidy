# Coherent opt-in ZIP candidate

2026-11-15; isolated t3/tidy-release-reproducibility branch, base b8b3919.
Production release defaults and all prior work remain unchanged.

The complete reviewed package.py is retained byte-for-byte under
scripts/release/opt-in/, including its allowlist and ZIP writer. The new
zip-candidate.py entry point stages a copy, embeds this repository's exact MIT
LICENSE, validates the allowlist, writes the strict ZIP and verifies its bytes.
It refuses an existing output and source links/special files. It never modifies
the input bundle. The repository license and original attribution are unchanged.

Inspected candidate source pins (directory lacks Git metadata; 213ff19 remains
owner-supplied provenance):

- `scripts/release/package.py`: `3319a23807a1be6730950ce6d29f8d2792b514a595575a5d65f0e208e6c910d1`
- `scripts/release/test_package.py`: `3638d3e3aa4c23befa56fb4454e3ad69bcd639c60c6ca50de41d7bcfd84056f7`
- `scripts/make-release.sh`: `2b14d1b0fd18d20ce9412b00e11fb532e6ab7a69b939e45b71f320fd930a3dba`
- `scripts/release/verify-artifacts.sh`: `ee6859aab52d8b9443eddcd169d51c049e34e864a2ad6757de16054437f96e54`

The package.py pin is enforced at invocation. The other pins record the reviewed
integration and test context; they are not runtime dependencies. Candidate license
integration was the explicit install of LICENSE before bundle validation. This
adapter performs that integration in disposable staging instead. It is a ZIP-only
candidate, not partial activation of the production release workflow. The reviewed
DMG/signature verifier is intentionally not wired into it.

Verified inert-fixture invocation:

```bash
python3 -B scripts/release/opt-in/test_zip_candidate.py
```

Passed one integration test with checks for license embedding, unchanged source
bytes and absent source license, exact repeat ZIP bytes, no sidecars/extra fields,
existing-output refusal and unexpected-resource rejection without output creation.
This adds integration coverage rather than rerunning the prior 14 tests.

Explicit opt-in interface (documented only; no real bundle was used):

```bash
python3 -B scripts/release/opt-in/zip-candidate.py /path/to/Tidy.app /new/path/Tidy-candidate.zip
```

The output parent must exist. Do not use on a concurrently mutating input tree.
This path is not a signature-preserving or notarization acceptance claim: embedding
a license into staging changes bundle resources and would require separate signing
assessment before distributing a real artifact. No real signing is invoked here.
This candidate proves strict packaging mechanics only; it does not check Mach-O
architecture, app version, runtime safety, or launch behavior. Production integration
and real artifacts remain outside this task. No rights decision is needed to retain
the existing MIT notice. No build, launch, mount, signing, install, upload, publication
or secret access occurred. DMG acceptance remains independently unresolved.
