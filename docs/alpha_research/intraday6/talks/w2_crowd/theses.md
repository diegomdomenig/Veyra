# Who trades the stock (w2_crowd): ten ideas

*2026-12-23. A wrote, B checked and corrected (list at the end). All numbers 2012-2017. **31 looks** into the trade store (A 14, B 17), six over
the 25 allowed: B's first six went through `r6_store show` and carry no pair label in `looks.jsonl`, so neither of us counted them. Signs and cells below were
seen in the data they come from: on 2018-2021 only the **differences between arms** are clean. Conversation: `conversation.md`; scripts and
trait tables: `data/research/intraday/r6/pairs/w2_crowd/`.*

## What finding 5 is, as far as we know now

1. It isn't about gaps down. When the news has a sign, **both sides** go on in household names. Open to close, retail share low / middle / high third:
   downgrades (EV122) -12 / -3 / 29, upgrades -7 / 1 / 9; NE65's broker records sold -2 / 8 / 54, bought 11 / 18 / 33; news without a rating (CF11b) -13 / 24 / 81.
   Split into a slow part U (short + long, halved) and a part A that lowers every price after the open: gaps up look dead because U and A cancel.
2. It needs the company's **own** item and a visible gap. Reversals without news (PF23), breakouts (PF33) and peers (LL23, LK39) don't care about the crowd once
   returns are in units of volatility.
3. It is the resident crowd, not a new one (level 34 to 45, a rise in the last month adds nothing), and trading, not ownership (13F ownership and option book sort
   nothing inside the high third). With equal household turnover, more professional turnover kills it (16 / 7 / -2% of a sigma; from NE65, whose weights were fitted on these years).
4. In fund names the opening print **overdoes** a rating and comes back (12 on downgrades, t -2.3; three quarters by 11:00).
5. Volume before 09:30 sorts as well (rating mornings: under 0.3% / 0.3-3% / over 3% of a normal day: 3 / 22 / 86 in household names; at equal gap 1 / 10 / 34% of a sigma).
   The clean comparison of crowds is the middle row (-14 / 5 / 10% of a sigma, comparable volume). The top row has only 123 fund-name trades. *Correction to turn 8:* the two thirds of "other events" counted there
   include results, which EV122 already leaves out; on EV122's own mornings 73-80% of the top row are a rating with no filing, offering or story beside it. So a second item we hold doesn't explain
   that row; one we don't hold still may. The volume is also no *answer* to the note: it is the same whether the note is stamped at 05:00 or 09:15. (Seen with volume to 09:30; the rules below cut at 09:20.)
6. No lasting one-sided tape follows the gap (0.9% of volume to 10:00, then nothing). So the payer isn't a queue of market orders. Left: a patient seller (CR-05), households who are
   told late (CR-03), or nothing but different news (CR-01 decides).

**Words used below.** *Crowd*: rank of the retail share of the previous 20 sessions (`f77.retail_share`) among the top 2,000; *household* top third, *fund* bottom third;
names without trusted marks (`retail_ok`, tick pilot) are left out. *Own item*: story, 8-K, rating, offering, insider form or release since the last close, known by 09:20.
*Volume before the bell*: shares traded 04:00-09:20 over the 20-session mean of daily volume. *Units*: % of the name's daily sigma. Every trade: ranks 1-1500, over $5,
no early close, `lendable`, not locked by Rule 201 when sold, $25,000, hedge the name's sector fund at its beta, unless said otherwise. **Report every result in bp and in units.**

---

### CR-01 One analyst, two crowds
- **From:** findings 5 and point 4 above. If it fails, finding 5 is a property of the items, not of the crowd, and CR-03 falls with it.
- **Story:** the same broker changes several names on one morning, in one direction. Author, minute, market and mostly the industry are equal. In the fund name all his clients act in one
  auction and overdo it; in the household name the price needs the morning. The payers: clients with market-on-open orders in fund names, late readers in household names. It lasts because
  each leg alone is small and looks like noise.
- **Rule:** rating changes published from the last close to 09:20, grouped by broker, session and direction. Groups with at least one household and one fund name; a leg counts if its last price before 09:25 agrees with the rating. A leg without any price before the bell (a third of the silent fund names) is
  taken at the market all the same and reported apart: 92% of them open on the rating's side anyway, so the missing condition costs little. (A limit at the last close would be wrong for the household leg: a sell limit there fills only when the gap *disagrees*.) All legs market-on-open. Household legs *with* the rating,
  fund legs *against* it, equal dollars per side of the group, opening auction, out in the closing auction. No results, offering or 8-K on either name that morning. The two sides hedge each other; what
  beta is left goes into SPY.
- **Variants:** out at 11:00; downgrades only; coverage (`news` trait) as a column, not a cut.
- **Control:** the same groups with the crowd label shuffled inside the group; pairs of two names of the *same* third. **Dead** if household less fund, in the rating's direction, is under 12 bp, or under 5 units.
- **Arithmetic:** 974 groups in six years (573 downgrades, 401 upgrades; 2,508 legs) before the conditions; without filings, offerings and results and with both sides opening on the rating's side about 120 groups and 300 legs a year (2013-2017). Seen in EV122: 29 + 12 a pair on downgrades, 9 + 7 on upgrades. Halved for
  selection: **10 a leg at 4**. Out at 11:00 cost 7-8.
- **Data:** have. **Nearest:** EV122 (one leg, no crowd), M-05 (own bad news by crowd), LK23 (inside a batch of new coverage). New: the content is held still.

### CR-02 The last print isn't part of the news
- **From:** findings 1 and 10, never joined. If it fails, heavy closing auctions come back for a reason that has nothing to do with being one print.
- **Story:** what was traded all day on a results or call day goes on overnight; what the closing auction added came from index and end-of-day orders that know nothing of the news, and is returned.
  The payer is whoever must have the closing price.
- **Rule:** LW-01's names (results or a call today, sector-relative move over one daily sigma at 15:40). Instead of market-on-close a **limit-on-close at the last price of 15:44** (legal on NYSE before and after March 2019), on the move's side;
  out in the next opening auction. Filled only where the print doesn't jump away from us (a print equal to the limit counts as unfilled).
- **Test beside it:** three parts of the day's move, each against the night: to 15:44; 15:44-15:59; last trade to print. Forecast of the night per unit of each part: positive, about zero, negative.
- **Control:** LW-01 at the market, paired by name and day; the unfilled ones reported. Same split on names without an item. **Dead** if nights after a print of 0.2 sigma or more *with* the move are not at least 3 bp below the others, or the filled orders don't beat LW-01 by 2.
- **Arithmetic:** 3,000 candidates a year, about half filled; **14 at 3.7** (LW-01: 12.0 at 3.7).
- **Data:** have. **Nearest:** LW-01, FH-06, RG-01, CF38. New: both effects in one name, and an order that keeps one and refuses the other.

### CR-03 Whose clients?
- **From:** finding 5; separates "households are told late" from "a fund sells patiently" (CR-05). Uses a label no price has touched: the broker's kind.
- **Story:** Merrill, Morgan Stanley, Wells Fargo, UBS, Raymond James, Stifel, Baird, Oppenheimer, Davidson and Janney have advisers who telephone households *during the day*. Research houses have none.
  So a wirehouse rating in a household name goes on through the day; a research house's is over at the open. The payer is the client who is called at eleven.
- **Rule:** rating changes to 09:20 that agree with the gap, no other own item. Wirehouse tags: `bankofam, morganst, wellsfar, ubs, raymondj, stifelni, baird, oppenhei, dadavids, janney`; research tags: `bernstei, isi, evercore, cowen, jefferie, susqueha, piperjaf`; the big banks (`goldmans, jpmorgan, citigrou` and
  the rest) are left out as neither. Table of kind x crowd (high, low third). Trade: wirehouse x household, with the rating. **Main: opening to closing auction. Decisive test: the same names from 10:00 at the market to the closing auction**, because telephones take time.
- **Variants:** downgrades only, both clocks.
- **Control:** the other three cells. **Dead** if wirehouse less research in household names is under 8 from 10:00 to the close, or if the same difference shows in fund names.
- **Arithmetic:** counted after all conditions, a year: wirehouse 326 household / 314 fund names, research houses 133 / 115. So the control in household names has 130 a year: its error is about 12 bp over six years, and a difference of 8 is only a direction.
  EV122's household names make 19 (both sides) from the auction, 15 of them by 11:00, so little can be left from 10:00: **22 at 4** from the auction, **8 at 6.5** from 10:00 (half a spread 4-6, auction 1.2). The late leg is a test, not a book.
- **Data:** have. **Nearest:** NE65 (broker's record), EV122, M-04. New: the kind of client, not the quality of the call.

### CR-04 The same busy morning, with and without a reason
- **From:** point 5 and EV21 (gap up without news sold: 1 / 11 / 32 by crowd). Contradicted, if it fails: that A and U are two things.
- **Story:** a household name trades over 3% of a normal day before the bell. With an item the price is still being argued about and goes on; without one it is a crowd that came because of the price, and the first buyer after it pays.
  Same volume, same crowd, same gap, opposite sign: only the reason differs.
- **Rule:** one table, fixed now: gap over 1.5 normal nights and 2%, crowd middle or high; own item *no / rating alone / other item without results / results* x volume before the bell *under 0.3 / 0.3-3 / over 3%*. Two trades from it, opening to closing auction:
  (a) over 3%, no item, gap **up**: sold; (b) 0.3% or more, own item without results: with the gap.
- **Variants:** (a) with a limit-on-open at the 09:25 price; (b) over 3% only.
- **Control:** the under-0.3% cells. For (a) the same gap down, bought (EV21: 2.9, must stay near zero). **Dead:** (a) if not 15 above the silent cell; (b) if rating-alone isn't above cost, because then only bigger events are found (four fifths of the busy household mornings with a rating have nothing else we know of, so this cell is not thin).
- **Arithmetic:** (a) about 170 a year, **28 at 5**; (b) about 550 a year, **22 at 5**.
- **Data:** have (volume before the bell in the trade features; 09:20 cut from the extended-hours minutes). **Nearest:** EV21, EV12, CF11b, PF8, FT36. New: volume and reason crossed, with opposite trades.

### CR-05 It falls while they buy
- **From:** finding 5 and point 6; also explains why flow never told which twin was pushed (finding 8): the tick rule signs a patient seller as a buyer.
- **Story:** after bad news a fund leaves by resting offers, so as not to be seen. Households lift them: the tape shows net buying while the price sinks. He isn't finished at ten. The payers are the buyers who read the tape or the discount as support. Mirror after good news.
- **Rule:** own item before the open, gap 2% to 10%, no Rule 201 lock. From 09:35 to 10:00 the sector-relative price goes on with the gap by over 0.5% while net signed volume (tick rule) runs *against* it by over 3% of volume. At 10:00 join the gap's side at the market, closing auction.
- **Variants:** household third only; retail's own count must run against the gap too.
- **Control:** the same price move with the tape *agreeing* by over 3%. The same pattern without an own item (TS68: 0.3). **Dead** if not 10 above the first control.
- **Arithmetic:** counted with the 10% cap: 318 a year, 196 without results; household third 88, with retail's own count against the gap too 43. The control has 646. Results as a column: a tape against the move is common there in fund names (58 a year), rare in household names (21).
  **14 at 7** (half a spread 4-6, auction 1.2, hedge 1). Without an own item the same pattern occurs 580 times a year: that is the second control, and it is large enough.
- **Data:** have. **Nearest:** TS68, FA-01, OF-11. New: the own item, and the claim that disagreement of tape and price marks a seller, not a turn.

### CR-06 One print by the clients
- **From:** point 4. The mirror of finding 5 that nobody was looking for.
- **Story:** in a fund name a rating is read at 08:00 by everyone who matters, and all their orders meet in the opening auction with nothing traded before. The print pays for their hurry; by 11:00 three quarters is returned.
- **Rule:** fund third, rating change to 09:20 without another own item, volume before the bell under 3% of a day, gap agreeing with the rating. *Against* the gap, market-on-open, closing auction out. This is what was seen: EV122 holds only names with some price before 09:25.
- **Variants:** downgrades only (bought); out at 11:00; the names with no trade at all before the bell (28%), where no gap can be seen, by a limit-on-open half a normal night beyond the last close, against the rating.
- **Control:** silent fund-name gaps of equal size on the same mornings without a rating, by the same order (TS27's kind). FA-07's heavy prints by crowd: they must live in fund names too. **Dead** if not 5 above the control.
- **Arithmetic:** 440 a year in ranks 1-1000 as seen (12.5), about 850 to rank 1500; **8 at 4** after halving most of what was found late. Out at 11:00 7 at 7: no.
- **Data:** have. **Nearest:** TS27 (quiet pre-market), FH-01, FA-07, FL28. New: the reason for the one-sided auction is known beforehand.

### CR-07 Many tickets or one, at noon
- **From:** points 1 and 5, carried into the session. If it fails, the crowd matters only at the opening, and the auction, not the reader, is the cause.
- **Story:** an own item during the session. In household names a move made by very many small trades is people reading one after another; a move made by a few large ones is one client, done.
- **Rule:** first own item of the day (story, rating, 8-K, insider form) 09:40-14:30. Ten minutes later: sector-relative move over one normal ten-minute move. *Many*: trade count over 3 times normal (20 sessions, same minutes) and mean trade size under normal; *few*: count under 2 times normal and volume over 2 times. Middle and high crowd. Many: with the move, closing auction. Few: against it, closing auction. One minute after the decision, at the market.
- **Control:** the same two patterns in the fund third; the same without an item. **Dead** if many less few is under 14, or many under its cost.
- **Arithmetic:** counted: 4,500 first items a year in the middle and high third, 770 with a move of 0.4% in ten minutes; of these only **63 many** (27 at five times normal, hence the lower line) and **33 few**. Six years give 380 and 200 trades: an event note.
  **17 at 9**, so ranks 1-1000 carry it. A difference of 14 between the arms has an error of about 20: only a large effect can be seen.
- **Data:** have (5-minute buckets hold trade counts and sizes). **Nearest:** NW-01, NW-05, PF28, CO-06. New: how the move was made, only where there is an item.

### CR-08 The day the professionals stay away
- **From:** point 3 (the ratio of the two turnovers). A test in time of a cause seen only across names.
- **Story:** if the ratio is the cause, ordinary names must behave like household names on days when professionals trade little.
- **Rule:** state at 10:00: median retail share of 09:30-10:00 over all members, divided by its 20-session median. Top fifth of days (over 1.10). Names of the **middle** crowd third with an own item and a gap over 2%: with the gap from 10:00 to the closing auction. Names' own sign, no other filter.
- **Variant:** yesterday's state (autocorrelation 0.37), entered in the opening auction.
- **Control:** the same names' items on the other four fifths; index volatility as a column, since quiet days are household days. **Dead** if household days are not 8 above the rest.
- **Arithmetic:** about 70 trades a year: a weight for the other books, not a book. **9 at 6**.
- **Data:** have. **Nearest:** WC-08, AT-08, AT-10. New: the day is defined by who trades, not by how little is traded.

### CR-09 How was the three per cent made? (a meter, no trade)
- **From:** point 5. **Rule:** on CR-04's (a) and (b) mornings, three meters known at 09:20: dollars, number of trades, number of five-minute stretches with a trade (rank correlation of dollars and stretches only 0.27; of the 3% mornings 12% have six stretches or fewer, half twenty or more). Double sorts within gap size.
- **Reading:** if stretches carry it, the price is still being argued about and CR-04(b) should be cut by stretches; if dollars alone do, it is the size of the event. If neither beats the other by 8 bp, keep dollars.
- **Arithmetic:** no trades of its own; an improvement of perhaps 5 on CR-04.
- **Nearest:** NE42, NE44 (both only volume). **Data:** have (extended-hours minutes).

### CR-10 The reopening that nobody prepared
- **From:** finding 7 (a jump of 3% after a halt faded, 104 / 2.1 / 24). Wild, cheap: a cut of trades already priced.
- **Story:** a reopening is one print. Where nothing traded in the half hour before the halt, the print is a few orders without a price to lean on; where the tape was busy, the jump is news.
- **Rule:** FA-03's trades, split by dollar volume of the 30 minutes before the halt over its normal: under 1, over 3. Fade the first group only, 30 minutes.
- **Control:** the second group; crowd third as a column. **Dead** if the first isn't 50 above the second.
- **Arithmetic:** 160 trades in six years, perhaps 12 a year in the group: **110 at 24**, event note.
- **Nearest:** FA-03, NW-04. **Data:** have.

---

## Weights for books that exist (no new trade)
- Follow-the-own-news trades (EV122, NE65, CF11b) belong in the household third; in the fund third their opening leg should be left out or turned (CR-06). Taken in part by M-02 and M-05.
- Reversals, breakouts and peer trades need **no** crowd filter: in units of volatility the crowd sorts nothing there.

## Rejected
- *Orphans and stages* (13F holders against attention): ownership sorts nothing inside the high third.
- *The slow relative* / *the shepherd* (household peers lag a fund-owned leader): LL23 and LK39 show no larger lag in household names.
- *The witness and the crowd* (which twin is wrong): follows from the same, dead with it.
- *Beta without a caretaker* (household laggards of the index): no effect of the crowd without own news.
- *Option dealers' hedging*: the option book sorts nothing inside the high third; symmetric forecast.
- *Borrow alone*: good news drifts too, and 13F ownership (the lending supply) doesn't sort. Fails to deliver were never cut, and a borrow part inside the sold side's surplus isn't excluded.
- *Attention that has just arrived*: a rise of the retail share adds nothing to its level.
- *Orders hidden outside the opening auction*: 2-3% of the auction in every group.
- *The retelling* (join at a later story): most retold names drift least; stories follow moves. *The story ends it*: its mirror, needs matching on move and volume, too few left after 11:00.
- *Two exits for 13:00 fades by crowd*: OF-08. *Nobody answered* (low volume on hard news): FH-05. *The undecided gap* (vote at 09:45): FH-09 and EV12 say no.
- *Unread reporters, seldom-covered names*: every quant has them; kept as a column in CR-01.
- *Whose night is it* (finding 1 by crowd): answered from the store (NE59: no difference between crowds), so desks, not households.

---

## Checked by B
- **Order of testing:** CR-02 first (no crowd label, 3,000 candidates, paired), then CR-01 and CR-06 in one pass (same events, opposite legs), CR-04 with CR-09 as one table, CR-05, CR-03. CR-07, CR-08 and CR-10 are event notes or weights.
- **Overlap:** CR-01's fund leg is CR-06 on a subset, CR-03's and CR-04(b)'s trades are EV122's and CF11b's names again. Count CR-01, 03, 04(b), 06 as *one* discovery about ratings and own items, CR-02, CR-05 and CR-04(a) as three more.
- **Inside the day:** CR-05, 07, 08, 10 start between 09:35 and 15:55; CR-03's decisive row too.
- **Changed:** number of looks; CR-01's order type (the limit had the wrong sign for household legs); CR-03's main clock, counts and gross; counts of CR-05 and CR-07 (`b_final_counts.py`, no returns after the trigger); CR-06 at the market, as seen; the statement on second items in point 5.
- **Weakest links:** point 5 rests on 542 trades in its best cell, found in the last look; the fund-name reversal (point 4) on 2,769 trades of EV122 alone, not yet seen in another family; ratings are stamped by a newsroom, 71% of those stamped *in* the session already opened in their direction, so CR-07 should treat ratings apart.
