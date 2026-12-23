# Critique "livenews": practice

*2026-12-22. Independent critic. Counts from 2012-2017 bars, events and titles; prices only up to the moment of entry, volume and price ranges after it, no returns after an event, no look at the trade store.
"My gross / cost" are guesses in bp. Standard errors (se) are gross over t of the nearest tested rule, scaled by the root of the trade count.*

## Faults that touch several ideas

1. **The signed list `HARD` isn't written down.** "By keywords fixed before testing" leaves NW-03, 05, 06 and 12 to the coder's taste. The regular expressions used for the counts are in `r6/pairs/livenews/last.py`: freeze them, or the counts don't hold.
2. **The label "empty" is dirty.** That code asks "price note?" before "reason?", so a price note that *names* a hard reason is empty. Of the 595 falls with only empty items, 76 have a title with a hard keyword and 139 a hard keyword or a word of cause. Test for the reason first.
3. **Kill lines below the noise.** NW-06, 07, 08, 09 and 12 have 120-320 trades in six years; their se is 9-15 bp. Lines of 2-10 bp are coin tosses there.
4. **The feed isn't the newsroom.** `news.parquet` has one row per article *and name*. A movers list counts twenty times (NW-10).
5. **Same trade in other areas:** NW-02 = FI-02; NW-03 = item 2 of FA-04; NW-04 = FA-03. Test each once.

## Verdicts

**NW-01 · Form read in seconds: repair, 8.** *Checked:* 627 purchases and 43 13Ds in ranks 1-1000, 112 a year, 89-136 in every year. No look-ahead.
*Objection:* "priced slowly" is half true. In the two minutes *before* our entry these purchases have already gained a median of 28 bp against SPY, 97% of them are up, 28% by over 50 bp; 13Ds 67-77. We buy the second half of the move, and EV110's 21.3 is an average with ranks 1001-2000,
where the first jump is two to three times as large. The second kill line (bp in large against small names) only measures volatility. And the 60-minute exit pays a second spread to give up the last 4 bp.
*Repair:* main exit = closing auction, 60 minutes the variant; compare ranks in units of daily deviation; report 13Ds apart (43 trades decide nothing); one sensitivity with entry one minute earlier and one later, because live delay decides how much is left.
My 16 at 6; se about 4.5, so six years can answer it.

**NW-02 · Quiet fact bought at the bell: repair, 6.5.** *Objection:* the exit is noise. "A 5-minute bucket over 3 times normal from 09:45" fires on **69% of the days after a quiet purchase, and on 75-76% of ordinary days** (same names, 5 and 10 sessions earlier).
The rule sells at a random time, 18% before 10:30, where half a spread beyond rank 1000 (40% of the names) is 6-19 bp. The hint is also generous: EV111 earns 16 after its first close (50.9 less 34.7, 5,416 trades) against EV110's 38; pooled 22.
*Repair:* drop the wake-up and merge with FI-02: insider purchases, dividend raises of 10%, outlooks; closing auction (order at 15:40) to the next closing auction, second close as variant; *quiet* against *moved* as the split, not as the gate.
I count 215 quiet purchases a year (volume since T under 1.5, residual under 1 unit). My 17 at 4.5.

**NW-03 · Fall with empty news: repair, 7.5.** *Checked:* 2,723 / 595 / 1,495 reproduced. The new trades are 62-143 a year on 386 days.
*Objection:* the idea is 595 trades; the other 2,723 are PF45. PF45's se is 12 on 2,546 trades, so about 25 on 595: "under 20" can't be told from 39.
*Repair:* clean the label (fault 2), then judge the label, not the cell: the same three-way split on falls of 6% (8,492 / 1,382 / 2,929) and on TS60, one pooled difference *empty less hard*. Alive if that is over 10 with the same sign in all three.
My 32 at 13.5 for the added names. Build it first.

**NW-04 · Pause with a printed clock: repair, 7.** *Checked:* with the item known two minutes after the reopening and a jump of 3% (two-minute VWAP): 209 pauses, **35 a year, 152 up**; 14-18 in 2012-2013, 31-56 later. EV28 (143.7, 115 trades) and TS61's mirror (-155.4, 100) are largely the same events.
*Objection:* cost. In minutes 3 to 7 after a volatility pause the median one-minute range is **188 bp, against 10 before the pause** (news pauses 116 against 9). Not the spread, but 20 bp is no estimate either. 26 of the 131 volatility pauses stop again within 30 minutes: no exit then.
Three quarters are shorts in stocks at $20-30 that just jumped, at a retail broker. News pauses include signed takeovers, which don't come back.
*Repair:* one test with FA-03 (reopening print names the event, minute bars the time). Falls (long) and rises (short) apart; skip pauses whose item names a cash deal; entry price = five-minute VWAP; exit "30 minutes, or the first 5 minutes after the next pause"; cost shown at 20, 40 and 60. Kill at 60, not 40.
My 75 at 40.

**NW-05 · The cause arrives late: repair, 7.** *Checked:* the rule as written gives 1,747 cases; 1,445 needs the industry gate (under 40% of the industry moving), which the rule doesn't state. **The link is real:** at the same clock on other days (5 and 10 sessions away) the same names get a hard item 275-342 times, so about four in five are no accident.
*Objection:* 42% of the causes come within ten minutes of the trigger. No fader is trapped after ten minutes; that is a slow newsroom. And EV3's -21.0 has t -1.3: one weak hint, not several. For 1,445 trades the se is about 11, so "under 10" can't kill.
*Repair:* write the gate into the rule; split by the age of the move (10 minutes or less, over 10), the story lives only in the second (about 830 cases); entry T+2, closing auction. NW-06 is its fork. Alive if the old causes beat the excuses by 15. My 11 at 7.

**NW-06 · Bad fact out, nobody sells: repair (merge into NW-05), 5.** *Objection:* 179 trades in ranks 1-1000, se about 9 against 12 expected. It is also the *opposite* trade of NW-05 on overlapping events: a move, then a hard item on its side; NW-05 follows at T+2, NW-06 fades at T+10.
The nearest numbers disagree: bad legal news went on (EV53 23.3 to the next close, new probes 50.8 in three sessions).
*Repair:* one table: all late causes on the side of the move, at T+10, by step since T (further / none / back), one sign fixed for each cell. All ranks, minus side first. My 8 at 6.5.

**NW-07 · Money against talk: repair (as a cut of NW-01), 5.5.** *Objection:* 220 cases, of which 178 are insider purchases EV110 already owns. Repurchases, 13Ds and denials share 42 in six years: no group. se 10-15 against a kill line of 8 over *each* of two controls. "Repurchase" earned 1.2 the same day.
*Repair:* drop the mix. In NW-01 and all ranks of EV110, cut the residual from the open to T-3 into under -1, -1 to 1, over 1 daily deviations (T-3, or the burst itself spoils the cut); if the lowest cell pays more, it gets double size. My 28 at 11, 30 a year.

**NW-08 · Somebody read the filing: drop, 3.** 179 trades in six years, 75 of them by luck by the authors' own count, two thirds beyond rank 1000 at a cost of 14. EV81 earned 11.8 (t 0.6) to the close, and its ranks 1001-2000 -2.5 to the next. Keep its random-minute control as a method.

**NW-09 · Excuse that still holds: drop, 3.** Count confirmed (290 cases up 1% and still there after 30 minutes without a hard item, 48 a year). But EV36 to the same close is 19.2 with t 0.5 at a move of 3%, 14.2 (t 0.4) in all ranks; at 1% expect 5-8. It is a short in possible bid targets: one true bid costs what hundreds of trades earn.
Three sessions: EV36 itself.

**NW-10 · Nobody minds the store: repair, 6.** *Objection:* the trigger measures list articles. Of 2,203 busiest 5% ten-minute windows (10:30-15:00), **1,409 get over a third of their rows from one article**; a median busy window has 24 rows and 8 stories; only 890 are also busy when stories are counted.
And 60 minutes in and out pays two half spreads for a gain of 4-6.
*Repair:* count distinct *stories with a first hard item on names in ranks 1-1000, at most 3 tickers*, over the last 10 minutes; ranks 101-600, closing auction as main exit, 60 minutes as variant; compare the busiest fifth with the quietest fifth within the same half hour. Kill: difference under 3 with t under 1.5.
My 5 at 5. New and cheap; it likely ends as a weight on PF23.

**NW-11 · Option report in the cheapest names: repair, 5.** *Objection:* the count holds, but half of the evidence is about others: of 6,211 first reports of a name-day in EV48's ranks (1-1000), 2,985 are in 1-300. Large names move less, so 5 is honest, with se about 4 on 1,742 trades. Variant 3 (direction in the title) contradicts EV48: such reports lost 4.1 to the next close. The feed thins out: 1,518 reports in 2012, 567 in 2017.
*Repair:* no new book. One look at EV48 in the trade store by rank, hour and side. Go on only if ranks 1-300 after 10:30 pay 5 or more; then calls and puts apart, no variant 3. My 5 at 4.

**NW-12 · Patient order where nobody reads: drop here, 4.** About 320 orders in six years. Saving at best half a spread on 55% of them, 2-3 bp; se of filled against missed about 15. The kill lines (2 and 10) can't be read. The "normal quoted spread" of a name exists only as a model.
The market-order version is FT35 (4.9; hard events 9.8 to the next close at 9.7) and EV34 / EV39.
*Better home:* a fill rule tried on *all* event entries of round 6 at once, "5 minutes at the last VWAP less a quarter spread, then market", paired with the market order; area "passive".

## Order of testing

NW-03's label, NW-01 with the cut of NW-07, NW-05 with NW-06 as one table, NW-04 together with FA-03, NW-02 together with FI-02, then NW-10. One look for NW-11.
NW-01 to 04 and 07 can earn about twice their cost; only NW-10 is a new mechanism.
