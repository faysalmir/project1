# Personal AI Research Laboratory: operating guide

Principal investigator: Prof. Dr. Faisal Nawaz Mir. This is a practical operating guide for the existing FastPayment local Git repository. It is not an automatic cross-provider integration.

## 1. Use one authoritative folder

Open the same folder in the local-capable apps:

`C:\agy\project1`

The local folder is the live research workspace; GitHub is the controlled remote version history. Do not clone a second copy for each app. It is already a Git repository on `main`, and the previously checked remote host is GitHub. Remote sync and authentication still require checking. Use a private repository for unpublished material, and confirm data-license permissions before publishing. Do not assume that local or private remote access prevents AI providers from processing supplied material. Never put API keys, passwords, tokens, proprietary data without permission, or sensitive personal data into the repository or agent uploads.

### Existing setup

- `AGENTS.md`: shared operating rules (Codex and Antigravity workspace context).
- `CLAUDE.md`: Claude research associate instructions.
- `GEMINI.md`: Antigravity independent research instructions.
- `RESEARCH_PLAN.md`: research objectives and current feasibility gate.
- `TASK_QUEUE.md`: supervisor-controlled task assignments.
- `RESEARCH_LOG.md`: approved progress log.
- `START_AGENTS.md`: CLI fallback and task prompts.
- `FastPayment_Research_Chat_Handover.md` and `harmonization_audit_20261219/README.md`: current project context.
- `workspace/claude/`, `workspace/agy/`, `workspace/codex/`, `workspace/teamily/`: separate draft output locations.

All agents read the common project files but write only to their assigned task folder. Rules are behavioral instructions, not OS-level security controls; retain standard permission approvals. No agent edits the shared queue or promotes its own draft.

## 2. Roles

| Tool | Role |
|---|---|
| ChatGPT project / local-capable ChatGPT or Codex | Research director, task assignment, reproducible code and data audits, methodological decisions |
| Claude Desktop with a local Code session | Research execution: provenance, data acquisition, document analysis, drafting |
| Google Antigravity Desktop (Gemini-powered) | Independent evidence and source verification |
| Teamily agent 1 | Research management and independent academic review (one-agent option), or portfolio management (two-agent option) |
| Teamily agent 2, optional | Independent academic reviewer if a second agent is available |
| Principal investigator | Authorizes data changes, research design, publication and Git commits/pushes |

## 3. Configure ChatGPT Desktop

Open the existing FastPayment project in ChatGPT. In the local-capable coding/work surface, select the existing local folder if prompted, not a duplicate clone. Ask: `Confirm the absolute working directory and summarize TASK_QUEUE.md and RESEARCH_PLAN.md without changing any files.` If the session cannot access the local folder, use the installed Codex CLI in it (see section 6), or provide selected exports manually. Do not assume a chat project is automatically linked to the local Git checkout.

For project supervision, tell ChatGPT: `Act as Research Director. Read AGENTS.md, RESEARCH_PLAN.md, TASK_QUEUE.md and the latest audit. Maintain the task queue with my approval and independently audit agent outputs before recommending promotion. Never approve unsupported observations or causal identification.` ChatGPT's local Codex preflight assignment is FPS-003; you may run it here or in the Codex CLI, not both simultaneously.

## 4. Configure Claude Desktop

In Claude Desktop, use the local **Code** session if available. Select the saved local environment or add the FastPayment folder. Select the shared folder directly; leave Worktree off for this simple workflow. If the app offers Add Folder, use the same directory. Retain approval prompts. If the desktop app is ordinary chat without local Code access, use `claude` in PowerShell instead.

Prompt: `Read AGENTS.md, CLAUDE.md, RESEARCH_PLAN.md and TASK_QUEUE.md. Execute FPS-001 only. Save all new outputs under workspace/claude/FPS-001/. Produce REPORT.md. Preserve the source files, document provenance and blockers. Do not overwrite any project file or fit models.`

## 5. Configure Gemini / Google Antigravity Desktop

If your app is Google Antigravity, open Home, choose New Project, Add Folder, select FastPayment, then Create. Choose Local mode (not Worktree) for this shared-folder pilot and the Request Review/normal approval permission preset. If the app is only Gemini chat and has no folder-based agent features, use installed Antigravity (`agy`) instead or manually exchange selected files. Verify the path before starting.

Prompt: `Read AGENTS.md, GEMINI.md, RESEARCH_PLAN.md and TASK_QUEUE.md. Execute FPS-002 only. Save new outputs under workspace/agy/FPS-002/. Produce REPORT.md. Verify actual CDS observations and provenance independently. Do not overwrite existing data or fabricate observations.`

## 6. Terminal fallback (already installed)

Open PowerShell and run:

```powershell
Set-Location -LiteralPath "C:\agy\project1"
Get-Location
Get-Command codex,claude,agy
```

In separate tabs, run `codex`, `claude` or `agy`, sign in if prompted, and pass the same task prompts. For Codex: `Read AGENTS.md, RESEARCH_PLAN.md and TASK_QUEUE.md. Execute FPS-003 preflight only. Save outputs under workspace/codex/FPS-003/. Produce REPORT.md. Do not modify master files or perform causal estimation.` Desktop or terminal is an alternative interface to the same task, not a second independent agent for that task.

## 7. Teamily: one or two agents only

Open https://teamily.ai/ and create a private prompt-based agent. Exact Go entitlements and direct local/GitHub connectivity are not confirmed; use manual transfer initially. Set private visibility and avoid public sharing. Upload only the minimum authorized context, such as the handover and audit summary, not the entire repo or licensed data.

### One-agent option (recommended if limited)

Name: Research Quality & Portfolio Manager.

System prompt:

> You serve Prof. Dr. Faisal Nawaz Mir as a research manager and independent methodological reviewer. ChatGPT is the Research Director and the principal investigator approves decisions. In MANAGEMENT mode, track projects, responsibilities, milestones, verified status, dependencies and next actions. In REVIEW mode, independently evaluate theory, literature novelty, measurement, data provenance, causal identification, econometric design, robustness, statistical evidence and reproducibility. Identify critical, major and minor issues with concrete corrections. Do not confuse reported progress with verified progress; do not invent data, citations, publication details, results or deadlines. Do not approve your own work, publish content or modify the central repository. Return a structured report with sources, unresolved issues and recommended next action.

### Two-agent option

Agent 1 — Research Portfolio Manager: use the MANAGEMENT responsibilities above exclusively. Agent 2 — Independent Academic Reviewer: use the REVIEW responsibilities exclusively. Do not duplicate tasks already assigned to the local agents; add the second agent only if available within your Go quota. Use private chats or a private group if your subscription supports it.

First request: `REVIEW MODE / FPS-T01: Critically assess the handover and harmonization audit summary. Identify weaknesses in rating measurement, conflicting spread series, treatment definition, comparator eligibility and causal identification. Classify findings by severity. Recommend specific evidence needed before estimating models. Do not claim new data or invent references.`

Second request if needed: `MANAGEMENT MODE / FPS-T02: Build a concise task tracker from the supplied research plan and queue. Separate verified progress from reported progress. Identify blockers, dependencies and next actions. Do not mark tasks complete without evidence.`

Download or export each Teamily report (or save its text as Markdown) into `workspace/teamily/FPS-T01/REPORT.md` and `workspace/teamily/FPS-T02/REPORT.md`, respectively. If neither export nor folder access is available, manually copy the text. Do not connect GitHub tokens or give remote write permissions merely to automate a handoff.

## 8. Run the first research cycle

1. ChatGPT prepares or reviews FPS-001, FPS-002, FPS-003 in TASK_QUEUE.md (already defined).
2. Start Claude (FPS-001) and Antigravity (FPS-002) in separate local sessions. Start ChatGPT/Codex (FPS-003 preflight) independently. Each writes its own folder only. If an agent stops for approval, inspect the proposed action.
3. While they work, run Teamily's independent review of the existing audit summary. The optional portfolio manager tracks tasks without declaring them verified.
4. Ensure each agent's REPORT.md contains task ID, status READY_FOR_REVIEW or BLOCKED, source and data traceability, outputs, execution or validation steps, limitations and next decision. A report may be blocked without being a failure.
5. Ask ChatGPT: `Review all available FPS-001, FPS-002, FPS-003 and FPS-T01/FPS-T02 outputs. Verify claims against actual local files and primary evidence. Reconcile disagreements; label each finding accepted, rejected or unresolved. Do not modify sources. Recommend next tasks and update the queue/log only after my approval.`
6. If gaps remain, assign targeted correction tasks. Do not repeat the whole research process. After the principal investigator approves a specific dataset or script, promote a versioned copy into the validated area; retain original source, audit and provenance.

The immediate study gate remains: rating construction and sources unverified, conflicting EMBIG series, no verified five-year USD CDS data as of the prior audit, and no verified comparison cells. Never proceed with causal estimation solely because a balanced panel exists.

## 9. Git workflow after review

Before starting or ending a work session, inspect:

```powershell
git status --short
git diff
git log -1 --oneline
```

The current repo previously showed uncommitted instructions plus other changes, including an ignore-file rename. Do not discard anything. Git recognizes `.gitignore`, not `gitignore.txt`. Review patterns and confirm the remote repository visibility before staging. Use explicit filenames instead of `git add .`. For example, after checking the specified files and ensuring there are no unrelated staged changes:

```powershell
git add -- AGENTS.md CLAUDE.md GEMINI.md RESEARCH_PLAN.md TASK_QUEUE.md RESEARCH_LOG.md START_AGENTS.md MULTI_AGENT_RESEARCH_GUIDE.md
git diff --cached --stat
git diff --cached
git commit -m "Document multi-agent research workflow"
```

Only the principal investigator or delegated supervisor should commit/push. If there are already staged unrelated changes, stop and review them rather than commit them. Before remote sync, inspect `git remote -v` locally (never disclose embedded secrets) and `git status`; if the branch is clean and access is permitted, run `git fetch origin`, examine divergence, then decide how to reconcile. Do not force-push, reset, or blindly pull over uncommitted work. After review and resolution, `git push origin main` is appropriate only for approved and authorized content. If sync fails, keep local work, report the exact error and resolve it before retrying. GitHub is not a license to redistribute financial datasets. OneDrive is not a replacement for Git; avoid simultaneous edits to the same files, Git metadata or branch.

## 10. Daily working routine and expansion

Morning: choose one to three tasks and assign them with output paths and clear acceptance criteria. During the day: agents execute separate tasks; only approved tasks may change master data. End of day: inspect reports, validate evidence, log accepted changes, and commit only reviewed files. Once reliable, reuse the same structure in separate repositories for CAMO, Residual Signal Econometrics, cognitive offloading and other projects rather than mixing unrelated datasets in FastPayment.

No subscription automatically links chat history, credentials, usage allowances or agents from another provider. Do not introduce API billing or autonomous dispatch until the manual workflow works. Agent instructions provide context, not guaranteed enforcement, and all model-generated research requires independent validation.

## Official documentation

- Claude Code desktop: https://code.claude.com/docs/en/desktop
- Google Antigravity local projects: https://antigravity.google/docs/learn/knowledge-work/
- Antigravity project settings: https://antigravity.google/docs/settings/
- Teamily custom agent overview: https://blog.teamily.ai/create-and-train-your-agent-team-effortlessly/
