# Design of the paper trading system

*Research agents looking for trade ideas: stop here, like in HANDOFF.md.*

`HANDOFF.md` says what to build and why. This file says how the parts fit. The rules of its sections 8 and 9
apply to all of it.

## Parts (`live_trading/veyra_live/`)

| File | Job |
|---|---|
| `settings.py` | Paths, sizes, hard limits, clock times. Knows only the paper address |
| `model.py` | The types the parts exchange; event time to session minute |
| `decide.py` | The insider rules (EV111, EV110) as pure functions |
| `edgar.py` | New Form 4 filings from EDGAR → `InsiderBuy` |
| `news.py` | Benzinga articles, 8-Ks and results times → `NewsEvent` |
| `decide_news.py` | The news rules (EV122, EV39, EV12, LL58) as pure functions |
| `norms.py` | Daily norms of the universe and ETFs → `Norm`, one file per session |
| `prices.py` | Live prices from Massive |
| `early.py` | The first 15 minutes of a session from trades and minute bars, for LL58 and EV12 |
| `desk.py` | Runs the news rules during the session and fetches what they ask for |
| `broker.py` | The broker interface and its Alpaca version. Nothing else talks to the broker |
| `guard.py` | Hard limits and the kill switch, around the broker |
| `journal.py` | SQLite record of decisions, lots, orders and fills; state after a restart comes from it |
| `sim.py` | A simulated broker, for shadow days, tests and rehearsals |
| `engine.py` | One round of the loop: what is due now, in which order |
| `__main__.py` | The commands (`python -m veyra_live --help`); a round every 5 seconds |
| `report.py` | The page about a session, in `data/live/{shadow,paper}/reports/` |
| `timing.py` | How far our clock is off |
| `replay.py` | Runs the rules on 2012-2021 and compares with the research engine's trades |
| `rehearse.py` | Whole past sessions of 2012-2021 through the real loop, with failures on purpose |
| `probe.py` | Connection and order-type tests (handoff steps 1 and 2) |

## Principles

- **The runtime imports nothing from `veyra`.** Other agents edit it while we trade. Offline tools (`norms.py`'s
  build, `replay.py`) may import it, never change it.
- **Own environment:** `.venv-live`, made from the same lock file.
- **Own data:** everything is written under `data/live/`. The shared tables are read only.
- **2024-2026:** prices and volumes are read for the daily norms only. No rule runs on past sessions of
  those years; live sessions from now on are the exception.
- **Polling, not streams.** Every 5 seconds the loop asks for the current state. A missed message cannot leave us wrong.
- **Orders are written down before they are sent,** under an id that follows from the decision. After a
  timeout or a restart the order is looked up by that id.
- **Lots and orders:** a *lot* is one exit of one decision (EV110 has two). An *order* is one symbol at one
  moment and may serve several lots; its fills are shared out. Hedges are one net order per ETF and moment.
- **Times** are aware datetimes in UTC, shown in New York time.
- **Getting out never waits.** Exits need no price, no norms, no clock check and no working news feed, and pass every
  dollar limit; they never sell more than the broker says we hold. Whatever is broken stops *new* trades only.
- **"No answer" is not "nothing there".** A request that failed is asked again; if it stays out, the trade is written
  down as missed, never decided on a guess.
- **A hedge follows its stock:** it goes on after the fill. In the closing auction, and in the last ten minutes, it comes
  off once the stock's exit is accepted; earlier in the day it follows what was really sold, for in a halt nothing is.
  Stock that did not leave in an auction is hedged again. A hedge that is missing for four minutes stops new trades.
- **What the opening auction leaves unfilled is bought at the market,** until 09:40. Alpaca's paper account has no real
  auction: it fills such orders at the quote for about 30 seconds and then gives them back. On 23 December three of three
  one-share tests came back unfilled. Paper results of the opening trades say nothing about the price of a real auction.
- **Every decision is recorded,** also those that were skipped or missed, with the reason.

## Running it

Commands from `live_trading/`, with `../.venv-live/Scripts/python -m veyra_live ...`:

| Command | When |
|---|---|
| `watch` | By 09:00 New York time on a session. Copies the program to `data/live/code/` and runs that copy, so that edits here do not reach a running session; builds the day's norms, runs the session (by 09:05 with or without new norms), starts it again if it stops or hangs, writes the report after the close. Without `--orders` nothing goes to Alpaca (shadow day); `--news` adds EV122, EV39, EV12 and LL58 |
| `status` | Any time: positions and open orders, ours and the broker's |
| `kill`, `kill --flatten` | Cancel everything and refuse new orders; the second also closes all positions. Watches for about 15 s that nothing arrives late |
| `adopt` | After closing something by hand at the broker, or a merger: our book follows the broker. Refused while orders are open |
| `release` | Undo `kill`; refuses while positions and book differ (then `adopt` first) |
| `report --session D` | Write a session's page again |

- The PC must stay awake with the lid open and the network on. `watch` keeps Windows from sleeping, not a closed lid
  or an update from restarting it. After a restart run `watch` again: the state is in the journal.
- Alerts go to the log and the report; with `NTFY_TOPIC` in `.env` also to a phone (ntfy.sh). A message at the
  end of each day says that it is done; if it does not come, look.
- If positions and book differ, nothing new is opened until they agree; the report and `status` show the difference.
- Splits during a hold are handled. Mergers, spinoffs and ticker changes need `adopt`.
- One reader at a time per feed: do not run `python -m veyra_live.news` or `.edgar` next to `watch`.

## Before changing anything

```
.venv-live/Scripts/python -m pytest live_trading/tests -q -p no:cacheprovider      # from the repository's root
../.venv-live/Scripts/python -m veyra_live.replay [--rule news]                    # the rules against research
../.venv-live/Scripts/python -m veyra_live.rehearse --news --from 2018-02-05 --chaos 0.1 --seed 3
```
