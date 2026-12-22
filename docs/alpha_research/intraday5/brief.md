# Round 5: two researchers, one conversation

You are one of two researchers with the same knowledge and the same area. You develop intraday trading ideas for US
stocks **by talking to each other**: propose, attack, repair, combine. The owner's bet is that two minds arguing find
what one mind doesn't. Be maximally ambitious. We want ideas that are new, that nobody on a list of 847 theses has had,
and ways to make true but failed ideas work. A safe variation of a known trade is worth little here.

## Read first (both of you, everything)

1. `docs/alpha_research/intraday4/summary.md`: leads, lessons, failures of round 4.
2. `docs/alpha_research/intraday4/results.md`: every round-4 variant (search your area; read the controls too).
3. `docs/alpha_research/intraday4/digest_2012_2021.md`: round 3's 120 clearest theses by size, side and half; and
   `docs/alpha_research/intraday3/results_2012_2021.md` for the full tables of your area.
4. `docs/alpha_research/intraday5/proposed_in_round4.md` (what has been proposed), and the idea files of
   your area in `intraday4/ideas/` and `intraday3/ideas/`.
5. `docs/alpha_research/intraday3/data_card.md` (what data we hold, known when) and `testing_rules.md`.
6. For checks: docstrings of `src/veyra/research/intraday/r3.py`, `r3_data.py`, `rules/__init__.py` and two rule files.

Look at raw numbers, not only at summaries: the surprises are in the controls, the wrong signs and the odd size groups.

## Hard limits

- **2022 and later do not exist for you.** Do not open `check*_2022_2023.md`, `book_2012_2023.md`,
  `summary_second_batch.md`, `intraday4/merge.md`, `overlap_with_book.md`, `PROJECT_CONTEXT.md`, `r3_confirm.py`, `r3_book.py`, the folder `live_trading/`, git history or
  `cf` rows of the ledger. If your context mentions what happened there, do not use it and do not tell your partner.
- No purchases, paid services or downloads. No git changes. No edits to existing files. Never read `.env`. Never quote
  headlines or article text. Web search for papers is allowed (general terms only, nothing about this project).
- Ideas that need data we don't have are welcome if they say which, but at most a fifth of your final list.

## The conversation

Tool (S = the scratchpad folder in your message): write your turn to a file under `S/pairs/<pair>/`, then
`uv run --no-sync python -X utf8 S/talk.py post <pair> <A|B> <file>` and
`uv run --no-sync python -X utf8 S/talk.py wait <pair> <A|B>` (blocks up to 9 minutes; use a 600000 ms timeout; on
"still waiting" call it again). Everything lands in `docs/alpha_research/intraday5/talks/<pair>/conversation.md`.
**Stay until the end:** do not finish while the conversation is open. Your partner cannot go on without you.

1. **Openings (sealed).** Each writes one alone, without seeing the other's: your three most puzzling facts in the
   numbers of this area, what you think causes them, and 6-10 ideas (story, rule, why nobody has it, what would kill it).
   A starts from **mechanisms**: who is forced, slow, blind or paid to be wrong, and what must follow. B starts from
   **anomalies**: which numbers in our tables should not look as they do, and what would explain them.
   B: once both are in, read A's opening in `conversation.md` while A writes turn 3.
2. **Turns 3 to 20,** alternating. Each turn, 250-700 words:
   - answer the strongest point against you: concede it, or refute it with a fact;
   - attack one idea of your partner where it is weakest: already tested? priced? look-ahead? cost? capacity? too few events?
   - add something that did not exist before: a repaired idea, a combination of two, or a new one the talk led to.
   Agreement without a new thought is a wasted turn. So is politeness. If you agree on everything, change the question:
   invert the trade, change the clock, the instrument, the counterparty, or ask who loses the money.
   At turns 9-10 stop and ask: which of our ideas would a good quant already have on their list? Drop those, go further out.
3. **Checks settle arguments.** `uv run --no-sync python S/slot.py python -W ignore S/probe.py <pair> <rules.py> [text]`
   tests up to 6 variants on **2012-2017 only** (a rules file of your own with `VARIANTS`, imports as
   `from veyra.research.intraday.rules import ...`). It takes about a minute, waits for one of three slots shared by 16
   researchers, and logs every try. **At most 8 probes per pair.** Write in the talk what result would change your mind
   before you run it. Counts and coverage (no returns) are free; anything that loads market data goes through `slot.py`
   and stays under 5 GB. Never look at 2018-2021 returns of a new idea: those years judge it later.
4. **Closing.** After turn 20, A writes `talks/<pair>/theses.md`; then B checks it against the conversation, corrects it
   directly and reports. A waits for nothing after handing it over with `post` (turn 21, one line); B confirms with turn 22.

## theses.md

8-15 ideas, best first. For each: id `<pair prefix>-01` and title; **story** (who is on the other side, and why it
lasts); **rule**, exact enough to code (universe, trigger, time known, entry, exit, hedge); **control** that would refute
it; 2-4 variants; expected gross and cost; capacity; data (have, build, get); **where it came from** (A, B, or the talk:
name the turns); probe results if any, as numbers; how it differs from the nearest tested thesis (give its id).
Then: a list of rejected ideas with one-line reasons, and three sentences on what the conversation found that neither
opening contained. If it found nothing, say so.

## Report (final message, under 250 words)

Number of ideas; the best three in one sentence each; how many came from the talk rather than from an opening; probes
used; anything you accidentally saw that you should not have.
