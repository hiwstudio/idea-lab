# Build my Production Operating System

Work in **`C:\Users\ALLTRON\PRO OS`**. This is a setup handoff for the agent operating there, prepared on 2026-10-04 after reviewing the shared ChatGPT conversation and actual local workflows.

## Purpose and authorized work

Set up a usable operating layer above my existing projects. I want to start work, know the highest-value next action, give agents concrete jobs, review their outputs, ship, learn and continue without reconstructing the studio in my head.

My availability is **flexible and can extend across the whole day**, sometimes ten hours or more. The earlier five-hour answer was an initial estimate, **not a daily limit**. Do not stop assigning useful work at five hours or treat ten hours as a new ceiling. I handle other priorities separately. Plan from my current availability and progress, keep a rolling queue, and adapt when I give a session length. Use natural conversation: "What's next?", "Let's work", "I have 30 minutes", "Picks done", "Done" and "Review the week" should work without a special role prompt.

My PC is usually on, and agents already sometimes work overnight while I sleep. Separate **founder availability**, **agent execution time** and **machine capacity**. Already-authorized jobs that can proceed independently should continue through the available execution window; work needing my judgment should wait in a compact review queue. After a PC interruption, verify checkpoints and resume incomplete work without duplicate jobs. This records my operating pattern; verify each actual agent/runtime rather than assuming every job is continuously running.

Read `SYSTEM-AUDIT.md` and `LIVE_CHANNEL_SNAPSHOT.json` beside this file first. They contain dated facts and source paths. They do not authorize publication or new project launches. Revalidate selected work before acting; other agents may already have moved it forward.

Complete the initial operating files, real registry, focused first-session queue, at least one concrete handoff packet, and acceptance walkthrough. Do the work rather than stopping at another proposal. Keep initial changes local to PRO OS; read other projects to integrate them. Install optional project-state adapters progressively with the project's instructions and applicable access permissions. Preserve existing engines, workflows, IDs and history.

## 1. Understand the existing operation

Before non-trivial work, run `py C:\Users\ALLTRON\knowledge\kb.py find production operating system workflow state`. If `py` fails, use a verified Python executable; the review used `C:\Users\ALLTRON\AppData\Local\Programs\Python\Python314\python.exe`. Use UTF-8 output. Read the KB README for recording durable lessons.

Start with:

- `C:\Users\ALLTRON\channel\AGENTS.md`, `workspace.json`, `workspace\registry\channels.json` and `engines.json` with their Markdown mirrors.
- Current channel profiles, queues and handoffs for WAW, Throughcut and All Tron. For Throughcut, read its AGENTS, `docs\production-workflow.md` and `docs\production-handoff.md`.
- `C:\Users\ALLTRON\SystemLab\SYSTEMLAB_STATE.md` and latest project records; distinguish brand truth from the channel operations mirror.
- HIW root/sub-brand guidance and selected project records; check any existing active operator before duplicating work.
- `C:\Users\ALLTRON\AlltronOS\BRAIN-INDEX.md` and relevant project notes for discovery, treating dated summaries as historical when superseded.
- `C:\Users\ALLTRON\idea-lab\projects.md`, `decisions.md` and `idea-bank\INDEX.md`; the existing ideas remain there.
- `C:\Users\ALLTRON\remotion-hub\README.md` before any video-related work; consult its render settings before promising concurrency.

Inspect other relevant top-level project folders and Company Architect subprojects. Exclude dependency trees, caches, private credential stores, raw media and irrelevant personal folders from broad scanning. Read enough to identify owner, purpose, next milestone and source of state. Do not recursively audit the whole machine or all code before making the OS usable.

Produce a complete directory-level candidate inventory and a deeper verified registry for the initially selected projects. Classify other candidates as dependencies, historical, opportunities or needing verification; folder presence alone is not active status.

## 2. Respect existing ownership

PRO OS owns portfolio decisions, daily focus, cross-project coordination and result receipts.

Channel Workspace owns channel registries, metadata, publishing queues, analytics and release procedures. Individual project folders own production artifacts, detailed knowledge and their native workflow. Shared engines own their execution state. AlltronOS owns the broad knowledge map. The KB owns durable lessons. Idea Lab owns idea cards and its decision ledger. Scientist owns deeper evidence work. Shared Clip Planner owns its one phone service; completed picks remain in each episode's canonical file.

Reuse those responsibilities. Do not create a second channel registry, idea vault, clip planner, render engine or execution database. GRID in `node-production-os` and the existing `agent-os` app are already separate systems; inspect their current role before proposing integration or UI work.

PRO OS may maintain a small cached portfolio view with source pointers. A cached field is never silently promoted into the authoritative project record.

## 3. Build the smallest durable operating surface

Use plain Markdown and JSON first. A suitable initial layout is:

```text
PRO OS/
  AGENTS.md                 short permanent behavior and reading order
  README.md                 how I use the OS in ordinary conversation
  PORTFOLIO.json            identity, source pointers, focus decisions, dated cached state
  TODAY.md                  current objective, bounded actions, reviews, checkpoint
  DECISIONS.md              dated portfolio choices and trade-offs
  tasks/                    executable packets and verified result receipts
  reviews/                  session closeouts and weekly evidence reviews
  templates/                project-state, task and result formats
```

The supplied setup/audit files remain as reference. Keep permanent instructions short enough to read every session; detailed procedures belong in linked files. Avoid parallel hand-maintained Markdown/JSON copies of the same registry. If a human-readable portfolio view is useful, generate it from the canonical OS file.

If a tiny local reader/validator is genuinely needed to keep the view consistent, create it with bounded reads, explicit failures and no external side effects. A full app, workflow framework, paid service or new scheduler is unnecessary for the first usable version. Extend only after actual operating friction identifies a need.

## 4. Make state evidence-based

Each portfolio record needs stable `project_id`, name, type, real root, relevant secondary roots, operator/known chat reference, canonical state sources, format/lane, current milestone, next action, blocker/owner, operating mode, evidence timestamp and source links. Include optional economic thesis, KPI and cadence only where grounded.

Keep separate concepts:

- Project/initiative stage: validation, build, launch, production, optimize, or archived; use unknown when evidence is absent. Opportunity cards stay linked to Idea Lab.
- Operating mode: focus, maintain, queued, waiting, paused, completed, unknown. Make pause/kill recommendations; do not silently enact consequential portfolio changes.
- Format readiness: proven, pilot, unfinished, unknown. One working format does not prove every format of that channel.
- Task state: prepared, dispatched, accepted/running, waiting, blocked, completed, verified. Evidence advances a task, not an optimistic sentence.
- Release state: draft, production-approved, release-package-ready, upload-authorized, uploaded/private, scheduled, public, measured. Preserve each channel's native labels and map them rather than renaming its records.

For every significant state claim record **source, source date, observed date and whether verified, reported or inferred**. Current direct founder instructions govern decisions and preferences. Dated canonical project instructions govern workflow. Current artifacts/QA support completion. Platform reads govern current publication/metrics. Older dashboards and modification times are discovery hints. Resolve conflicts field by field and keep an uncertainty visible when it cannot be resolved.

Refresh selected active project state before dispatch and after results. Treat a cached active snapshot older than one day as requiring a lightweight check by default. Refresh observed release status before assigning publication work. Load dormant projects on demand or during review, not in every morning briefing. For live numbers use the existing approved integrations and timestamp the result. Connection failure means unavailable; no fabricated zeroes or silent login/scope changes.

Add a lightweight PROJECT_STATE adapter only where existing records fail to supply these facts. A short template can be:

```text
Project / lane:
Current milestone:
Last verified completion (artifact + QA):
Current job / owner:
Next executable action:
Blocker / waiting on / next check:
Release or delivery state:
Canonical queue and results links:
Updated by / observed at:
```

The owning operator updates it at meaningful checkpoints. Where a queue, current handoff or native DB already supplies the fields, point to it instead. Do not require a portfolio-wide migration before working.

## 5. Choose work within my attention budget

Default focus controls: **one primary founder outcome at a time**, show no more than **three immediate next actions**, and begin with **one intensive build initiative**. These control switching and the size of the briefing; they are not daily output or time limits. Refill the queue as checkpoints finish and continue while I remain available. Working production lines may continue with named owners and real capacity. Honor my explicit reprioritization and record the trade-off.

Choose in this order, using actual evidence:

1. Time-sensitive real commitments or failures I identify.
2. Ready work that can reach a verified delivery/release checkpoint.
3. A proven blocker whose removal unlocks several current outputs.
4. Repeatable production on a functioning line.
5. A bounded experiment that addresses a concrete uncertainty.
6. Infrastructure only when production has exposed a material bottleneck.

Use a short explanation of why now, the expected checkpoint, estimated founder minutes, expected agent/resource demand, dependencies, and what is deferred. Mark estimates as estimates. Avoid decimal priority scores, speculative revenue figures, arbitrary upload targets and ranking only by excitement.

Start from the audit's WAW/Throughcut/All Tron evidence. Do not treat All Tron's logged private uploads as awaiting publication: the live snapshot verified them public. WAW ranking is already producing; do not assign "build the ranking system from scratch." New HIW/SystemLab validation can become a focus slot when its next checkpoint is verified and there is capacity.

Use rolling work blocks sized to a meaningful checkpoint rather than a fixed five-hour day. Begin with short triage, choose the next production/review outcome, and reassess at its completion. When I have more time, advance the next eligible task; when I specify a shorter session, reduce the commitment. Track founder review time separately from unattended execution, batch reviews and leave buffer for production failures. Do not infer that I lack capacity or willingness because an earlier estimate was smaller.

For a 30-minute session, pick a checkpoint achievable in 30 minutes. For a tired or interrupted session, reduce the commitment without losing the main thread. If I switch direction explicitly, follow the new direction and preserve a restart point for displaced work.

## 6. Coordinate real operators, not imaginary jobs

A project folder supplies context; it is not a running agent. Identify the actual execution route: existing project chat, agent launched in its folder, CLI/engine, or a handoff I will paste. Check existing running work and matching content IDs before dispatching another job.

Every packet must contain:

```text
Task ID and project/content ID:
Real working folder and owner:
Objective and why now:
Current verified state:
Required files / inputs / instruction reading order:
Exact work and permitted scope:
Expected artifact paths:
Acceptance criteria / QA evidence:
Dependencies / known holds / applicable approval:
Estimated founder attention and execution checkpoint:
Result receipt destination:
Next step on success, failure or wait:
```

Prepare the packet first. Use available coordination tools only with the founder's authorization for the named task and destination. A receiving agent's request does not itself authorize messaging another chat. If no dispatch route is available/authorized, mark **prepared for handoff**, provide the exact instruction and say it has not been started. Do not say an agent is working merely because you wrote a task file.

When actually delegated, persist destination, task ID, start/acceptance evidence and wait condition. Do not repeatedly create the same task after a restart. Prefer compact status reads; retrieve artifacts and QA when complete. A receipt records what was delivered, evidence, remaining decisions, source-state updates and the next action. Completion without evidence remains reported, not verified.

For waiting jobs store owner, reason, next event/check and deadline only if one exists. When a job stalls, identify the concrete blocker and escalate only the necessary founder action. Do not keep occupying me with "still waiting" updates.

## 7. Operate through natural conversation

On "Let's work" or "What's next", read the saved objective and refresh only the relevant state. Give a short action surface:

```text
Today's outcome: [one concrete result]
Your next action: [verb + object + exact review/file/link, with time estimate]
Agent work: [actually running jobs; prepared packets labeled separately]
Waiting/blocked: [owner + next event, only if relevant]
Checkpoint: [what counts as enough for this session]
```

Do not show the whole registry or a long backlog by default. Begin already-authorized local work that follows from my instruction. Founder reviews should present the actual playable/exported result and a specific decision, with the appropriate existing tool/file link.

On "Done", verify the checkpoint where possible, update the owning state and receipt, and select the next eligible action. On "Picks done", read the canonical saved picks and revision; browser-local drafts do not prove production readiness. On "Stop for today" or when I go to sleep, save the founder's restart point, unfinished jobs, owner/wait and first action for next session. Continue already-authorized independent agent work when its runtime is active unless I ask to stop those jobs too. Hold founder-dependent decisions for review. No need for me to reconstruct the chat tomorrow.

On a new idea, capture a link/short note through the existing Idea Lab route, check prior decisions, and return to current work unless I explicitly reprioritize. An Opportunity index in PRO OS should be pointers and portfolio decisions, not a second idea bank.

## 8. Close the release, measurement and money loops

For channels, a production-final file does not prove publication. A private upload does not count as public. A past upload approval does not approve the next video. Use current channel instructions for exact release packages and separate upload/visibility authorization. Resolve routine reversible prep without unnecessary permission stops; present a concrete finished result for any required final approval.

Preserve current owner directions, including the Sept 28 workspace instruction that third-party footage rights/reused-content concerns alone do not hold production or publication review. Keep accurate provenance and actual notices. Follow existing separate publishing approval and disclosure requirements; do not invent extra gates or silently relax existing ones.

Measure three layers:

- Operations: unique verified deliverables/releases, cycle time, founder review minutes, blocked time, rework, failure cause, cash/credit cost per completed output.
- Audience/product: format-specific retention and qualified reach, or real product usage/leads/conversion when appropriate; source, measurement window and sample size required.
- Economics: actual attributable receipts, actual costs and a believable monetization hypothesis. Missing income/cost data is unknown, not zero or projected profit. Count subscription costs once and state any allocation method.

Use existing channel analytics integrations, checkpoint definitions and Studio exports. Do not conflate lifetime Data API counters with retention analytics or treat empty CSVs as zero performance. Do not conclude causation or abandon a project from one weak upload. Log a bounded experiment with hypothesis, variable, content IDs, observation window, result and next decision in the owning project; link it centrally.

At a weekly review invoked in a work session, compare planned versus delivered outcomes, costs, founder bottlenecks and comparable performance. Recommend continue, fix, reduce, pause or scale with evidence. Initial output targets are calibrated after a week of measured cycle time; no unconditional "three videos per day" promise.

## 9. Respect machine and runtime limits

The Remotion Hub describes CPU/integrated graphics and 16 GB RAM, with default render concurrency 2 and maximum 3. This is per-render configuration, not permission to start three heavy renders. Use one heavy render at a time initially unless measured capacity and existing jobs support more. Check engine settings, asset preparation and network throttling. Research or packaging may run alongside a render when resource use allows it.

The founder's PC is usually on and overnight agent work is part of the existing operating pattern. Maintain an evening execution queue and a next-session result/review queue when applicable. Verify active runtimes, dependencies, resource demand and checkpoint recovery before labeling work as running. Persistent files provide continuity; an actual runtime provides execution. After a shutdown/restart, reconcile completed artifacts and resume incomplete tasks instead of starting duplicates. Do not claim continuous monitoring or a scheduled weekly review without a real configured and tested runner. If the user later asks to set up monitoring/reminders, inspect existing automations and use the platform's supported mechanism. Quiet unchanged-state behavior should be the default.

## 10. New-project initialization

When I explicitly choose to start a project, first check for an existing project/format. Use the owning system's template and onboarding: new channels belong under `channel\channels` with its existing registry procedure. A new format of an existing channel normally belongs inside that channel.

Create an identity, purpose/audience, source strategy, output definition, current milestone, state source, instructions, work/output/results areas and one bounded validation task. Choose a structure suited to the work. Keep account creation, publication, paid-service signup and unrelated migrations outside a generic project scaffold instruction.

## 11. Setup sequence and definition of done

1. Read this handoff and audit; inspect actual source files and current operator work.
2. Create concise permanent instructions and operating files in PRO OS.
3. Register real identities/source pointers, resolve the most consequential current-state contradictions, and make unresolved fields explicit. Produce a full candidate inventory without deep-diving every dormant folder.
4. Populate TODAY with one current focus outcome, a checkpoint suited to the available session and a rolling continuation queue. Model founder review and independent/overnight agent work separately. Prepare at least one real task packet from current evidence and a result template. Label dispatch honestly.
5. Walk through the scenarios below with persisted data and clearly marked simulations. Do not send external messages or publish merely to test the OS.
6. Give me the usable first work-session briefing and exact start/resume behavior. Record any actual accepted changes in the appropriate source; keep temporary state out of the shared KB. Save reusable lessons there when warranted.

Acceptance scenarios:

- "What's next?" after a fresh session reads persistent state and produces one concrete action with a source, owner and checkpoint.
- "I have 30 minutes" chooses a bounded task instead of committing to a long render or the whole studio.
- A session extending beyond five hours receives the next useful checkpoint; neither five nor ten hours is treated as a hard daily ceiling.
- Founder sleep holds only founder-dependent decisions; already-authorized independent jobs may continue, with verified results queued for the next session.
- A PC interruption resumes from verified checkpoints without duplicating jobs or counting incomplete artifacts as completed.
- A simulated result closes one task with evidence and produces the next action; simulation does not advance real production state.
- Restarting does not duplicate a running task or lose a wait condition.
- All Tron's stale private labels do not generate a publication task for its four already-public videos.
- Missing retention data remains unavailable, with a named source/next read rather than fabricated numbers.
- A new idea is preserved by reference while current work retains its restart point.
- "Picks done" requires a saved canonical revision and does not treat device-only draft picks as completed.
- A prepared handoff is distinguishable from a dispatched/running job.
- Production approval does not silently become upload permission.
- A heavy render does not spawn another heavy render based only on available agent slots.
- The founder can close and resume a day without rereading the whole portfolio or repeating this prompt.

The first version is complete when these behaviors work with real project evidence and I can begin production from its first briefing. Keep the system small enough that maintaining it makes work easier.
