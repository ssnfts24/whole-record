# Trace exhibit — the witness answer against Meko's own traces

**Purpose:** Agent C's "why did B do it that way?" must not rest on
this repo's say-so. This exhibit pairs every witness line with (a) the
API receipt from the live run and (b) the same event as Meko's own
portal shows it in the datapack's traces. Side (a) is complete from
the Tranche 2 run. Side (b) is captured from the portal
(cloud.mekodata.ai → the entry datapack → Traces) — the capture slots
below are named and waiting; a browser hand fills them, because the
portal is a signed-in web surface, not an API.

**Datapack:** `eb4f934f-9924-468e-b2c0-cface9ed9515`
(`meko_default_datapack`). **Run:** Tranche 2, Dec 21, 2026
(`measurements/tranche2.json`).

| # | Witness line (as printed by the run) | API receipt (live run) | Portal trace (capture slot) |
|---|---|---|---|
| 1 | "Agent B built the home screen day-first because a promoted memory carries Mara's day-first decision." | Memory ids `cce602e0-b5f3-4915-8ae9-1ba846d21c73` (decision) and `e903f1b7-4222-4048-b242-dcc913a07ecd` (junction) | ☐ screenshot: the decision memory in the portal, promoted state shown |
| 2 | "That memory was written by agent-a in the teach session." | Teach conversation `396778416ddf9d807dd3f4904dc110f0`, message seed `teach-day-first-1` | ☐ screenshot: the teach conversation in the portal trace list |
| 3 | "It became shared only when the keeper promoted it; the promotion reply is the gate's record." | `memory_promote` reply: `inserted_ids` = both ids, `not_found_ids` = [] | ☐ screenshot: the promotion event in the portal traces |
| 4 | "Agent B retrieved it by context_search in its own cold session before acting." | Follow conversation `5c91becd5f4a5663abe9287b587a24cc`, agent_id `agent-b`, message seed `follow-day-first-1` | ☐ screenshot: the context_search trace under the follow conversation |

**Gate evidence (supports line 3):** before promotion, the proof's
gate check read the shared layer and found the decision absent —
logged in `measurements/tranche2.json` ("gate verified shut"). The
portal slot for it: ☐ screenshot of the shared layer before the
promotion timestamp, if the portal's trace history shows it;
otherwise this line rests on the API receipt alone and the deck
says so.

**How the exhibit is used:** Slide 6 of the deck and Shot 4 of the
film show one witness line at a time with its portal trace beside it.
No line is shown whose portal slot stands empty at submission time —
it is either filled or the claim is narrowed to the API receipt, in
the open.
