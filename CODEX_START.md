# Start Codex on Touch Lamp

Clone this repository and check out `main`. Use [README.md](README.md) to set up the Linux build and native test environments. Copy [secrets.example.yaml](secrets.example.yaml) to your local `secrets.yaml` for compile-only validation. Use the real deployment values only in that local file.

Open Codex in the checkout and use this opening prompt:

> Read AGENTS.md, HANDOFF.md, TASKS.md, and STATUS.md. Continue from the latest verified release on this checkout. The Simple Engine is the default and primary target for current touch work. Preserve the Original Engine as an opt-in fallback. Follow the current task scope, inspect the actual engine path and any available logs, and keep production and regression references synchronized. Run the serial baseline suite and targeted checks for changes. Keep STATUS.md current and do not deploy to a physical lamp without explicit approval.

The dated November handoff predates the Simple Engine. Use the root [HANDOFF.md](HANDOFF.md) for current work. Use the Git history and release reports for earlier behavior.
