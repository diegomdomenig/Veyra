# Critique of BG, practice

*2026-12-22. Independent critic. **[c]** = counted by me on 2013 and 2016 (no returns after an event), **[m]** = 2012-2017 table, **[e]** = read from the engine's code, **[g]** = my guess. No look at the trade store.*

## Four corrections that touch every idea

1. **The ticket forgets impact, and impact grows with volatility.** The engine charges 0.5 x sigma x sqrt(25,000/ADV) a side on every marketable order [e]. In giants that is a median 0.4 bp in the calmest fifth, 0.7 in the middle, **1.3-1.4 in the wildest** [c].
   So "the ticket hardly grows with volatility" is false: a round trip at the market from midday to 15:55 costs about 3.4 in calm and about 5.5 in wild giants, with fees and hedge.
2. **15:55 at the market is dearer than the auction, not equal.** Auction: 1.0 plus 0.2 fee, no impact [e]. Market: half-spread 0.75-1.1, plus 0.4-1.4 impact, plus the fee. The auction saves 0.3-1.2 bp a trade. **Repair for all:** leave in the closing auction
   (order in by 15:44, as NYSE's cut-off was 15:45 in 2012-2017), except where BG-09 says otherwise.
3. **"Rest, then cross" can't be coded as written.** The bars have no quotes, so "the near side" is unknown, and the engine has no order that is renewed and then crosses. **Standard:** one limit = last minute's VWAP less side x the modelled half-spread, live from t+1 to t+W-1, not renewed;
   the unfilled rows go in as a second frame at the market at t+W; both are averaged. Report them apart.
4. **Phantom fills.** Resting orders far from the price (BG-06, 07, 10) fill in the model on one odd print in a minute's low, and earn the whole distance at once. Report a strict version beside the normal one: filled only if that minute's VWAP is also through the limit.

## Per idea

**BG-01 The odd one of three: repair, 7.** Honest gross is 4-5, not 5-7: LL43 with the same ruler made 3.8 [m]; LL57's 10.3 comes from tested pairs. Cost about 3.3 (filled 2.5, crossed 4.4).
Gaps for the coder: hourly bars, scaling and warm-up are undefined. *Rule:* betas from 60-minute returns ending 10:30 to 15:30, 63 sessions, all less beta x SPY; deviation = normal residual volatility of the last 60 minutes (`rvr`) x sqrt(1 - R2) of that regression. Closing auction.
Main becomes variant (c), volume over 1.5 times normal: it is the only one with a measured lift (13.4 against 10.5). The control stays.

**BG-02 The odd print: repair, 7.** The best new trade here, with wrong numbers.
- k = 27 bp is right: robust deviation 27 (2013) and 33 (2016). But it fills **27-29 a morning, not 10-15**: about 7,000 a year [c].
- It is also far too shallow: 0.35 of a normal night. TS27's shallowest tested order was 1.0 normal nights (6.9 [m]); "two units" are 1.35 nights. FL28 at 30 bp made 3.7, at 50 bp 5.0, at 80 bp 8.0 [m]. At 27 bp expect 2.5-3.5 at a cost of 3: dead.
- Fills lean to one side: net over gross is 0.37 at 27 fills, where independent errors would give about 0.15 [c]. The fair price misses a common part, mostly the sector.

*Rule:* fair = pc x (1 + beta x SPY + sector beta x the sector fund's own pre-market residual, if it traded after 09:00); leave out the jury, whose quiet partners have no price. **k = 2.5 robust deviations** (about 58-69 bp): 3.4 fills a day, 850 a year [c]; variants 2.0 (6.3 a day) and 1.5 (12.8).
At most 5 a side per sector. Hedge the net in SPY after the print. Gross 5.5 [g], cost 3.0. A tenth of the days holds 37-42% of fills: judge by days.

**BG-03 The neighbour's evening: repair, 6.** Count confirmed: 771 and 774 giant peers a year, **594 and 561 silent**, on 132-134 days [c], from LL25 alone. Variant (b), larger reporter, has only 78-95 a year: drop it.
The gain falls with size (LK62: 27.1, 19.8, 8.7 from small to large, to the close [m]), so to 10:30 in ranks 1-200 I expect 4.5-5. Cost 3.2: 10:30 is still 2.8-4.2 of spread, plus impact.
*Rule:* add an exit in the closing auction as equal second main (cost 2.6 with the hedge); LK62 earned 8.7 to the close in ranks 1-500. NE60 trades the same names every morning: report the gain on names that NE60's top list doesn't hold, or it isn't new.

**BG-04 Fifteen free minutes: repair, 6.** True effect, but the ticket only works if orders fill. In calm giants a filled entry with a market exit costs about 1.65, a crossed one 2.9; at 60% filled it is 2.15 against 2.2. With the auction as exit 1.4 and 2.65, about 1.9.
*Rule:* main = exit in the auction, rest 15:31-15:42, cross at 15:43, all closing orders in by 15:44. 15:59 is a variant, as nobody knows what the last minute is worth. Only names where PF13 agrees (3.0 against 2.5 [m]) are the main, the rest a variant: the thin half can't pay.
There are 85-115 calm giants a day [c], so ten a side is already the outer tenth. Quotes are needed before money, not before the test. Net 0.3-0.7 on 2,500-5,000 trades.

**BG-05 Giants against each other on index days: keep, 7.** Counted: **28 days (2013) and 33 (2016)**, in 21-23 different weeks; 103-112 calm control days; 130-135 silent giants at 13:00 [c].
Ten a side of 130 is the outer 8%, less extreme than PF23's 5%: take **7 a side**, 400-450 trades a year. 11.7 was over ranks 1-600, unhedged, to the next open [m]; giants 7-8. Cost about 3.0. Leave out names that report that evening or before the next open (by expected date, not by the release seen later).
FH-12 and RG-06 share these days.

**BG-06 The bid below the jury: repair, 6.** Works only after BG-01. The gross mostly comes from depth. It needs the phantom-fill check most of all. Deviation as in BG-01, for 30 minutes; orders live t+1 to t+4, as in LL77.
At most three open positions a sector. Exit at fair as a target, else the auction; cost then 1.4-2.2. Test it on the *same name-minutes* as LL77: fair by jury against fair by fund, both at equal fill counts. Drop variant (b). Gross 7-8.

**BG-07 Volatility is free here: repair, 8.** Volatility isn't free: impact doubles. In the top fifth LL77's version costs about 2.4 with the auction exit (3.3 with 15:55), PF23's about 4.7-5.5, not 3. PF23 with 6-7 gross barely pays there; it is the second reading, not a trade.
LL77's band is already 2.5 of the stock's *own* deviations, so the gross should scale: 7.1 on average, 10-11 in the top fifth [g]. One run settles it. *Rule:* fifths of `sigma` alone, set each morning (spread and impact go into the cost, not the sort);
strict fills reported; result without the most frequent sector of each year (energy in 2015-16 will fill the fifth). Drop (c). Run it first.

**BG-08 Wrong on the same side every morning: drop as a trade, 3.** 1.5-1.8 in 2017 against a true ticket of 2.8. The measured 5.0 used FL7's own sort, not the new one with a t-value and a sign count, so even that isn't evidence for this rule. Keep the sign as variant (c) of BG-02 and as a free tie-break between auction and 10:15.

**BG-09 Leave before the client, or with him: repair, 7.** It can be measured far better than on 400 pairs. *Rule:* take **all fills of LL77 in ranks 1-200** (15,000 a year [m]) and PF23's giants open at 15:30. Habit t under -1.5 for the position: rest 15:31-15:42, cross at 15:43.
Otherwise closing auction. Paired difference by sign, clustered by day. Kill: under 1.5 after the extra cost of the early exit (0.5-1.0 when it crosses, not zero as written). The auction replaces 15:59: cheaper, and it holds the last minute.

**BG-10 The second rung: repair, 5.** Counts confirmed: 1,089 bars in 2013, 779 in 2016, median height 40-43 bp; **28-32% reach one height beyond, 50-55% half a height**: 245-310 fills a year [c]. Only 15% lie in the wild fifth, so (c) has 40 a year: drop it.
The reached bars are those where the fade was failing. *Rule:* no book of its own; a flag "new ten-session extreme" on BG-06's or LL77's fills. If run alone: half a height as main (390-590 a year), exit in the auction. Kill: not 3 above LL77's fills of equal depth.

**BG-11 Friday's dying calls: drop, 3.** Both legs sit in the wild fifth: cost about 5, not 3, against a guessed 4-6. The text's own standard error of 4 bp makes the Friday-Thursday difference (error near 5-6) unable to show 3.
Control (c) fails too: many names in ranks 300-600 had weekly options by mid-sample [g], above all retail favourites, and we hold no list. Bring it back with a dated list of weekly names.

**BG-12 Overwritten giants: drop, 2.** About 450 trades in each window over six years, with 80-100 bp of noise: an error near 6 bp for a difference of 3. The sign of dealers' gamma is guessed as well.

**BG-13 Did we need the speed?: repair, 4.** A way to send orders, and the saving can't be verified without quotes. "t under 1" also sorts small samples into *wait*. The store holds FL7 and PF13 so far, not LL77, PF23, PF33 or PF6, so two of the three rows can't be filled yet.
*Rule:* no classes. Correction 3's standard order against a market order on exactly three books: BG-04, BG-05, BG-03. Gain = average of filled and crossed together. Kill: under 0.4 bp.

**BG-14 Whose expiry afternoon is it?: repair, 6.** A cheap placebo. The t of 5.1 is clustered by session [e], but over 24 afternoons. Cost is about 3.8, not 2.6: these are the quarter's extremes, with high impact; exit in the auction.
*Rule:* run the placebo on **FL46's own list** (48 a side, the whole S&P 500), quarterly against the other eight expiries against the last Friday, lists formed since the last quarterly expiry in all three; giants are a cut, not the main. Kill: last Friday over half of the quarterly gain, or the quarterly gain gone without its two best afternoons.

## Order

BG-07 (with strict fills), BG-09 on the same fills, BG-02, BG-05, BG-01, BG-14's placebo, BG-04, BG-03; BG-06 and BG-10 only if BG-01 and BG-07 live. BG-01, 05, 06, 07 and 10 are one book of dents. Only BG-02, 03 and 04 add to it.
