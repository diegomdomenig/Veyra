# Handoff: paper trading Veyra's intraday trades on Alpaca

> **History.** The system is built; `DESIGN.md` describes it, `AUDIT.md` lists what is open. Still in force here: the definitions of the
> trades (section 3) and the rules of sections 8 and 9.

*Written 2026-12-22 by the research agent, for the agent that builds paper trading. The owner chose Alpaca over Interactive
Brokers (IBKR) the same day, mainly for its commissions; IBKR is the backup. Checked and updated the same evening: what the Massive plan
delivers, the peer list, the PC clock, the reference trades.*

> **If you are a research agent looking for or testing trade ideas, stop here and do not read on.** This file names
> trades by their 2022-2023 results, which idea work must not see.

> **Update 3, 2026-12-23: the live system was audited; read `AUDIT.md` beside this file next.** It lists what to fix before the next paper week, what the
> 15 trades still need, and the order of work. The three points that change this handoff:
>
> - **Alpaca's commission-free plan has no auction orders.** They need Elite Smart Router: $30,000 deposit and $0.004 a share on every order of the account. That costs the strategy
>   about 5 points a year. The owner decides; until then nothing changes on paper.
> - **Each trade now has a weight that changes every quarter** (owner's decision), on top of the volatility sizing: section 3.
> - The hedges and exits of some trades were described wrongly here; section 3 is corrected.

> **Update 2, 2026-12-23, last changed that afternoon: the strategy is now fixed at 15 trades** (owner's decision, after seeing 2024-2026).
>
> - **Out: EV12, EV122, LL58, CR-06, RT-02 and both E-01 trades (up and down).** EV12, EV122 and LL58 are already in your code: switch them off, or take them out. **EV12 is new on this list**; an earlier version of this update still had it in. Its edge goes almost entirely to the cost of a market entry at 09:45.
> - **In: the 15 trades of section 3**, defined by `NAMES` in `src/veyra/research/intraday/strategy.py` (called `book17.py` until today). Six of them are your existing ones: EV111, EV110 (two exits), EV39, LL25, LL21.
> - **Size changes:** no longer $25,000 a trade, but $25,000 x 2% / the stock's daily volatility, between $5,000 and $25,000 (section 3).
> - The pipe-clean doesn't wait for the nine new trades. L-04 comes first among them: about 60% of the backtested profit of 2024-2026.
> - What supersedes what: where the older update below differs, this one counts.

> **Update, 2026-12-23, decisions of the owner:**
>
> - **LL25 and LL21 may come back**, with our own peer list from 10-K texts in place of the expired TNIC-3 links:
>   `src/veyra/links/tenk.py`, table `data/clean/links/edges_tenk.parquet`. A new month takes seconds:
>   `python -m veyra.links.tenk --live --until <last session of the month>`. It needs the new 10-K texts first. Use the `known` date.
> - ~~EV122 changes: no shorts in fund names.~~ EV122 is out, see above.
> - **More trades held on 2022-2023** (`docs/alpha_research/intraday6/check_2022_2023.md`); those that stayed are in section 3. Nothing here
>   needs them for the pipe-clean. L-04 will matter most. It is a limit order in the opening auction, so check early
>   that Alpaca takes those. If it doesn't: a market order there, only for implied moves over 0.75 daily volatilities, made the same per trade in 2022-2023. L-04 also works without the TNIC-3 links
>   (`rules/f301_limit.py`, variant "links counted without tnic3").

## 1. The job

Build what takes Veyra's intraday rules from live data to orders in an Alpaca paper account.

**The owner's goal is a pipe-clean, not a test of the edge.** Paper trading will run for a week or two. It succeeds when:

- the accounts, permissions and data feeds work;
- the right signal is produced at the right minute;
- the right orders go out, fill or fail visibly, and are closed on time;
- positions, cash and logs agree at the end of the day.

Paper profit does not matter, and nor do unrealistic fills. If this works, the owner wants to consider real money soon
after, so build it so that the same code can run live later. Keep everything that talks to the broker behind one small
interface, so that a move to IBKR would not touch the trading logic.

**Division of work**

- **The owner** opens the accounts, accepts agreements, buys data, and creates the API keys and puts them in `.env`.
- **You** write the code, and give the owner exact steps for anything only they can do.
- **Ask before** any purchase or sign-up, and before any order on a non-paper account.

This is a separate track from research. Keep it in its own folder: this one, or whichever the owner prefers.

## 2. Veyra in two minutes

Veyra looks for small, repeatable edges in US stocks. The universe is the 2,000 most traded US common stocks, rebuilt
monthly, plus 33 ETFs. Python 3.12, `uv`, polars, numpy; Windows 11, 28 cores, 32 GB RAM.

The intraday trades are **sparse and triggered**: something happens to a stock (a filing, a rating change, news at a
similar company), we trade it once, hedge with an ETF, and leave on a fixed rule. Nothing rebalances every minute, but
an event can arrive in any minute, so the system has to look for new trades every minute of the session.

**Evidence.** Rules were chosen on 2012-2021 and checked once on 2022-2023, where 11 of 18 held. Nine of them form a
first book with a backtested 21.3% a year after modelled costs on $1M. More trades followed, and on 2026-12-23 the owner had
2024-2026 looked at: 15 of 22 trades stayed. In a backtest with the quarterly weights they make 23.0% a year after modelled costs on 2024-2026, net Sharpe 4.5 (before the corrections of that evening 24.2% and 4.6, and 19.5% and 3.7 with Alpaca's commission for auction orders), but the seven that left were
picked with those same years in view, L-04 earned nothing in the second half of 2026, and 10 bp more cost a trade would leave little (6.5% before the weights). Expect less live
(`docs/alpha_research/intraday6/book_2024_2026.md`).

**Read, in this order**

1. `docs/alpha_research/intraday3/testing_rules.md`: what is known when, and how fills are assumed.
2. `check_2022_2023.md`, `check2_2022_2023.md` and `book_2012_2023.md` in the same folder: the trades and the
   sizing rules.
3. `src/veyra/research/intraday/r3.py` and `r3_data.py`: docstrings first.
4. `docs/alpha_research/intraday3/data_card.md`.

`PROJECT_CONTEXT.md` is written for the owner's website; its summary describes the older daily work.

## 3. The trades

`t` in the code is minutes after 09:30 New York time, so -5 is 09:25. Rules are in
`src/veyra/research/intraday/rules/`. **The code decides wherever this table is too short.**

| Trade | Trigger | Side | Enter | Exit | Hedge | Code |
|---|---|---|---|---|---|---|
| EV111 | Officer or director bought at least $50,000, form filed overnight, expected gap under 3% | long | opening auction | close | sector ETF | `f138` |
| EV110 | The same, filed during the session (09:35-15:30) | long | next full minute | half at the close, half at the close 3 sessions later | sector ETF | `f138` |
| EV39 | Guidance story overnight without results, gap at least 1 normal night | with the gap | opening auction | next close | sector ETF | `f124` |
| LL25 | Company reported last evening and moved at least 2 daily volatilities: its closest smaller peers | with the reporter | opening auction | close | sector ETF | `f67` |
| LL21 | One of the 300 largest names moved at least 4% after hours: its closest peers | with the mover | opening auction | close | sector ETF | `f67` |

These five rows are six trades (EV110 counts twice, once per exit). The other nine of the strategy, built since:

| Trade | Trigger | Side | Enter | Exit | Hedge | Code |
|---|---|---|---|---|---|---|
| EV34 | Dividend raised by 10% or more, first dividend, or cut | with the news | overnight news: the first 3 minutes from 09:30 at the market, not the auction; otherwise 5 minutes after the news | close, 3 sessions later | sector ETF | `f114` |
| EV129 | First coverage at hold or sell, at most 3 brokers on the stock | short | opening auction | close, 3 sessions later | sector ETF | `f144` |
| **L-04** | A company moved at least 2 daily volatilities on overnight news; names tied to it by at least two kinds of link, without news of their own | with the implied move | **limit** order in the opening auction, at a third of the implied move | close | sector ETF | `f301` |
| LW-01 | Results or a results call today, and the day's move against the sector is over one daily volatility at 15:40 | with the move | closing auction | next opening auction | sector ETF | `f454` |
| LD-12 | Up 5% and three daily volatilities since the open without news | short | the next minutes | the stock's next article or 8-K, at the latest the close | its fund, see below | `f450` |
| FI-13 | The results had no cash flow statement; the later 10-Q shows it | best fifth long, worst fifth short | closing auction | close, 3 sessions later | sector ETF | `f451` |
| ST-02 | The 20 deepest gaps down of the day, only in names the public trades much | short | opening auction | close | its fund, see below | `f458` |
| SH-02 | The fourth or later stock of an industry to fall 8% in the session | long | the next minutes | close | sector ETF | `f403` |
| UD-03 | Takeover target with an agreed price | long | **limit** order in the opening auction, 12 bp under the fair price | close | none | `f426` |

The exact variants: `PLAN` and `PLAN_2` in `r3_confirm.py` for the trades named EV or LL, `NEW` in `r6_book.py` for the rest. These lists also hold trades that
failed or left; use only the ones above. Do not run those modules.

**Hedge:** in one ETF order per entry time for the net amount. **How much differs by trade** (corrected on 2026-12-23):

- equal dollars the other way: EV111, EV110, EV39, LL25, LL21, EV34, EV129, LW-01, FI-13;
- dollars x the stock's beta to its sector ETF (`beta_sec`): L-04, with the beta cut to 0-3, and SH-02;
- the stock's own fund (`f407.own_fund`): ST-02 and LD-12. XBI for SIC 2833-2836 and 8731, XOP for 1311, 1381, 1382 and 1389, otherwise the sector ETF at beta;
- none: UD-03.

**Weights by trade (owner's decision, 2026-12-23).** The dollars from the volatility sizing are multiplied by a weight per trade, half way between 1 and the best mean-variance
mix of the trade's last two years (`strategy_mvo.py`, plan "mvo, half way"). After the weight no trade is over $25,000 (at $1M). They are solved again before the first session of
each quarter, next for 2027-01-04. The file is `data/ho_book/research/intraday/strategy/weights.json`, which research writes: `weights` holds one value per quarter, the last one in force;
`next` is provisional until the December trades are in. Copy it into `data/live/` and check its quarter at every start: an old file must alert, not stop trading. In force now
(from 2026-10-01):

| Trade | Weight |
|---|---|
| EV110 | 2.00 |
| EV110 3d | 2.00 |
| EV129 | 2.00 |
| FI-13 | 2.00 |
| UD-03 | 2.00 |
| LD-12 | 1.65 |
| L-04 | 1.17 |
| EV39 | 0.99 |
| EV111 | 0.98 |
| LL25 | 0.79 |
| LW-01 | 0.75 |
| LL21 | 0.71 |
| SH-02 | 0.66 |
| EV34 | 0.57 |
| ST-02 | 0.50 |

**Limit orders that don't fill** (L-04 fills about 80 to 85%) hold capital until the auction is over. Count each at 80% of its dollars when the room is shared out; together the filled ones then
stay near the backtest.

**Sizing in the backtest** (`Rules(risk=True)` in `r3_book.py`): $25,000 x 2% / `sigma`, the stock's daily volatility known the day before, never under $5,000 or over
$25,000. Open stock positions at most $1M: when the orders of one minute ask for more than is left, all shrink by the same factor. At most $50,000 per stock and
side, half size for each EV110 exit, LL21 skipped where LL25 has the same stock and side. Opening orders are at most 5% of
the auction and others at most 10% of the minutes they trade in. The auction's volume is unknown beforehand, so live code
needs an estimate: the 20-session median (`open_vol20`).

**Load:** at $1M the 15 trades make 82 trades in 76 stocks a session on 2024-2026 (median 55, busy day 237, most 388), use about 9 hedge ETFs, and turn over 138% of the capital a day. The first nine-trade book on 2012-2021: 24 trades a session on average, median 18, 63 on a busy day (95th percentile), 122 at most. At the
opening auction alone: median 14, busy day 49, most 95.
**With all 15 trades and the limit orders that don't fill, on 2024-2026:** 52 opening orders on a median day, 181 on a busy one, 347 at most; closing auction: exits 49, 181 and 263, entries 3, 52 and 102.

## 4. The day (New York time)

| Time | What happens |
|---|---|
| Evening and night | Collect filings and news; update daily prices, volatilities, betas, ranks, peers, positions |
| 04:00-09:24 | Pre-market prices for the universe and the ETFs |
| **09:25** | Decide all opening trades, using prices up to 09:24 |
| **before 09:28** | Opening-auction orders at Alpaca; later ones are rejected. The tightest deadline of the day |
| 09:30 on | Opening prints arrive, some NYSE names minutes late; ETF hedges go out |
| 09:35-15:30, every minute | New filings and news: EV110, later EV34; fallers and risers for SH-02 and LD-12 |
| about 15:40 | Decide LW-01 and FI-13; send closing-auction entries and exits. Alpaca rejects them after 15:50; whatever is left goes to the market before 16:00 |
| After 16:00 | Reconcile with Alpaca; store orders, fills, signals and inputs |

Alpaca's cut-offs are the same for all stocks: 09:28 for the opening auction, 15:50 for the closing one. An auction order sent
after 19:00 is queued for the next day. The research code skips 13:00 closes; do the same at first.

A **one-minute loop** covers all of this. Tick-by-tick speed is not needed.

## 5. What is missing for live use

The research runs on files built after the fact. No part of the project streams data today.

| Input | Today | Needed live |
|---|---|---|
| Prices, minute bars | Massive files and REST; the plan is "Stocks Advanced" | **Works on the owner's key** (tested 2026-12-22): `wss://socket.massive.com/stocks` accepts trades and minute bars for all stocks (one trade seen, 0.2 s old), and REST gives real-time trades and quotes |
| News, ratings, guidance | Benzinga through Massive, downloaded in batches, last on 2026-12-10 | Poll `/benzinga/v2/news` every minute (works, same-day articles); measure how late they arrive. Ratings and guidance are read from headlines, as in the research: the plan refuses the separate ratings and guidance endpoints (403) |
| Insider purchases | **The SEC's quarterly data sets**, last filing 2026-09-30 New York time | Poll EDGAR's feed of new Form 4s and parse the XML. New code; `veyra.sec.insider` cannot do this |
| Results times | Benzinga calendar, or the 8-K item 2.02 time | The same two sources, live |
| **Peers (LL25, LL21)** | TNIC-3 links, **last data year 2023**, dropped after 550 days, so expired | No newer release exists (the site's file is from November 2024, checked 2026-12-22). The owner first left these two trades out (2026-12-22); **since 2026-12-23 they may come back with our own list, see the update at the top** |
| Daily norms | Built up to 2023 and sealed there on purpose | A separate live builder for volatility, beta, volume, rank, sector, market value |
| Tickers | Veyra's `security_id`, Massive tickers | A map to Alpaca symbols; watch share classes, renames, new listings |
| Borrow | Assumed | `shortable` and `borrow_status` from Alpaca's asset endpoint before each short |

**Two places where the backtest knew more than we will:**

- It drops articles revised more than 30 minutes after publication. At decision time nobody can know that. Trade them live,
  and mark them later.
- Expected surprises and some release times are stored only in their latest version.

**Signals from Massive, orders through Alpaca.** Alpaca's free data covers only the IEX exchange and 30 streamed symbols, and
paper-only accounts get nothing more. Its full feed costs $99 a month and should not be needed.

## 6. Alpaca

From Alpaca's own documentation and fee schedule, read on 2026-12-22. "(?)" marks what they do not settle.

**Settled on 2026-12-23: auction orders are not part of the commission-free plan** (`AUDIT.md`, section 2). What follows is the state of the day before.

**Clear up first: are auction orders open to this account?** 74% of the book's dollars enter in the opening auction. Alpaca
documents market-on-open and market-on-close orders in full, but its table of order types marks both with an asterisk: "Please
contact the sales team for any TIF marked with a*". The API reference has no such note. So:
- send one of each on paper on day one;
- have the owner ask Alpaca support whether a normal live account can use them, for short sales too, and at what cost. A paper
  fill does not prove that live orders will be accepted.

**Account**
- A paper-only account needs just an email address, no money. It starts with $100,000 by default. Check whether a new paper
  account can start with $1,000,000 (?); otherwise scale orders down, for example to $2,500 a trade.
- Live accounts are margin accounts. Shorting and margin need at least $2,000. The old $25,000 day-trading minimum is gone.

**Connection**
- Plain HTTPS: nothing has to run on the PC apart from our program. The official Python package is `alpaca-py`.
- Paper `https://paper-api.alpaca.markets`, live `https://api.alpaca.markets`, each with its own keys.
- Order updates arrive on the `trade_updates` stream (`wss://paper-api.alpaca.markets/stream`).
- 200 requests a minute per account, says a support page from 2022 (?). A busy opening needs up to 95 orders in three minutes,
  so spend few requests on anything else then.

**Orders**
- Opening auction: type `market`, `time_in_force="opg"`. Closing auction: `"cls"`. Whole shares only. Whatever the auction does
  not fill is cancelled, so check every fill.
- `client_order_id` (up to 128 characters) is ours to set: use the id of the decision. After a timeout, look the order up by that
  id; do not send it again.
- **Opposite orders in the same symbol are rejected** while one is open (403, wash-trade protection), on paper too. Two trades that
  need the same ETF in opposite directions must be netted into one order. The same goes for stocks.
- Alpaca holds one net position per symbol. Which trade owns which shares is for our own books to track.

**Shorting**
- More than 5,000 stocks are easy to borrow, with no borrow fee.
- Hard-to-borrow stocks need a paid locate, in lots of 100 shares, through an endpoint that paper accounts lack. Skip and log
  those shorts for now, and count them: the owner needs to know how many are lost.
- After a stock falls 10% on the day, SEC Rule 201 restricts shorts until the end of the next day. The research drops such trades;
  do the same. The documentation does not say how Alpaca handles them.

**What the paper simulator does**
- It fills against the current best quote, ignores order size and gives a random partial fill 10% of the time.
- It leaves out market impact, regulatory fees, dividends and borrow fees.
- How it fills auction orders is not documented. Forum users say like ordinary market orders just after the open. **The owner is fine
  with inaccurate fills.** If auction orders are refused, log them (until 2026-12-31 the rest was bought at the market; now a limit, see DESIGN.md), so that the
  rest of the day (hedge, exit, reconciliation) still gets exercised.

**Costs, for later**
- No commission on normal stock and ETF orders. The SEC fee is 0.2 bp on sales, and the audit-trail fee is negligible. The
  backtest assumes 0.4 bp a round trip, so it covers both.
- **The fee schedule reserves the right to charge flow it judges "non-retail".** An automated book might qualify, so the owner
  should ask. The Elite Smart Router costs $0.004 a share, for every order of the account, and is the only plan with auction orders.
- Ordinary market orders may fill slightly worse than at a broker that charges. This matters less for auctions, where everyone
  gets one price.

**Backup: IBKR, on its tiered plan.** Its API also supports auction orders. Average profit per trade after all costs, in bp, for the
nine-trade book on 2012-2021:

| Order size | Alpaca | IBKR tiered | IBKR fixed |
|---|---|---|---|
| $25,000 | 21.2 | 17.8 | 17.6 |
| $5,000 | 22.6 | 18.4 | 17.0 |
| $2,500 | 22.8 | 17.8 | 13.8 |

**The Alpaca column assumes free auction orders, which is wrong.** Current figures are in `AUDIT.md`, section 2. The table also leaves out commission on the ETF hedges, and the tiered column assumes exchange fees of $0.0015 a share. Expect less live.

## 7. Suggested order of work

1. **Connect.** Paper keys working, account values read, one share of SPY bought and sold.
2. **Order types.** Send a market-on-open, a market-on-close, a short and a cancellation, and write down what each does.
3. **First trades: EV111 and EV110.** They need only free SEC data plus prices, are long only, and exercise both hard cases:
   the opening-auction deadline and an event in any minute.
4. **Shadow mode.** Run a full session with orders switched off and check every decision by hand.
5. **Paper orders on**, for these two.
6. **Add the news trade** EV39. It needs the news feed and brings in shorts.
7. **LL25 and LL21**, with our own peer list (owner's decision of 2026-12-23).
8. **L-04**, then the other new trades of section 3, the ones with few trades last (FI-13, EV129).

Pipe-cleaning does not need all of them; steps 1-5 already test most of the machine.

**The calendar around the start:** 24 December closes at 13:00 (skipped by the rules), 25 December and 1 January are holidays.

**Prove the signals match.** The engine's trades are stored in `data/research/intraday/r3/book/<trade>__ex.parquet` (2012-2021; leave the
`__cf` files alone). They were computed again on the repaired data on 2026-12-22, evening, so every date can be compared, 28 March to 22 July 2016
included (LL25, LL21, EV111 and EV110 have exactly the same trades as before). Keep decision code separate from data loading. Feed it some past days from 2012-2021 and
compare stock, side and minute with the research engine's trades. Every difference needs an explanation. This matters
more than anything paper fills can show.

## 8. Safety, from the first line

- **Paper only.** Allow only the paper address, and keep live keys out of `.env` for now. Going live must need a deliberate
  change by the owner.
- **Hard limits outside the strategy code:** dollars per order, per stock and in total, orders per minute, loss per day.
- **A kill switch** that cancels all orders and, if told to, closes all positions.
- **No duplicates:** give each decision a fixed id and check open orders and positions before sending, above all after a restart.
- **Restart safely:** rebuild the state from Alpaca plus our own trade log, not from memory. Multi-day positions must survive restarts.
- **Stale data means no trade.** If prices or news are late, skip and alert.
- **Clock:** on 2026-12-22, just after a restart, Windows had not synchronised the PC's clock yet (it was right to about a second). Check
  the offset at every start and refuse to trade when it is off by more than two seconds. Use the `America/New_York` time zone throughout, never local time. The PC must not
  sleep or install updates during the session.
- **Log everything:** inputs seen, decision, order, fill, and the time of each.

## 9. Rules of this repository

- **Secrets** live in `.env` (gitignored). Never print or commit them. The owner adds the Alpaca keys there. Keep
  account numbers out of commits: another agent reads this repository on GitHub.
- **2024-2026 is sealed for research.** The live system needs recent prices for its volatilities, betas, volumes and
  ranks. **The owner approved reading them for these calculations only** (2026-12-22, logged in
  `docs/alpha_research/holdout_log.md`). **Never replay the rules over 2024-2026.** The research track did that once on the owner's order
  (2026-12-23, logged); it is no task of the live system. Do not set `VEYRA_HOLDOUT`, and do not change `config.SEALED_END`.
- **Do not re-run or re-tune anything on 2022-2023.**
- **Do not edit** `src/veyra/research/` or the version constants there. Import from it, or copy what you need. Put
  `alpaca-py` in its own dependency group.
- **Other agents work in this folder at the same time.** Commit only your own files by name, never `git add -A`, and never stop
  Python processes you did not start. Keep about 2 GB of memory free.
- Run Python with `uv run --no-sync`. `data/` is gitignored and large; write yours to a folder of its own, such as `data/live/`.
- **Licences:** Benzinga text is for the owner's own use, so never put headlines in code, logs or reports. Massive's terms forbid
  training machine-learning models on its data without permission; the owner is asking. These rules use none.
- **SEC:** at most 8 requests a second, with the `SEC_USER_AGENT` from `.env`. That contact address is for the SEC only.

## 10. Questions for the owner

1. **Which way into the auctions:** Elite Smart Router, or a test with tiny live orders whether ordinary orders before 09:28 get the opening price? The questions for Alpaca are in `AUDIT.md`, section 2.
2. ~~How much money is planned for live trading?~~ **Answered 2026-12-23: about $100,000 at first, more if it does well.** That is a tenth of the backtest's book: scale every dollar figure of section 3 by 0.1
   ($500 to $2,500 a trade, average about $850). Check what whole shares do to such orders, above all in auctions, for shorts and for expensive stocks.
3. Will this PC stay on from 04:00 to 16:30 New York time, or should it run elsewhere?

**Decided on 2026-12-22:** 2024-2026 prices may be read for the daily norms only, never to replay the rules. LL25 and LL21
were left out that day and may come back since 2026-12-23.

**Before real money**, not now: a small live test of opening auctions (74% of the book's dollars enter there, and paper cannot
show our effect on the price), how many shorts are hard to borrow, and Alpaca's answers to question 1.

## Sources for section 6

- [Order types and time in force](https://docs.alpaca.markets/us/docs/orders-at-alpaca), with the asterisk note;
  [order API reference](https://docs.alpaca.markets/us/reference/postorder);
  [wash-trade protection](https://docs.alpaca.markets/us/docs/user-protection)
- [Paper trading](https://docs.alpaca.markets/us/docs/paper-trading);
  [forum on paper auction fills](https://forum.alpaca.markets/t/accurate-opg-and-cls-prices-for-paper-trading/3762)
- [Margin and short selling](https://docs.alpaca.markets/us/docs/margin-and-short-selling);
  [hard-to-borrow locates](https://alpaca.markets/blog/htb-trading-api-locates/);
  [intraday margin rule](https://docs.alpaca.markets/us/docs/the-intraday-margin-rule)
- [Fee schedule](https://files.alpaca.markets/disclosures/library/BrokFeeSched.pdf), revised 2026-12-11;
  [account plans](https://docs.alpaca.markets/us/docs/account-plans)
- [Market data plans](https://docs.alpaca.markets/us/docs/about-market-data-api);
  [order stream](https://docs.alpaca.markets/us/docs/websocket-streaming);
  [Python package](https://docs.alpaca.markets/us/docs/sdks-and-tools);
  [request limit](https://alpaca.markets/support/usage-limit-api-calls)
- IBKR: [market-on-open](https://www.interactivebrokers.com/docs/web-api/order-types/market-on-open),
  [commissions](https://interactivebrokers.com/en/pricing/commissions-home.php). Its site refuses automated reading; this comes from
  search summaries.
