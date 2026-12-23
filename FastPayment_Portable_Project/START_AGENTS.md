# Start the FastPayment research agents

Open three PowerShell tabs in this project root. Run `claude` in tab 1, `agy` in tab 2, and `codex` in tab 3. Sign in if prompted. Confirm working directory is FastPayment and trust only this project if asked. Do not enable unrestricted permissions or provide credentials in project files.

Paste into Claude:
> Read AGENTS.md, CLAUDE.md, RESEARCH_PLAN.md and TASK_QUEUE.md. Execute FPS-001 only. Save every new output under workspace/claude/FPS-001/. Produce REPORT.md; do not edit other project files.

Paste into Antigravity:
> Read AGENTS.md, GEMINI.md, RESEARCH_PLAN.md and TASK_QUEUE.md. Execute FPS-002 only. Save every new output under workspace/agy/FPS-002/. Produce REPORT.md; do not edit other project files.

Paste into Codex:
> Read AGENTS.md, RESEARCH_PLAN.md and TASK_QUEUE.md. Execute the FPS-003 preflight only. Save all new outputs under workspace/codex/FPS-003/. Produce REPORT.md; do not overwrite master files or estimate causal effects.

When tasks finish, return to the ChatGPT FastPayment project: "Review FPS-001, FPS-002 and FPS-003 reports and outputs. Independently validate their evidence, approve or reject individual findings, and assign next tasks." If one agent is blocked, report the reason rather than stopping other independent tasks. The workflow is manual file-based coordination; subscriptions and separate sessions do not share chat memory or automatically dispatch work.
