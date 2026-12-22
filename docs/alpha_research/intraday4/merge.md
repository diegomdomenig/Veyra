# Round 4 of the intraday research: the ideas, merged

Written 2026-12-22; tested the same day: `summary.md`, `results.md`. Six agents proposed 364 theses (`ideas/*.md`) from the results of round 3 on
2012-2021 (`digest_2012_2021.md`). This file groups them into 45 families. Nothing here is a result,
except where a test is named. Expected figures in the idea files are guesses.

## Rules of the round

- Exploration on 2012-2021 only. Masks, thresholds and weights are chosen on 2012-2017 and judged on
  2018-2021. Where an idea came from the full round-3 table, 2018-2021 is not a clean judge: only
  2022-2023 is, once, with rules fixed beforehand and the owner's approval. 2024-2026 stays sealed.
- 18 trades have used up their look at 2022-2023. A family that contains one of them is reported
  with and without it.
- Every family has a control. A result that its control also shows is not a result.
- About 400 more variants will be tried, so some reach t = 3 by luck. A t near 3 is weak evidence.
- Results are judged on gross; nothing is dropped automatically.

## First result: the dividend days (F206, tested as F186)

Round 3 found that stocks with a high dividend yield fall from open to close on the ex-date and on the
pay date, but never compared them with ordinary days. Done now, on 2012-2021, single dividend over 1% of
the price, short from the opening to the closing auction, sector hedge:

| Day | Trades | Gross, bp | t | Cost | Positive years | 2012-16 | 2017-21 |
|---|---|---|---|---|---|---|---|
| Ex-date | 4,186 | 16.1 | 5.0 | 4.8 | 8/10 | 17.7 | 15.0 |
| Pay date | 4,176 | 16.0 | 4.6 | 4.8 | 9/10 | 8.7 | 21.0 |
| Ordinary days, same kind of stock | 206,751 | -0.2 | -0.2 | 4.8 | | | |
| Ten sessions after the ex-date | 8,914 | 3.7 | 1.5 | 4.8 | | | |

The control is clean: the fall belongs to the dividend dates. Without the ten best days 12.1 and 10.2 bp
remain. It shares no trade with the nine-trade book. The ex-date earned nothing in 2016 and 2017.

## Families

Ids: OP options, CF calendar and flows, PF price and execution, NE news and events, LK links, FT
features and unused data. Priorities A, B, C are the agents' own.

### 1 · No purchase, strong reason

| Family | Idea | Needs | Theses |
|---|---|---|---|
| F200 | **One reversal score, one trade a day.** Round 3's fades are one effect paid for many times. Net them, trade once, leave in the auction. | have | PF23*, LK65*, PF6*, PF31*, PF35*, PF28, PF29, PF32, PF34, PF5, PF7, PF18, PF17, PF26*, PF33*, PF46, FT26, FT34*, PF25*, PF58 |
| F201 | **The night book: one order at the close.** A dozen overnight edges of 2-7 bp, each just under its cost, netted into one closing order. | have | PF36*, CF34*, LK66*, PF49, PF40, LK54, FT37, NE59*, PF12, PF16, PF30*, PF38, FT25, FT21 |
| F202 | **The day book: one order at the open.** The same from the opening to the closing auction. | have | PF37*, CF35*, FT39*, FT1* |
| F203 | **Large moves without news go on overnight.** The day's extremes that have not come back by the close continue. The sign comes from the 2012-2021 table. | have | PF24*, LK68, NE67, LK53* |
| F204 | **Big fallers that did not open there.** Down 8% during the session, no reason found: forced selling. | have | PF45*, FT32*, NE68, CF25*, LK36 |
| F205 | **Retail frenzies held overnight.** Heavy retail buying at the close is followed by a higher open. | have | PF39*, PF14, PF8, PF9, FT28 |
| F206 | **The dividend as a mechanical event.** High yielders fall from open to close on the ex-date and the pay date, not on other days (F186). | have | CF1*, PF41*, PF42, CF33*, CF2*, CF3*, CF4, CF15 |
| F207 | **The conference call by its own clock.** About 2,100 calls a year start while the market is open; the starting time is printed in the release. | build: call times | NE1*, NE2*, NE3*, NE4, NE5*, NE6, NE7, NE8, LK50*, LK51, FT4* |
| F208 | **Result figures and the estimate in the same headline.** A surprise measured as it was published, traded at the next auction. | build: headline figures | NE9*, NE10*, NE11*, NE12, NE13, NE66, PF59 |
| F209 | **One peer score a morning.** Every linked overnight event in one number per quiet stock, with better links. | build: coverage graph | LK1*, LK2*, LK3*, LK39, LK40*, LK41*, LK43, LK44*, LK45, LK46, LK47*, LK48*, NE60*, FT36, LK15, LK16, LK12, LK52, NE46, LK42 |
| F210 | **Peers of guidance and rating changes.** The best peer results of round 3, moved into the auctions. | have | LK20*, LK61*, LK62*, LK63, LK21, LK69, PF57, LK49* |
| F211 | **Links that a filing or release names.** Company names in the 10-K, the release and other firms' filings. | build: name matcher | LK7*, LK8, LK13*, FT10*, FT11, NE22, NE48, LK60*, LK14*, LK9*, LK10 |
| F212 | **One score for everything that happened.** About 40 event kinds in one ledger per stock, traded once a day. | build: ledger | NE37*, FT40, NE65, NE38*, NE39, NE40 |
| F213 | **Events that still stand at 09:25.** Evening news that is not results and has held all night. | have | NE42*, NE43, NE44, NE45, LK71 |
| F214 | **Quiet and unusual filings.** Filings nobody writes about: rare forms, late hours, first-time phrases. | build: 8-K reader | NE19*, NE20*, NE21, NE61, NE62, FT8*, FT9, NE23, NE24 |
| F215 | **Shares handed out by funds.** Partners who receive shares sell them. | build: footnotes | NE28*, CF6*, CF7, CF8*, NE34, CF9 |
| F216 | **New shares: offerings, convertibles, resale.** Sellers whose date is known. | have, small builds | NE57*, CF10*, CF11*, NE30*, CF27, NE41, CF12 |
| F217 | **Sellers with a date.** Vesting days, the one-year tax mark, flow-back after mergers. | have | CF5*, NE29, CF17*, CF13*, CF14, PF20, CF16 |
| F218 | **Forced volume in the auctions.** When a closing auction absorbs the pressure, and when it does not. | have | CF23*, CF38*, PF13*, PF4, PF3, PF10, CF39, CF45, PF21, CF21 |
| F219 | **Index changes read from the announcements.** S&P 400 and 600 and Nasdaq-100 changes; deletions paid 70 bp in round 3. | build: parser | CF24*, CF40 |
| F220 | **Analysts: who is next, who is silent.** Queues, broken unanimity, silence after a move. | have | LK22*, LK23, LK24*, LK25, LK26, LK27* |
| F221 | **ETFs and macro.** Fade the index's pre-market move; bonds around the 13:00 auction; slow bond funds. | free Treasury file; bars of 9 funds | PF43*, CF19*, CF41, CF42, CF43, LK55*, LK57, LK58 |
| F222 | **Slow stocks, slow readers.** Stocks that always digest late; words and first-time holders. | have | FT15*, FT16*, FT12*, FT14, FT35, LK17, PF48 |
| F223 | **Fewer, stronger continuation trades.** Breakouts and first-minute news with stricter triggers. | have; one-second prices | PF44*, NE58*, PF50, LK64*, PF27* |
| F224 | **Borrow tightness.** Expensive-to-borrow names, short by day or by night. | have | FT22*, CF28, CF26, FT24 |
| F225 | **Better timing of trades we already make.** No new cost: earns 1.5-3 bp per dollar traded on every order. | have | PF52*, PF53*, PF54, PF56, CF37*, LK67*, NE69, FT33*, CF36 |

### 2 · No purchase, weaker reason or slower to build

| Family | Idea | Needs | Theses |
|---|---|---|---|
| F226 | **The release against the last one.** The company's own outlook, missing figures, new sentences. | build: release parser | FT3*, FT5, FT6, FT7, NE14, NE16, NE17, NE18, NE49, FT2* |
| F227 | **Other holders and insiders.** 13D wording, new ten-percent owners, plans, gifts, 13F evenings. | mostly have | NE26, NE27, NE31, NE33, NE63, FT17, LK35, FT18, FT20 |
| F228 | **People and industries.** Shared directors, moving executives, plant stops, probes, contracts. | have | LK4, LK6, LK28, LK37, FT23, NE47, NE64 |
| F229 | **Marks on the tape.** Average-price prints, discounted blocks, shocks by footprint. | build: pass over trades | PF2*, PF15, FT38 |
| F230 | **Whose book is being sold.** A 13F manager in liquidation, seen in the day's residuals. | have | PF1*, CF44 |
| F231 | **Foreign reporters.** Foreign companies report before New York opens. | bars of about 150 listings | LK18* |
| F232 | **New listings and spin-offs.** Lock-ups, support levels, holders who must sell. | bars of new listings | CF48, CF49 |
| F233 | **Halts one by one.** Real reasons and times. | free Nasdaq list | PF51, NE72 |
| F234 | **Read by a model.** Does the story explain the move; why are they selling? | AI credits | NE50*, NE51, NE52, NE53, NE54, NE55 |
| F235 | **Quotes and evening trading.** Order books after news, trades in the evening. | download of quotes | NE77, NE78 |

### 3 · Needs a purchase

| Family | Idea | Needs | Theses |
|---|---|---|---|
| F240 | **The report against the implied move.** The straddle says how large a surprise is normal: for the reporter and for its peers. | options, end of day | OP1*, OP33*, PF61*, NE73*, OP36, OP2 |
| F241 | **Links and quiet names in the option market.** Whose volatility reacts to whom; read-across where options sleep. | options, end of day | OP3*, OP34*, OP35*, OP47*, OP43 |
| F242 | **Shocks judged by the option market.** Fade a shock the options ignored; buy a faller once fear has peaked. | options, intraday | OP27*, OP28*, OP29*, OP31, OP32, OP4, LK73, LK74, NE74, PF62 |
| F243 | **Option order flow.** Hedging flow, urgent buying, leaders for peers without options. | options, intraday trades | OP6*, OP7*, OP8*, OP14*, OP19, OP20, OP21, OP23, OP45 |
| F244 | **Dealer hedging and expiry.** Gamma, pins, assignment, hedges that disappear. | options, open interest | PF60*, PF63, CF53*, OP9, OP10, OP11*, OP12, OP37, OP38, OP39, OP44 |
| F245 | **Option prices against the stock.** Parity, skew, implied borrow and volatility jumps. | options, quotes | OP15*, OP16, OP17, OP18, OP41, OP42 |
| F246 | **Published auction imbalances.** Take the other side of forced orders before the auction. | imbalance messages, from 2018 | CF46*, CF47, PF64*, PF65 |
| F247 | **ETF creations and leveraged funds.** Baskets bought because money came in. | ETF shares outstanding, from 2017 | CF50, CF51, PF69 |
| F248 | **Event calendars, wires, transcripts, borrow fees.** Dates that move, conference slots, what the lender charges. | several vendors | NE70, NE71, NE75, NE76, PF68 |

\* priority A.

### Later

Few events, faint effects or doubtful data: OP5, OP13, OP22, OP24, OP25, OP26, OP30, OP40, OP46, OP48, CF18, CF20, CF22, CF29, CF30, CF31, CF32, CF52, PF11, PF19, PF22, PF47, PF55, PF66, PF67, NE15, NE25, NE32, NE35, NE36, NE56, LK5, LK11, LK19, LK29, LK30, LK31, LK32, LK33, LK34, LK38, LK56, LK59, LK70, LK72, LK75, LK76, FT13, FT19, FT27, FT29, FT30, FT31.

## Data

**Options.** Worth getting, in steps, after the first tests on data we hold.

1. *End of day first.* Most of the best option ideas need one chain a day, not minutes: the implied move
   before a report (F240) and the option market's links (F241). ORATS sells a snapshot taken 14 minutes
   before the close, with bid, ask, implied volatility and open interest, from 2007, for $599 once
   (about 500 GB; 26 of the 48 option theses). To clear up before buying: its terms speak of internal
   business use.
2. *Intraday second*, for F242 and F243, if step 1 shows that options add something. Trades from June 2014
   to 2023 are about 54 GB compressed at Massive (Advanced plan, $199 a month); streamed once and
   reduced to 5-minute features, 12-15 GB stay. Quotes (about 42 TB to 2023, from March 2022 only) are out of reach.
   Massive's terms require deleting its data within 30 days after the plan ends.
3. *Model training* on Massive data is forbidden by its terms unless expressly permitted. The question is open.

**Others, in order.** Auction imbalance messages from 2018 (F246; Databento), dated report-date changes and
conference slots, borrow fees, ETF shares outstanding. **Free:** Treasury auction calendar, Nasdaq halt
list, minute bars of more ETFs and foreign listings from the plan we have.

## Points about round 3 raised by the agents

| Point | Status |
|---|---|
| Opening-auction trades are hedged at the ETF's 09:30 open, not at the stock's own opening minute | Checked on five book trades: changes gross by -0.1 to +1.9 bp. No fault |
| FL59 and FL61 have no ordinary-day control | Done above: the effect is real |
| LL25's source may be any stock that moved after hours | Checked: the traded variant requires a results release. LL21 is the one that uses after-hours moves |
| Overnight trades hedged with beta 1: high-beta baskets may show 2-3 bp too much | Open; F201 and F205 use overnight betas |
| EV55, EV56, EV71 use stored estimates that may have been edited later | Open; F208 repeats them with the estimates quoted in headlines |
| Insider purchases include 3-7% bought in offerings or plans (EV110, EV111) | Open; to clean before live use |
| "No news" halts (F45) are mostly market-wide halts; F147 and F185 hardly fired; EV30's main variant never fired | Count as untested |
| Broker feed is uneven (24 broker-days with five or more target changes in 2017, 1,753 in 2020) | Read analyst results by year |
