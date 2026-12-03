## SeatPass buyer-reply dashboard — existing RepLab
Measured      Source audit + read-only configured database check; lint/typecheck passed.
What it does  Reuses the existing buyer threads, profile review, AI drafts and manual copy/sent log. Adds fresh SeatPass inventory and a separate owner-direction box so replies use current facts and the owner's sales intent.

Steal
- Existing contact isolation, saved conversation log and editable reply options.
- A read-only live catalog snapshot plus approved SeatPass policy settings.
- Per-reply owner instructions kept distinct from the buyer's message.

Ignore
- Starting a second dashboard — the core workflow already exists in RepLab.
- Automatic platform messaging and vector retrieval — unnecessary for this manual workflow.

Verdict       adopt with changes — recommendation; implementation not started
Destination   SeatPass, using the owner's existing Replab dashboard
Cost          Existing two AI passes remain; adds catalog reads/context and focused auth/retry/UI work. No new orchestration engine.
Risk          Incorrect quotes/promises from stale knowledge; default-account access must be repaired before real buyer use.
Evidence      C:\Users\ALLTRON\stemlab\Replab\docs\seatpass-reply-dashboard-plan.md