# FastPayment shared research rules

Principal investigator: Prof. Dr. Faisal Nawaz Mir. ChatGPT is the research supervisor; the investigator approves research decisions. Read `RESEARCH_PLAN.md`, `TASK_QUEUE.md`, the handover, and the latest harmonization audit before working. Your role is specified in the task prompt; these rules apply to every agent.

- Work only on the named task, in `workspace/<agent>/<task-id>/`. Existing project files, other agents' outputs and original datasets are read-only inputs. Never overwrite, delete, move, rename, commit or publish them without PI approval.
- Do not change root instruction files or the shared queue. Write progress and conclusions to your own `REPORT.md`. In your report list exact output paths, input provenance, scripts and execution commands, discrepancies, missing evidence and next decision. Use status READY_FOR_REVIEW or BLOCKED; only the PI/supervisor can approve.
- Preserve original source files, URLs, retrieval dates, series identifiers, units, coverage, aggregation, access/reuse conditions and SHA-256 checksums. Distinguish sources consulted from actual observations acquired. Never fabricate or impute missing spreads, CDS, ratings, dates or sources. Mark uncertain facts as such.
- Keep prior and Claude EMBIG candidates separate; never substitute local-currency yield gaps for CDS or hard-currency spread. Do not classify unknown histories as never-treated. No causal estimation until treatment, comparator and outcome definitions are independently validated and the supervisor approves.
- Do not read or disclose credentials, tokens, private account configuration or unrelated personal files; do not bypass site access controls or license restrictions. Keep agent permissions on normal approval settings.
