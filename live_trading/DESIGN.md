# Design of the paper trading system

*Research agents looking for trade ideas: stop here, like in HANDOFF.md.*

This file describes the system as it is now. `AUDIT.md` lists what is still open. `HANDOFF.md` is the original order: the definitions of the
trades and the rules of its sections 8 and 9 still hold, the rest is history.

## How a round goes

`run.py` starts the parts and calls `Engine.step` every five seconds. A round is always the same:

1. Read the broker's orders and positions, once.
2. Ask the strategy what it has decided. It gives the same answer until news arrive, so asking twice does no harm.
3. A new decision gets its dollars (`size.py`) and becomes *lots*, each wanting so many shares until a certain moment.
4. For every stock, set what the lots want against what they have. The difference is one order (`plan.py`).
5. The hedge funds follow the stocks that are really held.
6. Write the orders down, then hand them to the sender's threads (`outbox.py`), the most valuable first.

What a restart could not find again is in the journal. A restart at any minute goes on from there.

## Parts (`live_trading/veyra_live/`)

**Rules: pure functions, compared with research trade by trade**

| File | Job |
|---|---|
| `decide.py` | Insider purchases: EV111, EV110 |
| `decide_news.py` | Results and calls: EV39 |
| `decide_peers.py` | Linked companies: LL25, LL21, L-04 |
| `decide_events.py` | EV34, EV129, UD-03, LW-01, FI-13 |
| `decide_market.py` | By prices alone: SH-02, LD-12, ST-02 |
| `desk.py` | The news and norms that EV39 needs, put together |
| `strategy.py` | Joins feeds, norms, links and prices to the rules; one that lacks something does not hold up the others |

**Data**

| File | Job |
|---|---|
| `edgar.py`, `news.py` | New Form 4 filings; articles, 8-Ks and results times |
| `newstext.py` | Headline, summary and full text of every article and of each later version, with the time of first sight: `data/live/news/text.sqlite`, about 1 GB a year. In a thread of its own, out of the answers that `news.py` asks for anyway; no trade reads it. A copy a week in `data/live/backup`, the last two stay. `known(at)` is for readers |
| `feeds.py` | Runs both in threads; the loop sees the last complete picture and never waits |
| `prices.py`, `market.py` | Massive's prices; one call for the opening, the whole market in one request |
| `evening.py` | After-hours moves of the 300 largest names, for LL21 |
| `scan.py`, `early.py` | Once a minute, which names came near a level of SH-02 or LD-12, and their minute bars; how they opened at their listing exchange |
| `facts*.py` | Dividends and coverage from articles; pinned bid targets; releases, calls and reports from EDGAR |
| `norms.py` | Once a day: universe, volatility, normal volumes, closes → `Norm` |
| `build_links.py`, `links.py` | Once a day: which companies are linked; reading and checking that table |
| `build_facts.py`, `facts_tables.py` | The same for the event trades: brokers, dividends, pinned stocks, releases and reports |
| `build_flow.py`, `flow.py` | The same for ST-02 and LD-12: private investors' share of each stock's volume, and Nasdaq's threshold list |
| `weights.py` | Once a quarter: the weights of the trades |

**Orders**

| File | Job |
|---|---|
| `engine.py`, `plan.py`, `size.py` | The round, the difference to be ordered, the dollars |
| `outbox.py` | Sends in several threads within Alpaca's requests of a minute |
| `guard.py` | Hard limits and the kill switch. Every order passes here |
| `broker.py`, `sim.py` | Alpaca, and a simulated broker for shadow days, tests and rehearsals |
| `journal.py` | SQLite record of decisions, lots, orders and fills. `VERSION` rises when a table changes |

**The day**

| File | Job |
|---|---|
| `__main__.py` | The commands |
| `supervise.py` | `start`, `watch`, `prepare`: keep the session alive, build the norms |
| `run.py` | The session itself |
| `sessions.py`, `timing.py` | Our own calendar beside the broker's; whether the PC's clock is right |
| `hands.py` | `status`, `kill`, `adopt`, `release` |
| `alerts.py`, `report.py`, `backup.py` | Messages, the page about a session, copies of the journal |
| `compare.py` | After the close: what our own system should have made with the same trades, by Massive's prices, against the paper account's fills. How each price is defined, and how the difference is split, stands at its top |
| `track.py` | Every evening: what each alpha made on the session by our own rules at Massive's prices, for the graph on its page (`data/live/tracked`). Has nothing to do with the paper account. `track_inputs.py` puts together what was known, `track_build.py` makes the morning's tables if the program was off, `track_rules.py` asks the live rules, `track_price.py` has research's engine price the trades. `track_calls.py` decides NE65, an alpha that is only tracked: the program that trades does not know it and sends no order for it. What it writes and when everything is there stands at its top |
| `freeze.py` | A fixed copy of research's code and tables for the norms |
| `settings.py`, `model.py` | Paths, sizes, limits, clock times; the types the parts exchange |

**Checks:** `replay.py`, `replay_peers.py`, `replay_events.py`, `replay_facts.py`, `replay_market.py` and `replay_size.py` compare decisions
and sizes with research on 2012-2021. `rehearse.py` runs whole past sessions through the real strategy, engine, guard and
sender. `probe.py` tests the connection with one-share orders.

## Principles

- **The runtime imports nothing from `veyra`.** Other agents edit it while we trade. Offline tools (`norms.py`'s
  build, `replay.py`) may import it, never change it.
- **Own environment:** `.venv-live`, made from the same lock file (the command is under "A new installation").
- **Own data:** everything is written under `data/live/`. The shared tables are read only.
- **2024-2026:** prices and volumes are read for the daily norms only. No rule runs on past sessions of
  those years; live sessions from now on are the exception.
- **Polling, not streams.** Every 5 seconds the loop asks for the current state. A missed message cannot leave us wrong.
- **Orders are written down before they are sent,** under an id that follows from the decision. After a
  timeout or a restart the order is looked up by that id.
- **Lots and orders:** a *lot* is one exit of one decision (EV110 has two). An *order* is one symbol at one
  moment and may serve several lots; its fills are shared out. If one lot buys what another sells, the shares change
  hands in our book and no order is sent. Hedges are one net order per ETF.
- **Alpaca holds one position per stock.** It refuses an order while an opposite one is open, and one that would go
  through zero. At the close a reversal is therefore two orders: the first at the market at 15:43, the rest in the auction.
- **The clock before the opening:** decisions from 09:25:10 with the last prices before 09:25, which are then kept.
  News published by 09:27:00 still counts, at the price of that moment, and is marked `late`, since research has no such
  trades. The last decision is made at 09:27:40 and the last order leaves at 09:27:52; Alpaca refuses them from 09:28.
- **Times** are aware datetimes in UTC, shown in New York time.
- **Getting out never waits.** Exits need no price, no norms, no clock check and no working news feed, and pass every
  dollar limit; they never sell more than the broker says we hold. Whatever is broken stops *new* trades only.
- **"No answer" is not "nothing there".** A request that failed is asked again; if it stays out, the trade is written
  down as missed, never decided on a guess.
- **A hedge follows its stock:** it goes on after the fill. On paper all changes of the evening go to the market at 15:57
  (`TIMES.hedges_close`), because the paper account fills no ETF in the closing auction: two of two came back on 23 December,
  while two of two stocks filled. With `hedges_close = None`, for a real account, they go through the auction like the stocks.
  Earlier in the day a hedge follows what was really sold, for in a halt nothing is. Stock that did not leave in an auction
  is hedged again. A hedge that is missing for three minutes stops new trades.
- **ETFs are hedges and nothing else,** so where the broker holds other shares of them than our book says, the book follows. A stock
  in which the two differ is left alone and told.
- **No order goes out without a limit** (the owner's rule of 2026-12-31; `broker.py` refuses one). On the first paper day the paper
  auction gave most of LL21 back, and the market then took 1.8% more than the real auction. Widths are in `settings.Paying`, tested on 2012-2021.
  - *Opening auction:* one normal day's move (1-4%) from the price of the decision. The backtest pays the auction whatever it is; a
    quarter of a day's move would lose 16-36% of the six trades' profit, a whole one up to 12% (EV39 12%, EV129 and LL21 8%, the others under 2%).
  - *What the auction leaves* stays wanted at that limit and never dearer than the session opened, until about 09:35. Then it is given up.
  - *Entries of the session, and exits at a minute or by an event:* three orders, one a minute, for the backtest pays the mean of three
    minutes. Entries have a cap of a quarter of a normal day's move (0.25-1%) and are never sent after the price.
  - *Other exits, and hedges:* a limit beyond the bid or ask, sent again at a new one when the price has left it behind, or after four
    minutes without a fill (there may be no quote). An exit that is five minutes late is told.
  - *Exits at the close:* on paper at limits near the bid or ask from 15:50 (`TIMES.exits_auction = False`, the owner's decision of 2027-01-01), for
    the paper account has no real auction and may give the shares back after 16:00, when the hedges are gone. Stocks that something enters
    at the close stay in the auction. With `True`, for a real account, all of it goes into the auction as in the backtest, with a limit
    against senseless prices only (20-50%), and what the auction refuses goes at limits from 15:50.
  - *Exceptions, on the owner's word only:* `kill --flatten` (Alpaca closes everything at the market), and the days in `settings.LAST_CALL_DAYS`
    (2026-12-31 alone): exits at the close go at limits from 15:50, and what is still held at 15:58 goes at the market. An order whose limit the
    market would pay already is left alone then: a new one would only wait again.
- **Orders with a limit of their own (L-04, UD-03) go on after the auction only if the session opened within it:** for the others
  "unfilled" is a right result. On 23 December the paper account gave back three of three one-share orders for the opening auction; all
  three were ETFs. How it treats stocks and limits there only the first sessions can show; at 09:32 a message says how many limit orders
  came back although the price was within the limit. Paper results of the opening say nothing about the price of a real auction.
- **A day that closes at 13:00** opens no trade; what is due leaves from 12:50 at the market. The shadow mode trades on such a day
  until 12:30, for practice.
- **Every decision is recorded,** also those that were skipped or missed, with the reason.

## What is built when

| New York time | What | How long |
|---|---|---|
| from 20:30 the evening before | Norms, then links (`prepare`) | 5 min |
| 20:35, every day | Texts of the news that no session saw, marked as not seen live (`newstext.py`; log in `data/live/news/text.log`). Each session's start does the same | seconds |
| from 22:20 | Tables of the event trades; EDGAR's index of the day comes at about 22:10 | minutes; the first time 20 |
| from 05:30 | Table of private investors. Massive publishes the day's trades, 2.7 GB, between midnight and 05:30 | under 10 min |
| from 09:46, in the session | The scanner's picture of the market | 6 s after each minute |

`watch` builds in the morning what the evening did not finish (`data/live/built/` says what is whole), and tries again what fails until 09:20.
A table that is missing costs only its own trades, and the "ready" message names them. No build is started between 09:20 and 09:40.

A new installation needs its own environment: `UV_PROJECT_ENVIRONMENT=.venv-live uv sync --frozen` in the root of the repository. It, or one that stood still, first fetches a file of 2.7 GB for each session that research's tables lack. Start
`build_flow` by hand then, the evening before.

## Running it

Commands from `live_trading/`, with `../.venv-live/Scripts/python -m veyra_live ...`:

| Command | When |
|---|---|
| `start` | For Windows' task scheduler, every few minutes: starts `watch` without a window if there is a session and it is not running. Registered as "Veyra start" (from 28 December 2026, 07:00 to 20:00, with `--orders`) and "Veyra prepare" (daily 20:35); how, stands in `supervise.py` |
| `watch` | By 09:00 New York time. Copies the program to `data/live/code/` and runs that copy, so that edits here do not reach a running session; builds the norms, runs the session, starts it again if it stops or hangs. Without `--orders` nothing goes to Alpaca (shadow day) |
| `prepare` | In the evening after 20:30: the norms of the next session, in case the morning's cannot be built, then links and tables. Runs until about 22:30 |
| `weights` | After research has solved them with all data to the last session of a quarter, before the next one begins: the file's `next` counts from then on. Until then the old ones stay in force |
| `freeze-research` | After a change in research's code that the norms should follow; says what differs first |
| `status` | Any time: positions and open orders, ours and the broker's |
| `kill`, `kill --flatten` | Cancel everything and refuse new orders; the second also closes all positions. Watches for about 15 s that nothing arrives late. From 09:28 and from 15:50 orders for the auction cannot be cancelled: then it runs until the auction is over, minutes; leave it running |
| `adopt` | After closing something by hand at the broker, or a merger: our book follows the broker. Refused while orders are open |
| `release` | Undo `kill`; refuses while positions and book differ (then `adopt` first) |
| `report --session D` | Write a session's page again |
| `python -m veyra_live.newstext` | Any time: fill gaps in the texts of the news by hand. `--count` only says how many there are |
| `python -m veyra_live.compare` | Our system against the paper account again, with all prices there are now: `--session D` until a day, `--since D` from a day on, `--out FOLDER`. The session does it by itself at its end: page and `lots.parquet` in `data/live/paper/compare/`, one line to the phone |
| `python -m veyra_live.track` | In the evening: every session that is not final yet (the new one, the one before, gaps). `--session D`, `--since D` for past ones, `--force` at any hour. A failure of the evening job goes to the phone. `--task` registers it with Windows at 17:00 on weekdays ("Veyra track", log in `data/live/tracked/work/track.log`); done on 1 January 2027 |

- The PC must stay awake with the lid open and the network on. `watch` keeps Windows from sleeping, not a closed lid
  or an update from restarting it. After a restart somebody has to log on, then the task "Veyra start" goes on: the state is in the journal.
- Alerts go to `data/live/alerts/alerts.log`, those of the session also to its log and report; with `NTFY_TOPIC` in `.env` also to a phone
  (ntfy.sh; what needs a hand arrives as urgent). Two messages must come every
  session: "ready" at 09:10 and "done" after the close. If one is missing, look: a PC without power or network cannot say so.
- If positions and book differ, nothing new is opened until they agree; the report and `status` show the difference.
- A name with an unclear split or a spinoff is not traded that day. Splits during a hold are handled. Mergers, spinoffs and ticker changes need `adopt`.
- One reader at a time per feed: do not run `python -m veyra_live.news` or `.edgar` next to `watch`.

## Before changing anything

```
.venv-live/Scripts/python -m pytest live_trading/tests -q -p no:cacheprovider       # from the repository's root
uv run --no-sync python -X utf8 -m veyra_live.replay                                # from here on in live_trading/
uv run --no-sync python -X utf8 -m veyra_live.replay_size
uv run --no-sync python -X utf8 -m veyra_live.rehearse --from 2018-02-05 --sessions 2 --chaos 0.05 --seed 3
```
