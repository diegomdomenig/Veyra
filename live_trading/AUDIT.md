# Audit of the live trading system, 2026-12-23

*By the research agent, on the owner's order, with eight auditors reading the code, the logs of today's shadow session and Alpaca's own pages.
For whoever builds the next version. Nothing in `veyra_live/` was changed and nothing was sent to Alpaca.*

> **If you are a research agent looking for or testing trade ideas, stop here.** This file holds results of 2022-2026.

Line numbers are those of commit 57df85c8. **[code]**: confirmed by reading the code. **[run]**: an auditor made it happen on a copy with a
simulated broker or feed. **[reasoned]**: neither. The scripts are in `data/audit_live_2026-12-23/` (not in git).

## 0. Second round, 23 December, evening

*Sections 1 to 7 are the first audit, of a version that no longer exists. They stay for their reasons and measurements.*

Ten auditors read commit `3ae53a54`, each one area, without changing anything. None found a way to a double order or to a position that stays for good. What they
found is fixed, with a test each, unless it stands in the list below. The worst ones, all rare: trades that need the closing auction lost when they had to go
through zero; a hedge left at zero overnight; `kill` ending before the opening auction did; opening orders for EV110 refused in stocks above about $900; builds
that failed in the morning and were not tried again.

**Third round, the same evening.** Ten auditors read the whole repository, research included. In this program they found, and it is fixed with a test each:
taking over stray ETF shares could undo a stock split entered in the same look, which would have left most of the position without hedge or exit; a stray share
after 15:35 cost a new trade its hedge for the night; one failing part of a round could take the others with it. New: `tests/test_random.py`, random trades with
crashes, refusals and lost answers.

**Corrected the same evening, with the owner's OK:** the weights (LW-01's hedge had been booked on the wrong day, UD-03 lacked targets) and the list of
companies with the same owners (`edges_own13f.parquet`, company sizes after 2023 were estimates). Both are in force from the session of 24 December.

**Open, before real money**

| What | Why it can wait |
|---|---|
| Buying power: orders already at the broker are counted twice for trades after the bell (`Engine._power`) | The paper account has 20 times what is needed |
| An exit that enlarges the broker's position, because another trade is short the same stock, is refused by the loss limit of a day (`Guard._check`) | Needs both on a day with a 2% loss |
| Auction orders need Alpaca's paid plan, or the free way of section 2 | The owner decides |
| Nothing closes positions if this PC dies: a small second machine | The owner decides |
| Threads that send orders wait while another one looks at the broker (`Guard.check`) | Measured: 220 orders arrive in time |

**Open, by date**

| By | What |
|---|---|
| 31 December to 3 January | Bring research's data to 31 December, solve, then `weights`: it says "from 2027-01-01" if they will count. An old file stays in force otherwise |
| 14 January | December's list of peers (10-K texts); the present one ends 15 January. Patents 14 January, texts of news 25 January |
| Late January | `facts_store.new_reports` reads all lists again every minute: too slow in the weeks of the annual reports |
| 2 March | Owners of funds |

**Open, no date**

- Splitting: the desired orders (`Engine._wants`) and the hedge's goal as pure functions, then sizing out of `enter`, then "our book against the broker". `norms.py` into reader and
  build; `edgar.py` into the client and Form 4. After the first weeks on paper, since the order of the steps matters.
- A restart in the session forgets which peer trades were given already; the journal knows (`Strategy._given`).
- `new ticker today`: a name whose new ticker has no bar yet should not be traded that day.
- A split while two trades hold one stock both ways is shared out wrongly between them (`Journal.split`); the sum is right.
- A closing decision after 15:43 is not opened if an exit of the same stock is in the auction already. It is told. Whether exits should wait is a question of money.
- News after a long weekend: a list of 8-Ks with a gap at its start stops the news trades of that day.
- Purchases under a 10b5-1 plan are treated like any other, as in the tested rule. The 5% cap on the auction's volume is per stock here and per trade in the backtest.
- The table of the shared universe has to be made again within about 11 months.
- Guards that no test covers: the age of the broker's picture, more than five differing names, buying power less what is still to be bought (`engine.py`); doubtful
  current prices, the age of a call (`strategy.py`); links and tables taken up during the session (`run.py`); at least two time servers (`timing.py`); `evening.py`.
- `_Quiet` (`decide_market.py`) asks for the last minute that has a price, not for the last one that is whole. The `decide_*` modules share helpers in copies.
- `facts_pinned`: one header page that does not come stops UD-03 for the day.
- The thread that reads releases and reports may be taken for hanging while it is only busy: before late January.
- `replay.py` compares fewer fields than `replay_events.py`; both should run after every change of research's data.
- Research's peers for "same funds" after 2023 rest on estimated company sizes, and `build_links.py` reads them. Rebuild with the next data round.
- Good Friday 2027: EDGAR is closed too; look at what its pages say on 24 December 2026.
- What a rehearsal cannot show stands at the top of `rehearse.py`. Before the evening of 23 December "all checks passed" did not notice a rule that crashed.

## 1. Verdict

- What exists is careful work: decisions are journalled before orders go out, restarts, lost answers, late fills, splits, halts and early closes are
  handled, and all existing tests pass. The rules pick the same trades as research on all of 2012-2021 (16,515 trades, no unexplained difference).
- It is not ready for real money. Several failures are silent, and exits can be blocked by one failing request.
- It trades 4 of the 15 trades (EV111, EV110 twice, EV39), about a tenth of the 2024-2026 profit. L-04 alone is about two thirds, and needs order types
  the program doesn't have.
- **Alpaca's commission-free plan does not include auction orders** (section 2). This is a decision for the owner before anything goes live.

## 2. Auction orders cost money at Alpaca

- The [plan page](https://alpaca.markets/elite) lists market- and limit-on-open and -on-close as "not included" in the commission-free plan. Staff
  [say the same](https://forum.alpaca.markets/t/18680): they need Elite Smart Router, and it then applies to **all** orders of the account.
- Elite: $30,000 minimum net deposit, $0.0040 a share all-in, or $0.0025 a share (less with volume) plus exchange fees. 1,000 requests a minute, not 200.
  No minimum per order found, but not confirmed either.
- Paper accepts auction orders all the same, so paper proves nothing here. It fills them at the quote after the open.

What it does to the strategy (backtest, net a year / net Sharpe, half-way weights, stock and hedge legs charged; before the corrections of
that evening, which take 0.9, 1.4 and 1.2 points a year off the first row; the other rows were not computed again):

| | 2012-2021 | 2022-2023 | 2024-2026 |
|---|---|---|---|
| No commission, as in the book | 28.4% / 6.10 | 36.5% / 7.12 | 24.2% / 4.62 |
| Elite, $0.004 a share | 21.9% / 4.74 | 31.7% / 6.21 | 19.5% / 3.72 |
| The same, and each L-04 order takes 80% of its dollars whether it fills or not | 22.4% / 4.82 | 32.1% / 6.27 | 19.8% / 3.82 |
| IBKR tiered, $0.35 minimum an order, at $100,000 | 14.0% / 3.02 | 22.9% / 4.52 | 8.5% / 1.63 |

The IBKR row charges its minimum per trade, leaves out exchange fees, and is only rough. At $100,000 the minimum rules IBKR out; at $1M it is about as dear as Elite.

**A possible free way in.** The [order page](https://docs.alpaca.markets/us/docs/orders-at-alpaca) says that ordinary market and limit orders are "protected on the primary exchange opening print",
and that market orders received before 09:28 get Nasdaq's official opening price. It names no other exchange, and does not say what happens to
limit orders. Unlike an auction order, such an order stays alive after the open, so what did not fill must be cancelled at once. Only tiny live orders can settle this.
The pages say nothing alike for the close; exits would then go to the market shortly before 16:00.

**Questions for Alpaca** (only the owner can ask): Does an ordinary day order before 09:28 get the opening price on NYSE and Arca too, for shorts and for limit orders?
Is there a minimum commission per order under Elite, and which auction fees are passed on? What is the last moment to cancel an opening order? What is the cut-off
for closing orders on a 13:00 close? Would some 300 small orders in three minutes count as "non-retail"?

## 3. Fix before the next paper week

These can lose money or trades today.

| # | What is wrong | Where | Fix |
|---|---|---|---|
| 1 | **Exits need `/v2/account` to answer.** If only that request fails, nothing is sold; in the run stock and hedge were still held after the close [code, run] | `guard.py:58` | An order that reduces a position uses the last known picture |
| 2 | **A dead or hanging filings feed is silent all session**: `day()` returns before it asks about the feed when there is no decision [code, run] | `engine.py:538`, `__main__.py:102` | The main loop checks the age of every feed each round, alerts and replaces the thread. A total time limit per request |
| 3 | **A partial earnings answer makes wrong trades.** What is missing from one answer is deleted, so EV39 trades a company that did report [code, run] | `news.py:538` | Delete only after three answers without it; refuse an answer more than 5% smaller |
| 4 | **Old pre-market prices pass as "no gap".** The time of the price is there and dropped. A stock at +10% was bought by a trade with a 3% limit [code, run] | `engine.py:358`, `prices.py:152` | Compare with the live quote; skip or use the quote beyond 2%. Accept only status OK or DELAYED |
| 5 | **A fill reported before its price is never hedged**, without an alert [code, run]; whether Alpaca does that is unknown | `journal.py:211` | Compare the price as well; hedge at the reference price until it is known |
| 6 | **The morning build gives up after three tries**, about 07:08 if they fail fast. No new trades that day [code, run] | `__main__.py:393` | Try every few minutes until 09:20, alert on the first failure, build the evening before as well |
| 7 | **The build runs research's live code and tables**, though `veyra_live` itself is frozen [code] | `norms.py`, `frozen` | Freeze `src/veyra` and the small tables with it, and update them on purpose |
| 8 | **One refused closing order goes to the market 5 seconds later** and gives the auction away [code, run] | `engine.py:778` | Retry the auction until 15:49:30, the market only near 15:55 |
| 9 | **One odd share in any symbol stops all new trades**: a merger, a new ticker, a stray share [code] | `engine.py:299` | Stop that symbol; everything only above a dollar limit |
| 10 | **A frozen SEC list looks healthy**: `newest` is recorded and never checked [run] | `edgar.py:223`, `news.py:311` | Compare with the SEC's list of all forms |
| 11 | EV12, EV122 and LL58 still trade with `--news` [code] | `desk.py`, `engine.py` | Switch them off |
| 12 | An empty or wrong calendar answer ends the day without an alert [code]; a damaged journal means no exits, and there is no backup | `__main__.py:303`, `journal.py` | Check the answer against our own calendar; back the journal up after each session; rebuild from Alpaca |
| 13 | After 60 messages the phone goes silent; "positions differ" was not delivered [run] | `__main__.py:256` | Group messages; critical ones always go out |
| 14 | The SEC list has no retry and a 10 s limit: 38 failures by 11:00 today. No trade was lost | `news.py:347` | A second request after 3 s; one limiter for both SEC feeds; back off after 403 and 429 |

Smaller: an opening order without an answer is not cancelled after 09:40; `HUNG` (300 s) is too long around the open and the close; the second of two trades in one stock and minute is
skipped if both calls carry the same tag; a kill at 09:31 and release at 09:33 buys the opening again; spinoffs are invisible on the day; two securities can share a ticker after a takeover;
names with an unclear split stay tradable; a full disk stops `watch` at the start.

**Status, 23 December, 13:05:** the order core was written anew and all 14 are closed, each with a test:

| # | Now | Tests in `tests/` |
|---|---|---|
| 1 | Exits pass on the last known positions, without the account, prices or norms | `test_engine`, `test_guard_broker` |
| 2, 14 | Every feed runs in its own thread, is watched for its age and replaced when it hangs; each request has a total time limit, a second one goes out when the first is slow; one limiter for all requests to the SEC | `test_feeds`, `test_edgar` |
| 3 | A result is gone only after three answers without it; a calendar that shrank is refused | `test_news` |
| 4 | Each price is compared with the live quote; a doubtful one is not traded on | `test_prices`, `test_market` |
| 5 | A fill without a price is hedged at the reference price | `test_engine` |
| 6 | The norms are built the evening before and tried until 09:20 | `test_supervise` |
| 7 | The build of the norms runs a frozen copy of research's code. The links and event tables still run the working code | `test_freeze` |
| 8 | A refused closing order is tried again until the auction closes, and goes to the market at 15:55 only | `test_engine`, `test_faults` |
| 9 | A strange position stops only its own stock | `test_engine` |
| 10 | Each SEC list is compared with the list of all forms | `test_edgar` |
| 11 | EV12, EV122 and LL58 are gone | |
| 12 | Our own calendar stands beside the broker's; the journal is copied, checked and replaced when damaged | `test_sessions`, `test_backup` |
| 13 | Messages are grouped, critical ones always go out | `test_alerts` |

A second reviewer then attacked the new core and found 21 more faults, mostly rare ones around the close, restarts and a full disk. They
are closed as well, and `test_faults.py` holds a test for each. In random runs with failures and restarts no order went out twice.

## 4. Around the program (the owner's part)

- **Windows may restart the PC between 11:00 and 17:00.** It did on 11 December at 15:03. Active hours should cover the session.
- **Nothing starts `watch` in the morning**, and its process today hangs under an editor window.
- **No phone alerts**: `NTFY_TOPIC` is not set.
- **Nothing protects open positions if the PC, its power or its network dies.** A small second machine that watches a heartbeat and closes what is due, with the same order ids,
  would. It costs a few dollars a month, so it is the owner's choice.

## 5. What the 15 trades need

**Order types and sizes**

- **Limit-on-open** (L-04, UD-03): `broker.py:220` sends only market orders. Three places turn a limit into a market order: a lost order rebuilt without its limit
  (`engine.py:268`), the fallback after the open (`engine.py:502`), and `submit` itself. For a limit order, "unfilled" is a right result.
- **Entries in the closing auction** (LW-01, FI-13): `closing()` cancels every open entry from 15:40 on (`engine.py:770`). Their hedge must go into the same auction.
- **Exits in the opening auction** (LW-01), and trades without a hedge (UD-03): `sorted(etfs)` fails on `None` and takes every other hedge with it (`engine.py:697`).
- **Sizing**: volatility and quarterly weight, see HANDOFF section 3. `enter()` gives every trade the same `unit`.
- **One joint call for 09:25.** Today the insider trades are sized before the news trades and take what they want. The backtest shrinks all orders of a moment alike, and
  the $1M ran out on 56% of its sessions.
- **All limits from one figure, the capital.** At $100,000 today's limits would allow a tenfold error, and a day's loss of 20%.

**Desired minus current, with intents**

The owner wants one desired portfolio at every minute, one current one, and orders for the difference. Hedges already work like that. For stocks a plain difference is wrong: it would
chase limit orders that rightly did not fill, and stocks in a halt. So:

- Each trade writes an *intent*: signed shares, window (opening auction, now, closing auction), limit, deadline, and what to do if unfilled. An expired intent lowers the target.
- Per stock and window: the sum of the intents minus what is on its way is **one** order.
- Opposite intents in one window cross inside our book at the auction's price, as two equal fills. Each trade keeps its own profit. The backtest holds both sides too.
- Through zero takes two steps, because Alpaca refuses it in one.
- A limit order against an opposite market order cannot be netted: the trade with the larger expected profit wins, the other is logged.
- Lots, `share_out`, the journal before sending and the guard stay.

**Speed at the open**

Prices and computing are fast: the whole market in 0.45 s, all rules in milliseconds. Sending is the bottleneck.

- The opening takes 52 names on a median day, 181 on a busy one (95th percentile), 347 at most ($1M, 2024-2026, unfilled orders included).
- Our own guard allows 100 orders a minute, and what waits after 09:27:30 is lost: 90 of 390 in one run, 150 of 250 when the decision came at 09:26:30 [run].
- Paper orders took 0.5-0.7 s at 09:15 and 2-7 s around 10:00. **At 09:25-09:28 nobody has measured it.** Measure it first, with 20-30 one-share orders.
- Raising the limit alone makes it worse, because each "429" costs a lookup. Needed: a sender of its own with a queue sorted by expected profit, about 140 orders a minute plus 40 kept for
  late events, exits first, then hedges, then entries; fills from the `trade_updates` stream.
- `rehearse.py:117` switches the limit off, so rehearsals can't show any of this.

**News until 09:27**

The rules stop at 09:24 today (`model.py:11`, `decide.py:65`, `decide_news.py:182`, `prices.py:149`), and the opening is decided once. The owner wants an article of 09:27 to be in the auction by 09:28.

- Benzinga articles reach us 4 s after publication (median; 90% within 8 s), so an article of 09:27:00 can be an order by about 09:27:07, or 09:27:25 when orders are slow.
- SEC filings need about 35 s, 25 of them at the SEC. One accepted at 09:27 is a coin flip.
- Run the late pass on every new event from 09:25 to 09:27:40, only ever adding orders, and keep part of the capital for it. Do not count on cancelling: the exchanges stop that before 09:28, some perhaps from 09:25.
- In 2022-2023 less than one relevant item a day came between 09:26 and 09:28, and 99% of the triggers were known by 09:25. So the other points come first.
- The backtest knew nothing after 09:24. Mark these trades, so that they can be judged apart.

**Data for the eleven missing trades**

| Step | What | For |
|---|---|---|
| 1 | Daily norms: market value, SIC code, XBI and XOP, 760 calendar days of bars instead of 410, pair betas, correlations | all |
| 2 | Peers from the 10-K texts. **Nobody refreshes them**: the last list is of 30 November and is dropped after 45 days, so from mid-January there are none, without an error. `tenk.build` takes its dates from research's universe, so it cannot make December's list yet | LL25, LL21, L-04 |
| 3 | Limit-on-open orders | L-04, UD-03 |
| 4 | Dividend and coverage fields from headlines | EV34, EV129, L-04 |
| 5 | The other link lists (news, customers, suppliers, owners, correlation) | L-04, needs two kinds of eight |
| 6 | Deal prices | UD-03 |
| 7 | Prices of all names every minute | SH-02, LD-12 |
| 8 | A reader of 8-K texts | LW-01 |
| 9 | Last night's trade file (2.7 GB, about 4 minutes) for retail activity | ST-02 |
| 10 | Quarterly statements | FI-13 |

## 6. Where the backtest flatters

- **Size of the auction.** It caps orders at 5% of the real auction, which nobody knows at 09:25 (`r3.py:454`). Live uses 5% of the usual one, and on event days the real one is two to three times larger.
  At $1M this takes the 15 trades from 28.0% to 24.0% a year on 2012-2021 (volatility sizing). A cap at twice the usual volume brings nearly all of it back. At $100,000 the loss is about 5% of the profit.
- **Unfilled limit orders** take capital live and none in the backtest. Counting each at 80% of its dollars solves it.
- **EV110** may take 20% of its three minutes in the backtest, 10% live.
- **Shorts** are assumed to be borrowable. For EV39 they are the better half: 60 bp against 14 bp a trade. Count what is lost from day one.
- **Buying at the market instead of in the auction** costs much of the edge. EV111 23 bp in the auction, 16 at 09:31, 4 at 09:35; EV39 31, 10 and 4. So paper profit will read too low.

## 7. Order of work

1. Section 3, and a test for each point.
2. Capital-based limits, volatility sizing with the weights, one joint call at 09:25; a test that feeds the same trades to `engine.enter` and `r3_book.sizes` and compares dollars.
3. Measure order speed at 09:25-09:28 on paper. The sender with its queue. Rehearse with the real limit and slow answers.
4. Intents and netting, limit-on-open, closing-auction entries, opening-auction exits.
5. Peers and their monthly job; LL25, LL21, then L-04.
6. The late pass for news.
7. The other trades, in the order of the table above.
8. Before real money: Alpaca's answers, a few days of tiny live orders in both auctions, automatic start, alerts, a second machine.

**For every new trade:** replay 2012-2021 with no unexplained difference, then compare its live inputs with research's tables on about 20 past sessions.
**After every session:** decide again on the day's final data and explain every difference. That must not use the research engine on 2024-2026 without the owner's word.
