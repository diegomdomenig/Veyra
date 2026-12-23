# Area livefilings: filings that arrive during the session

*Pair A and B, 2026-12-22. Ideas FI-01 to FI-15, best first. Counts are 2012-2017, members of the top 2,000, without any return after an event.
Returns quoted are from `results_2012_2017.tsv`. "Forecast" is our own guess.*

## What the talk found

1. **Machines read two forms, and only good news.** In the three minutes after acceptance, volume bursts in 63-74% of purchases over $50,000 and of new 13Ds,
   and in about 2% (chance) of large sales, 10-Qs, 8-Ks without results; 3.7% of 13G/A cuts. In dollars about 90% of purchases are read, in large names too.
   The burst is the same whoever buys (63% new directors, 61% old-timers' first purchase, 64% repeats).
2. **The unread side is the sell side, and a sale is the state of an order, not an opinion.** CF8's control, over half the stake left, lost 38.8 over five
   sessions (t -2.8). One report means little: chance that the seller trades that very day, by number of sale days known in the last eight sessions:
   16% (2), 22% (3), 31% (4-5), 59% (6 or more). These names are small: median rank 1,471 at 6 or more, so entries at the market cost 8-12.
3. **No paper is also a statement.** Insiders and 10% holders owe a Form 4 within two business days, so silence shows absence (4.7% of sale days
   are reported late, 1.0% by more than five business days). Below 10% (and no
   director or officer) the duty ends and silence proves nothing.
4. **The missing table.** 5,844 session reports follow a release without a cash flow statement. Nobody races for it (no burst).

## Definitions used by all ideas

- **unit:** move of the stock since the previous close less beta times its sector ETF's, over the name's daily residual deviation (`sig_id`).
  The trigger counts in FI-03, 05 and 09 were made with a rougher unit (stock less SPY over total daily deviation), so the real numbers will differ.
- **sale day / purchase day:** sum of all insiders' open-market lines (code S / P, Table I, price given) on one trade date of 4-100% of the 20-day dollar
  volume; identical lines of joint filers counted once. Known at acceptance +1 minute.
- **active(k):** at 09:30, at least k such days in the last eight sessions are public, the latest at most two business days old. Weight w = 0.16, 0.22, 0.31,
  0.31, 0.59 for k = 2, 3, 4, 5, 6+, divided by 0.59.
  Buyers have nearly the same curve (0.17, 0.34, 0.36, 0.34, 0.64).
- **duty:** the person is an officer or director, or still holds over 10% after his last line (sum over his accounts, against the cover-page share count).
- **silent:** was active(4) on the day L of his last known sale, and has not traded on L+1 and L+2. The form for L+2 is due by 22:00 of L+4, so this is certain at 09:30 of **L+5**.
  Why not sooner and not for fewer sale days: a seller with two or three known days sells on only one day in five, so one empty day says nothing. After active(4) and two empty sessions
  31% are back at work by L+5 (paper still pending), 24% come back within the ten sessions after, 45% stay away. A new form cancels the state.
- **no story:** no Benzinga story and no 8-K on the name since the previous close (`D.news_count`).
- Hedge: sector ETF, one net order per half hour. $25,000 a trade, times w where stated. One entry a name a day. No shorts under Rule 201 or without borrow.
- **Exit at 15:45 or in the closing auction:** the owner wants trades inside the session, so FI-01, 03, 05, 09 and 12 leave at 15:45 at the market as main and in the closing auction as a variant.
  The auction is cheaper by about 1 bp in ranks 501-1000, 2 in 1001-1500, 4 in 1501-2000.
- **Auction orders** must be in before `D.pre["cutoff"]` (15:45 for NYSE names in these years). A decision for the auction is taken ten minutes before it.
- **Resting at a level:** a limit order at the price where the unit reaches the stated value, moved every five minutes with the sector ETF, cancelled on a story. The engine fills it only when a trade goes
  through it. LL77 (the same without any reason) earned 3.8 at 2.2 at 2.5 deviations and 8.2 at 2.4 at 3.5: that is the bar to beat.

---

## FI-01 · A faller with a witness

- **Story:** large falls that begin in the session come back: sellers in a hurry pay for speed. The danger is the fall that knows something. An insider who bought with
  his own money in the last month is a witness against that. Falling traders sell to us; they don't look up a form from three weeks ago at 13:10.
- **Rule:** an officer or director bought for over $50,000, form accepted in the last 30 calendar days before today's open (or today, before the trigger). Between 09:35 and
  15:00: price 6% under the opening price, no story, not opened down over 3%. Wait five minutes, then long, marketable. Out at 15:45.
- **Control:** the same falls without a purchase in 180 days; the same falls where an insider *sold* in the last 30 days. **Killed if** witness less no witness is
  under 10 bp.
- **Variants:** main; out in the closing auction; 4% fall at ranks 1-1000 only.
- **Arithmetic:** PF45 earned 20.0 at -6% (n 7,855) and 39.1 at -8% (n 2,546). Forecast with a witness 30-45. Cost 13-14 (PF45's own figure, out in the auction), 15-17 at 15:45. Counted: 1,585 name-days
  fall 6% under the open with a purchase in the last 30 days, 5,189 fall 4%, before the news and gap filters: about 150 a year. Standard error about 12 bp, so it shows only
  if it is as large as we think. The entry is the average price of the five minutes after the wait, never the low.
- **Data:** have.
- **Nearest:** PF45, TS60, EV113 (a purchase *after* a fall over days), F-07. Different: the purchase comes first and selects an intraday reversal.

## FI-02 · Own the second audience of an insider purchase

- **Story:** machines buy 4-5% of a day's volume in three minutes. Then nothing until the evening, when lists and newspapers reach a slower public, which buys the next morning. EV110: 21.3 in
  the first hour, 25.0 to the close, 63.3 in three sessions. The 38 in between needn't be bought at noon with a spread.
- **Rule:** officers' or directors' purchase over $50,000 accepted from 09:31 to ten minutes before the stock's cut-off for closing orders: buy in the closing auction. Sell at 10:30 next morning. Weights: 1.5 for a cluster of unequal sums
  on different days within 14 days; 0.5 for new people (first Form 3 under 400 days ago); 0 where two or more buy nearly equal sums (largest under 1.5 times the smallest).
- **Control:** same names, closing auction three sessions earlier; equal against unequal clusters. **Killed if** nothing is left between the close and 10:30.
- **Variants:** main; next close; third close. The weights are also to be tried on EV111 (n 5,416, cost 5).
- **Arithmetic:** forecast 12-18 to 10:30 at a cost of 7-9; 38 (EV110's own difference) to the third close at 5.4, the best supported number in this file. About 330 a year. Clusters: 1,733, of which 353 of equal sums.
- **Data:** have.
- **Nearest:** EV110, EV111, EV112, W-06. Different: entry after the machines, exit into the readers, clusters judged by their inequality.

## FI-03 · Sell the rally to a buyer who will meet the known seller

- **Story:** a founder, fund or officer is working through an order that his own forms show, day after day. He sells into strength. Whoever lifts the stock on
  a quiet day (volume algorithms, momentum) meets him. No one is alerted: the form of a large sale causes no trading at all. It lasts because each form
  lives in a different product and is read as an opinion.
- **Rule:** active(4) sellers with stock left, ranks 1-1500. From 11:00 to 14:00 rest a sell limit at unit +1 while there is no story and the stock's volume since the open is under 1.2 times normal
  for the hour. Filled: out at 15:45. Not filled: no trade, no cost. Size w. Skip 10-Q days and ex-days. The order stands where he sells, so we pay no spread to get in.
- **Control:** (a) the same rally in the same names when the seller is silent; (b) the same resting order in names without a seller, matched on size and volatility (LL77's trade).
  **Killed if** the gain over (a) is under 5 bp, or if it doesn't rise with k.
- **Variants:** main; out in the closing auction; entry at the market when +1 is first reached, active(2), size w (many more events, weaker presence).
- **Arithmetic:** forecast 12-16 with four or more known days (31-59% present), only 5-8 with two or three. Cost at the main: no spread in, 1.5-3.5 at 15:45 in ranks 300-1500, hedge 1: 3-5.
  At the market it would be 7-12 in these small names, so the main lives by its order type. Counted: 1,725 name-days reach +1 between 11:00 and 14:00 with two or more known days, 493 with four or more,
  before the volume, news and rank filters: 50-60 trades a year in the main. Standard error about 10 bp, so it is judged together with FI-09 and FI-12. Capacity over $250,000 a trade.
- **Data:** have.
- **Nearest:** CF7 (short five sessions after the second sale), PF6, NE32 (officers' limit). Different: trades only on strength, once, within the session, weighted by
  measured presence.

## FI-04 · Legal silence: stopped, still there, or gone dark

- **Story:** sellers who weigh on a stock must report within two business days. When no form comes, the pressure has ended, by law and not by guess. No alert fires on a form that
  doesn't arrive. The same silence means nothing once the holder is under 10% and owes no report.
- **Rule:** on the first morning a seller with duty is *silent* (active(4) before, two empty sessions, known on L+5): long in the opening auction, out at the close and (second line) after three sessions.
  Buyers silent in the same way: short, same times.
- **Control:** three states in one table, day and night apart: active, silent with duty, silent without duty. Also silence after only two or three sale days, where it is the normal state and should be worth nothing. **Killed if** silent with duty isn't
  above both others.
- **Variants:** main (to the close); three sessions; entry 10:00, exit 15:45.
- **Arithmetic:** forecast 6-10 on the day, 15-25 over three sessions: the news is five sessions old when it becomes certain, and only 45% stay away. Cost 4.8 and 5.4 through auctions, about 12 for the
  session variant at median rank 1,420 (use it in ranks 1-1000 only). Counted for all insiders: 2,694 silences with duty, about 450 a year, but only 160 without duty, so the third state is a weak control;
  the first two carry the test. Standard error about 4 bp on the day, 7 over three sessions.
- **Data:** have. Build the state table once; FI-03, 08, 09, 11 and 12 read it.
- **Nearest:** CF8 (needs nothing left), TS69 (end of an order guessed from the tape). Different: the absence of a form is the signal, and it covers holders with stock left.

## FI-05 · The 10-Q contradicts a move that is still running

- **Story:** the release this morning or last night left out the cash flow statement. People bought (or sold) the headline today. Hours later the 10-Q brings the first cash flow. No
  machine reads it, but the analysts who write tonight do, and holders of a position four hours old have a stop in mind.
- **Rule:** 10-Q or 10-K accepted 10:00-15:15, release within the same or the previous evening, release without a cash flow statement. At acceptance +30 minutes: C = (operating cash
  less net income) over assets, less the same quarter's a year ago (10-Qs give cash flow for the year to date: subtract the previous quarter's), ranked against the last 250 filers. Unit over +1 and C in the lowest third: short. Unit under -1 and C in the
  highest third: long. Out at 15:45.
- **Control:** the same with a release that did show the cash flow; all omitters with the move, whatever C (FT6: omitters that gapped up *rose* 57.8 over three sessions).
  **Killed if** C adds under 15 bp against either.
- **Variants:** main; out in the closing auction; next close.
- **Arithmetic:** NE17 pays 89 on the day when a *new* accounting signal is in the release (n 715). Here it is weaker and later: forecast 15-30, less if holders read as slowly as the machines (no volume burst after 10-Qs: 1.6%). Cost 8-11. Counted: 1,198 fresh
  reports without a cash flow, 741 with a move over 1 unit: about 250 trades in six years, 40 a year. Standard error about 14 bp: small sample, say so.
- **Data:** have (`ft_release.cash_flow`, facts by accession number).
- **Nearest:** EV74 (words), EV75 and NE62 (no release at all), NE17 (table in the release). Different: the first number on cash against a move of the same day.

## FI-06 · A broken deal sells the other deals

- **Story:** merger funds lose a lot in one name and cut the rest. The other targets have a cash price and a vote date; their value hasn't changed.
- **Rule:** pinned target = merger proxy, SC 14D9 or tender offer on file as target, and ten-day volatility under a quarter of its level before the deal. Break: a pinned target falls over 8% within the
  session. At +45 minutes, if the median pinned target is down against its beta: buy every pinned target down over 0.4% since the break, no paper or story of its own, not the same kind of buyer
  (foreign, private equity, same industry) as the broken deal. One basket. Out at the next close.
- **Control:** the same residual falls of pinned targets on days without a break. **Killed if** equal.
- **Variants:** main; out at 15:45 the same day; entry at +15 minutes.
- **Arithmetic:** forecast 25-40, cost about 6. On an average day 39 members have such papers on file. 133 name-days fall over 8%; perhaps half are true breaks, so 10 baskets a year. Few
  independent days: judge by the basket, not by the name.
- **Data:** have (no terms needed because of the volatility test).
- **Nearest:** LL47 (stock deals against ratio), LL39 (holders' other names). Different: forced sellers, known value, one trigger.

## FI-07 · Large sales that nobody reads

- **Story:** a sale over $5m by an officer without a plan, or by a 10% holder with stock left, causes no trade when it is filed. So there is no race and no reason to pay the spread. EV117 earned 12-14 at a cost of
  about 10, entered at the minute.
- **Rule:** such a form accepted 09:31-15:15, over 4% of daily volume. Short by a sell limit at 0.5 unit above the price at acceptance, good to ten minutes before the cut-off; if not filled, in the closing auction. Three sessions.
- **Control:** sales under a plan (EV117: -3.2); entry at the minute. **Killed if** the patient entry gives up more than it saves.
- **Variants:** main; closing auction only; same-day exit for those filled before 13:00.
- **Arithmetic:** 12-14 gross, cost 5-6 instead of 10. At most 240 a year in the session (1,418 forms), more from the evening. The limit fills when the stock rises after the form, so compare filled and unfilled orders. **Data:** have.
- **Nearest:** EV117. Different: execution chosen because the form is provably unread.

## FI-08 · The night of the everyday seller

- **Story:** he presses the price while he works and doesn't work at night. Part of the pressure relaxes.
- **Rule:** active(4) seller, stock down against its sector today: buy in the closing auction, sell in the next opening auction. Hedge SPY.
- **Control:** the *same names'* nights when silent, not zero: small stocks earn at night anyway. **Killed if** the difference is under 3.
- **Variants:** main; whatever the day's move; exit 10:00 (before he starts).
- **Arithmetic:** forecast 6-10, cost about 3. 4,597 name-days with four or more known days, about half of them down: 380 a year. **Data:** have. **Nearest:** FL63, TS92. Different: a named seller with working hours.

## FI-09 · Dips with a buyer who is known to be there

- **Story:** a seller in a hurry meets a buyer with a contract or a plan. The buyer adds on dips. We buy first and leave with the day.
- **Rule:** the name has a visible buyer: (i) active(2) purchases by a 10% holder or insider; (ii) the 10-Q or 10-K cover shows over 0.75% fewer shares than the balance sheet 10-70 days
  earlier: the company bought through its own blackout, valid for 30 sessions from acceptance. Between 10:30 and 14:00: rest a buy limit at unit -1, no story. Out at 15:45.
- **Control:** same names when the buyer is silent (i), or in the 30 sessions before the 10-Q *two quarters earlier* (ii); CF12's banks as a benchmark, **not** in the main variant.
  **Killed if** under 5 above the control.
- **Variants:** main; out in the closing auction; group (ii) with a fall in shares over 1.5%.
- **Arithmetic:** CF12, a bank in an accelerated buyback: 14.3 at 8.0, -2.6 before the programme. Forecast (i) 12-15, (ii) 5-7, because a company obeys Rule 10b-18 and isn't there every day.
  Cost 3-5 with a resting entry in ranks 300-1500; at the market 6-10 and group (ii) would earn nothing. Counted: (i) only 175 dips in six years; (ii) 4,105 dips after 1,279 filings. So (ii) decides, at 2 bp net if all goes well: that is why it stands at 9 and not at 4.
- **Data:** have (share counts by accession number; correct for splits).
- **Nearest:** FL62 (ordinary buybacks, 3.0), CF12. Different: freshness; the buying is proven for the last five weeks.

## FI-10 · The ten-day cut, sold on a rally

- **Story:** outside January and February a 13G/A by the 11th is due because a manager crossed 10% or moved 5 points above it. Those who cut 3 points or more and keep 3 cut again: next filing lower in 70% of
  cases, by 1.8 points on average.
- **Rule:** such a form, without BlackRock, Vanguard, State Street, Dimensional and banks. For 20 sessions: FI-03's resting order, size 0.3 (the paper is 10-40 days old).
- **Control:** the excluded index houses; Fidelity reported apart (499 of 1,098 session cuts). **Killed if** no better than an ordinary rally.
- **Variants:** main; out in the closing auction; short five sessions from the next auction.
- **Arithmetic:** forecast 7-10 at 3-5. 707 cuts in the session with 3 points left, more in the evening: perhaps 150 rallies a year. **Data:** have.
- **Nearest:** FT16 (new 13Gs), EV101. Different: the forced mid-year cut, used only on strength.

## FI-11 · Gone dark

- **Story:** the form that takes a fund from over 10% to under it is the last one it owes. 4-10% of the company remains, and the market sees a small routine sale.
- **Rule:** seller, no officer or director, active(2), holding after the last line 4-9.99%, before it 10% or more. Short at acceptance +1 minute in the session or in the next opening auction; five sessions.
- **Control:** the same step for a director (duty goes on); holders who cross and have under 2% left (NE34). **Killed if** equal.
- **Variants:** main; to the same close; ten sessions.
- **Arithmetic:** CF8's control lost 38.8 over five sessions; forecast 40-60, cost 6-10. 572 sale days leave 4-10% without a director, only 184 firm-quarters, and fewer still cross the line that day: under 30 a year. A small sample for good.
- **Data:** have; check the percentage against 13D/A and 13G/A. **Nearest:** CF7, CF8. Different: end of the duty, not of the stake.

## FI-12 · The working day of the everyday seller

- **Story:** funds and brokers with an order leave the first half hour alone, start at 10:00 and work evenly to 15:30 (excess volume over normal: 0.05 before 10:00, 0.12-0.16 after).
- **Rule:** active(6) seller, stock left, no story: from 10:00 to 12:00 rest a sell limit at the 10:00 price; filled: out at 15:45. active(6) buyer: the same with a buy limit from 12:00 to 14:00.
- **Control:** same names, same hours, silent. **Killed if** the difference is under 4.
- **Variants:** main; at the market at 10:00 / 12:00 and out in the closing auction, ranks 1-1500; confirmation (first half hour normal, 10:00-11:00 volume over 1.3 times normal with net selling, entry 11:00).
- **Arithmetic:** 59-64% present, 40-60 bp of impact by the square-root rule, a third not yet in the price: 8-12. Cost 4-7 with the resting entry; at the market 9-12 at the median rank of 1,471 (10:00 spread 13, half of it, auction, hedge), so the plain version earns nothing. 1,664 seller days (279 names) and 415 buyer days: 350 a year. At the edge as a trade.
  Its main use is to test the mechanism behind FI-03, 04 and 09. TS67 (working orders seen on the tape) *lost* 1; CF7's first sale gave 1.2.
- **Data:** have. **Nearest:** TS67, CF7. Different: the order is known from law before the day starts.

## FI-13 · The missing table, late and quiet

- **Story:** 4,416 session reports come over ten days after a release. Nobody watches; the cash flow statement is new all the same and is paid when the vendors load it.
- **Rule:** as FI-05's C, plus NE17's score (receivables and inventories less sales) where the release had no balance sheet. Lowest tenth short, highest tenth long, in the closing auction of the filing day; three sessions.
- **Control:** releases that had the table; the finished-goods split (4,643 reports) as a second vote only. **Killed if** the control pays as much.
- **Variants:** main; five sessions; new this quarter only.
- **Arithmetic:** forecast 25-40, cost 5.4. About 100 a year. Not a session trade. **Data:** have. **Nearest:** NE17, NE62.

## FI-14 · The note desk's close

- **Story:** banks sell notes on single stocks struck at the closing price of the pricing date. The dealer buys his hedge by 16:00; where the payoff favours a high strike, someone wants the close. The preliminary sheet
  (424B2, FWP) names stock and date days ahead. Henderson, Pearson and Wang (2020) report price effects only where the issuer gains from a high strike.
- **Rule:** single-stock notes with a knock-in or reverse-convertible payoff and closing strike, note over daily volume above 1%: long 15:00, out in the closing auction.
- **Control:** growth notes struck on an average. **Gate before any test:** at least 150 such notes a year; otherwise drop it. **Killed if** equal to the control.
- **Variants:** main; out at 15:45; short from the close to 10:30.
- **Arithmetic:** forecast 5-10 at 3-4 in liquid underlyings. Most notes are too small: $3m on $500m a day is 0.6%.
- **Data:** to build: text of about 25,000 sheets (free, EDGAR). **Nearest:** none in the list.

## FI-15 · The averaging window of a floating merger

- **Story:** where the share ratio is a dollar value over the acquirer's average price of 5-20 days, target holders lock it in by shorting the acquirer evenly through that window. It ends on a contract date. Known in the literature
  (Mitchell, Pulvino and Stafford 2004), so not new to the market.
- **Rule:** window from the agreement or proxy, deal over 5% of the acquirer's value. Short the acquirer at 10:00, out in the closing auction, each day; long from the auction after the last day, three sessions.
- **Control:** fixed-ratio deals over the same period. **Killed if** equal.
- **Arithmetic:** forecast 8-12 a day at 3-5; 41 acquirers in six years, old top 1,000 only. Rank C. **Data:** terms table has the flag; windows must be read from 41 documents.
- **Nearest:** CF13, EV38, LL47.

---

## Order of testing

One table first: active (by k), silent with duty, silent without duty, each by day and by night. It decides FI-03, 04, 08, 09(i), 11 and 12 together. Then FI-01 and FI-02, which stand alone.
On Columbus Day and Veterans Day the SEC is closed and the NYSE open (12 sessions): any effect we ascribe to filings must be absent there.

## Rejected

- New 13G by a rare filer: FT16, 15.4 at 12.6; ranks 1001-2000 3.4 at 18.3.
- A statement left out this once: FT6, 1.1, t 0.0.
- Resting a bid at the insider's or fund's price: filled only when he has left; officers' sums are too small.
- Purchases the machines missed: a measuring error in large names; the true remainder is amendments and late forms, a few dozen a year.
- The obligatory purchase as a short: 213 events, standard error 14 bp; kept as a weight in FI-02.
- Lawyer's login as a mark of a professional 13D: a gadget, 226 session events.
- Ranking tonight's purchase list: median of two purchases a day.
- Buying before the insider's form (days 2-9 after results): dropped on judgement (we expect the chance per name to be too low); the chance itself was not counted.
- Limit orders around pinned targets: dropped on judgement: one bad paper could cost months of small gains. Not counted.
- Closed deals' cash into other deals: CF14 lost 14.5 in the peers; holdings of merger funds unknown.
- The window opens at the 10-Q: FL62, 3.0.
- Finished goods against raw material: known in the literature and nobody trades it by 16:00; second vote in FI-13.
- Bond morning (morning prospectuses against TLT): the count is live (60% price the same day), but 3-5 bp of effect against 2.6 of standard error.
- Walls: 9.9% and 14.9% stakes (next filing higher in 40% and 33% instead of 50%), Rule 144's cap (about 60 cases on it): columns for sizing, not trades.
- A passive holder's ten-day ban after turning active: 189 switches, too rare.
- Exercise-and-sell programmes with equal lots, whose end can be read from the options left: sales a month apart, half of the last lots come as predicted.
- One owner selling several companies at once: 13 episodes.
- SEC comment letters, no-action and confidentiality orders: release time unknown or no content.
