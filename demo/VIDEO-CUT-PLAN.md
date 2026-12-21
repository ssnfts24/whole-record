# Demo video — full cut plan

**Film:** *Whole Record — One Memory, Carried Whole*
**Length:** target 4:30, hard limit 4:59 (submission rule: under 5:00).
**Script:** `DEMO-SCRIPT.md` (DRAFT — every caption waits on Aaron's
batched exact-text pass; no caption in this plan is final text).
**Centrepiece:** the cold follow (Shot 3). Everything before it is
setup; everything after it is proof it was real.

## Capture method

- Desktop capture (OBS), two agent windows side by side plus the Meko
  portal in a third view. Coding agents are desktop things; the demo
  lives where it honestly lives.
- All on-screen agent action is **real runs of this repo's scripts**
  against the live datapack — no typed-ahead terminals, no staged
  output. Where a run's real output is long, the cut trims *waiting*,
  never *content*: any trimmed run is shown with its command line and
  its exit state visible.
- The follow beat inside the film is the same run the 60-second
  capture (`capture/follow-capture.mp4`, from `src/capture_follow.py`)
  records standalone for Aaron's verdict. One run, two uses — the
  film never shows a follow the capture didn't.

## Shot list with timings and assets

| # | Time | Picture | Source asset | Claim it carries |
|---|---|---|---|---|
| 0 | 0:00–0:25 | Two empty agent windows; between them, one closed record | staged set, no run | none (framing) |
| 1 | 0:25–1:05 | Agent A teaches; decision saved as private candidate | `proof_roundtrip.py` teach beat, real terminal | a learning starts private |
| 2 | 1:05–1:20 | The gate: candidate waits; keeper promotes; portal trace entry appears | portal capture + promotion reply | promotion is the keeper's act, and it is recorded |
| 3 | 1:20–2:20 | **The follow.** Agent B, different client, cold session; `context_search`; builds day-first | `capture_follow.py` run | the money shot: followed, never told |
| 3i | within 3 | Inset, 20 s max: same task, no datapack — the agent opens on a menu | one no-memory run, labelled as such | the drift, shown once |
| 4 | 2:20–3:20 | The witness: Agent C's citation-first answer, each line pointed at its trace; portal-trace exhibit beside it | witness output + `demo/TRACE-EXHIBIT.md` captures | "why?" is answerable from the record |
| 5 | 3:20–4:05 | Carried whole: parallel additions, union merge, record read back whole; damaged record refused, reason on screen | local spine run (`whole_record.py` battery footage) | nothing lost; damage refused whole |
| 6 | 4:05–4:30 | The token table; closing card | `measurements/tranche2.json` + tranche3 table | the numbers, losses included |

## Sound and text

- Captions lead (house practice). No narration track is assumed; if
  the cut reads better voiced, that is decided at the edit, and the
  words still pass the same exact-text gate.
- No music bed under the follow beat — the search returning is the
  sound of that minute.

## Verification before the cut locks

Every number on screen is checked against `measurements/`; every
on-screen run is re-run from a clean checkout; the captions are
checked against the runs they describe. A caption the run doesn't
prove is cut, not softened.
