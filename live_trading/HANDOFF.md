# Handoff: paper trading Veyra's intraday trades on Interactive Brokers

*Written 2026-12-22 by the research agent, for the agent that builds paper trading.*

> **If you are a research agent looking for or testing trade ideas, stop here and do not read on.** This file names
> trades by their 2022-2023 results, which idea work must not see.

## 1. The job

Build what takes Veyra's intraday rules from live data to orders in an Interactive Brokers (IBKR) paper account.

**The owner's goal is a pipe-clean, not a test of the edge.** Paper trading will run for a week or two. It succeeds when:

- the accounts, permissions and data feeds work;
- the right signal is produced at the right minute;
- the right orders go out, fill or fail visibly, and are closed on time;
- positions, cash and logs agree at the end of the day.

Paper profit does not matter, and nor do unrealistic fills. If this works, the owner wants to consider real money soon
after, so build it so that the same code can run live later.

**Division of work**

- **The owner** opens the accounts, accepts agreements, buys data, and types every login and password.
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
book with a backtested 21.3% a year after modelled costs on $1M. Expect less live: they were kept because they worked.
2024-2026 has not been looked at for these trades.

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
| EV122 | Rating change before the open, price agrees, no results, ranks 1001-2000 | both | opening auction | close | sector ETF | `f142` |
| EV39 | Guidance story overnight without results, gap at least 1 normal night | with the gap | opening auction | next close | sector ETF | `f124` |
| LL25 | Company reported last evening and moved at least 2 daily volatilities: its closest smaller peers | with the reporter | opening auction | close | sector ETF | `f67` |
| LL21 | One of the 300 largest names moved at least 4% after hours: its closest peers | with the mover | opening auction | close | sector ETF | `f67` |
| LL58 | Gap over 2.5 daily volatilities, no news, opening auction at least 1.5 times normal, ranks 1-1000 | against the gap | 09:35 | 10:30 | sector ETF | `f02` |
| EV12 | News since 20:00 that the pre-market barely traded, gap at least 1.5 normal nights, first 15 minutes agree | with the gap | 09:45 | close | SPY | `f103` |

These eight rows are the nine-trade book (EV110 counts twice, once per exit). Two more held in a second check and are
**not** in the book; adding them is the owner's decision:

| Trade | Trigger | Side | Enter | Exit | Hedge | Code |
|---|---|---|---|---|---|---|
| EV34 | Dividend raised by 10% or more, first dividend, or cut | with the news | 09:30, or 5 minutes after the news | close, 3 sessions later | sector ETF | `f114` |
| EV129 | First coverage at hold or sell, at most 3 brokers on the stock | short | opening auction | close, 3 sessions later | sector ETF | `f144` |

The exact variants are `PLAN` and `PLAN_2` in `r3_confirm.py`. Both lists also hold trades that failed; use only the ones
above. Do not run that module: its one look at 2022-2023 is used up.

**Hedge:** equal dollars the other way, in one ETF order per entry time for the net amount.

**Sizing in the backtest** (`r3_book.py`): $25,000 a trade, open stock positions at most $1M, at most $50,000 per stock and
side, half size for each EV110 exit, LL21 skipped where LL25 has the same stock and side. Opening orders are at most 5% of
the auction and others at most 10% of the minutes they trade in. The auction's volume is unknown beforehand, so live code
needs an estimate: the 20-session median (`open_vol20`).

**Load on 2012-2021:** 24 trades a session on average, median 18, 63 on a busy day (95th percentile), 122 at most. At the
opening auction alone: median 14, busy day 49, most 95.

## 4. The day (New York time)

| Time | What happens |
|---|---|
| Evening and night | Collect filings and news; update daily prices, volatilities, betas, ranks, peers, positions |
| 04:00-09:24 | Pre-market prices for the universe and the ETFs |
| **09:25** | Decide all opening trades, using prices up to 09:24 |
| **before 09:28** | Opening-auction orders accepted by the exchange. This is the tightest deadline of the day |
| 09:30 on | Opening prints arrive, some NYSE names minutes late; ETF hedges go out |
| 09:35, 09:45 | LL58, then EV12 |
| 09:35-15:30, every minute | New filings and news: EV110 (and EV34 if added) |
| 10:30 | LL58 exits |
| about 15:40 | Send closing-auction exits; after the cut-off, sell in the market before 16:00 |
| After 16:00 | Reconcile with IBKR; store orders, fills, signals and inputs |

Cut-offs: NYSE closing-auction orders 15:50, Nasdaq 15:55; Nasdaq opening-auction orders 09:28. The NYSE opening cut-off and
any earlier cut-off of IBKR's own still have to be confirmed. The research code skips 13:00 closes; do the same at first.

A **one-minute loop** covers all of this. Tick-by-tick speed is not needed.

## 5. What is missing for live use

The research runs on files built after the fact. No part of the project streams data today.

| Input | Today | Needed live |
|---|---|---|
| Prices, minute bars | Massive files and REST; the plan is "Stocks Advanced" | Massive's live feed. Third-party pages say this plan includes real-time WebSocket data; check it on the owner's account |
| News, ratings, guidance | Benzinga through Massive, downloaded in batches, last on 2026-12-10 | Poll the news endpoint every minute; measure how late articles arrive |
| Insider purchases | **The SEC's quarterly data sets**, last filing 2026-09-30 New York time | Poll EDGAR's feed of new Form 4s and parse the XML. New code; `veyra.sec.insider` cannot do this |
| Results times | Benzinga calendar, or the 8-K item 2.02 time | The same two sources, live |
| **Peers (LL25, LL21)** | TNIC-3 links, **last data year 2023**, dropped after 550 days, so expired | A newer TNIC release if one exists, or another peer list. A different list is a different rule: ask the owner |
| Daily norms | Built up to 2023 and sealed there on purpose | A separate live builder for volatility, beta, volume, rank, sector, market value |
| Tickers | Veyra's `security_id`, Massive tickers | A map to IBKR contracts; watch share classes, renames, new listings |
| Borrow | Assumed | IBKR's shortable-shares data before each short |

**Two places where the backtest knew more than we will:**

- It drops articles revised more than 30 minutes after publication. At decision time nobody can know that. Trade them live,
  and mark them later.
- Expected surprises and some release times are stored only in their latest version.

**Signals from Massive, orders through IBKR.** IBKR allows 100 live data lines by default, far fewer than 2,000 stocks.

## 6. Interactive Brokers

I could not open IBKR's own pages: they refuse automated reading. The points below come from search summaries of them.
**Have the owner confirm the ones marked (?) in a browser or with IBKR support.**

**Account**
- A paper account needs an approved and funded normal account first. It has its own login, is ready within about 24 hours and
  starts with $1,000,000 of play money, which can be reset to another amount.
- The normal account should be a margin account, or shorting is not possible (?). Set permissions for US stocks.
- FINRA replaced the $25,000 day-trading minimum from 2026-06-04, with a transition until 2027-10-20. What IBKR
  applies today is open (?).

**Connection**
- Run IB Gateway (or Trader Workstation) on this PC and connect through the TWS API. `ib_async` is the maintained Python
  library that followed `ib_insync`; IBKR itself supports only its own `ibapi`.
- Usual ports, from memory (?): paper 7497 (TWS) and 4002 (Gateway); live 7496 and 4001.
- Limits: about 50 requests a second by default; 60 historical-data requests in 10 minutes.
- The Gateway restarts daily and has an auto-restart setting. How often a person must log in again is open (?).

**Market data**
- Live data through the API needs a paid subscription. The paper account can share the normal account's subscriptions, on the
  same computer, and gets none while that user is logged in to Client Portal.
- Since signals come from Massive, IBKR quotes are only a check. Try delayed data first.

**Orders**
- Opening auction: market order with time in force `OPG`. Closing auction: order type `MOC` (?).
- **Paper accounts may not fill auction orders.** IBKR lists an "Auction" order type as unsupported in paper; whether that
  includes market-on-open is unclear, and forum users report some of these orders unfilled. **The owner is fine with this.**
  Test it on day one. If they fail, still send and log them, then buy with a market order just after 09:30 so that the rest of
  the day (hedge, exit, reconciliation) gets exercised.
- Shorting: generic tick 236 gives a shortable flag and share count. After a stock falls 10% on the day, SEC Rule 201 restricts
  shorts until the end of the next day; the research drops such trades.

**Commissions, for later.** The backtest assumes 0.2 bp a side. IBKR charges per share: $0.005 (at least $1 an order) fixed, or
at most $0.0035 plus exchange fees tiered (its minimum of $0.35 is unconfirmed). At the prices this book traded in 2012-2021,
that is roughly:

| Order size | Fixed, round trip | Tiered, round trip, before exchange fees |
|---|---|---|
| $25,000 | 4.0 bp | 2.7 bp |
| $5,000 | 6.0 bp | 3.3 bp |
| $2,500 | 9.4 bp | 4.1 bp |

That is the stock side only, against 0.4 bp in the backtest and an average profit of 23 bp a trade after modelled costs. It
does not matter for paper trading, but tell the owner before real money.

## 7. Suggested order of work

1. **Connect.** Gateway running, account values read, one share of SPY bought and sold on paper.
2. **Order types.** Send a market-on-open, a market-on-close, a short and a cancellation, and write down what each does.
3. **First trades: EV111 and EV110.** They need only free SEC data plus prices, are long only, and exercise both hard cases:
   the opening-auction deadline and an event in any minute.
4. **Shadow mode.** Run a full session with orders switched off and check every decision by hand.
5. **Paper orders on**, for these two.
6. **Add the news trades:** EV122, EV39, EV12, LL58. They share one feed and bring in shorts.
7. **LL25 and LL21** once the peer list is settled.

Pipe-cleaning does not need all of them; steps 1-5 already test most of the machine.

**Prove the signals match.** Keep decision code separate from data loading. Feed it some past days from 2012-2021 and
compare stock, side and minute with the research engine's trades. Every difference needs an explanation. This matters
more than anything paper fills can show.

## 8. Safety, from the first line

- **Paper only.** Refuse to start unless the port and the account number are the paper ones (paper accounts usually start with
  "DU") (?). Going live must need a deliberate change by the owner.
- **Hard limits outside the strategy code:** dollars per order, per stock and in total, orders per minute, loss per day.
- **A kill switch** that cancels all orders and, if told to, closes all positions.
- **No duplicates:** give each decision a fixed id and check open orders and positions before sending, above all after a restart.
- **Restart safely:** rebuild the state from IBKR, not from memory. Multi-day positions must survive restarts.
- **Stale data means no trade.** If prices or news are late, skip and alert.
- **Clock:** sync the PC's clock, and use the `America/New_York` time zone throughout, never local time. The PC must not
  sleep or install updates during the session.
- **Log everything:** inputs seen, decision, order, fill, and the time of each.

## 9. Rules of this repository

- **Secrets** live in `.env` (gitignored). Never print or commit them. IBKR passwords go nowhere in the project; the owner types
  them into Gateway. Keep account numbers out of commits: another agent reads this repository on GitHub.
- **2024-2026 is sealed for research.** The live system needs recent prices for its volatilities and betas. Get the
  owner's OK for that and log it in `docs/alpha_research/holdout_log.md`. **Never replay the rules over 2024-2026**: it would
  spend the last clean test. Do not set `VEYRA_HOLDOUT`, and do not change `config.SEALED_END`.
- **Do not re-run or re-tune anything on 2022-2023.**
- **Do not edit** `src/veyra/research/` or the version constants there. Import from it, or copy what you need. Put IBKR
  packages in their own dependency group.
- **Other agents work in this folder at the same time.** Commit only your own files by name, never `git add -A`, and never stop
  Python processes you did not start. Keep about 2 GB of memory free.
- Run Python with `uv run --no-sync`. `data/` is gitignored and large; write yours to a folder of its own, such as `data/live/`.
- **Licences:** Benzinga text is for the owner's own use, so never put headlines in code, logs or reports. Massive's terms forbid
  training machine-learning models on its data without permission; the owner is asking. These rules use none.
- **SEC:** at most 8 requests a second, with the `SEC_USER_AGENT` from `.env`. That contact address is for the SEC only.

## 10. Questions for the owner

1. Is there an approved and funded IBKR account, and is it a margin account?
2. How much money is planned for live trading? It sets the order size, and commissions hit small orders hardest.
3. Is reading 2024-2026 prices for live volatilities and betas approved?
4. Does the Massive plan include real-time prices and news?
5. Will this PC stay on from 04:00 to 16:30 New York time, or should it run elsewhere?

**Before real money**, not now: a small live test of opening auctions (74% of the book's dollars enter there, and paper cannot
show our effect on the price), borrow costs for the shorts, and the commissions above.

## Sources for section 6

- Paper account: [limitations](https://www.interactivebrokers.com/support/faq/content/35807733),
  [opening one](https://www.interactivebrokers.com/support/faq/content/37128282),
  [market data](https://www.interactivebrokers.com/support/faq/content/market-data-considerations-paper-trading-1136176599)
- API: [pacing](https://www.interactivebrokers.com/docs/tws-api/doc/pacing-limitations),
  [market data limits](https://www.interactivebrokers.com/docs/tws-api/doc/md/market-data-limitations),
  [tick types](https://interactivebrokers.github.io/tws-api/tick_types.html), [ib_async](https://github.com/ib-api-reloaded/ib_async)
- Auction orders: [IBKR market-on-open](https://interactivebrokers.com/en/trading/orders/moo.php?ib_entity=llc),
  [forum reports on paper](https://www.elitetrader.com/et/threads/opg-and-market-orders.298903/page-2),
  [NYSE](https://www.nyse.com/trade/auctions),
  [Nasdaq close](https://www.nasdaqtrader.com/content/productsservices/trading/crosses/openclose_faqs.pdf),
  [Nasdaq open, via a broker](https://lightspeed.com/support/lightspeed-trader-on-close-and-on-open-guide)
- [Commissions](https://interactivebrokers.com/en/pricing/commissions-home.php);
  [FINRA notice 26-10](https://www.finra.org/rules-guidance/notices/26-10) on day-trading rules
