# Tidy agent contract

Tidy is a macOS disk-cleanup app. Read `README.md`, `PRODUCT.md` and `CONTRIBUTING.md` before changing code. The user's instructions outrank this file; the owner's user-scope preferences (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`) apply here too.

- Speed over looks. The app exists to clean the disk quickly; do not spend effort on visual polish, animation or accessibility audits unless asked (owner, 2026-09-20: "the app isn't made to look beautiful, its meant to clean the disk quickly").
- The development and target machine is this M1 Max. Do not gate work on other hardware, VoiceOver, or hypothetical configurations.
- Never run or recreate the legacy `~/cleanup.sh`. Tidy's own cleanup records live under `~/Library/Application Support/Tidy Cleanup Records/`.
- Deleting is irreversible: every destructive path needs a dry run, a size estimate and the user's explicit choice; never widen a category silently.
- Full test suites and release builds run only when the owner asks; focused tests otherwise.
