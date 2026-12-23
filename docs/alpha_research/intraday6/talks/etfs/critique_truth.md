# Critique of "etfs": truth and novelty

*Independent critic, 2026-12-22. 2012-2017, gross bp / t / cost from the table of tested rules. "Counted" = my own counts from the pair's bucket files: events, flows and moves up to the event, no return after it. "Mine" = my guess of gross at cost.*

## What is wrong with the list as a whole

1. **Persistent flow isn't a forecast.** The residents (03, 04, 05, 06, 12) rest on sweeps that go on from morning to afternoon (0.65). Order flow persists everywhere, and prices adapt to the expected part of it. Fund flow not yet in the price, followed to the close: -0.8 (LL106, t -1.4); sweeps in stocks come back a little (TS70). Test the fact bare, first (ET-05).
2. **Sweeps are mostly price.** Sweep flow of the 500 stocks and SPY's move in the same half hour correlate 0.72 (counted). Any rule on *raw* sweeps (ET-04) is a rule on SPY's price.
3. **Nearest tests missed.** TS17 for ET-01, TS21 for ET-10, TS4 for ET-03. LL92, named under ET-10, is about oil.
4. **The pooled test is good and stays,** with 05 in its bare form and without 06.

---

**ET-01 · Printed through the quote: REPAIR, 7.** The most original idea.
- *Objection 1, the evidence is partly built in.* Among the 929 swept blocks sweep volume over block volume has a median of 1.03, 93% between 0.95 and 1.3 (counted). So the flag very probably sits on the block itself. Its sign comes from the tick rule and its own price can be the bucket's last: a print outside the quote "moves the fund" without any quote moving.
- *Objection 2, the control is empty.* Blocks without the flag move 47% of the time with their "side" (counted): their sign is noise, so following them gives zero whatever the truth.
- *Objection 3, a rival exists.* HYG and LQD continue anyway: TS17, 11:00 to the close 2.9 (t 3.2), to the next close 7.5 (t 4.5). And off-exchange blocks in *stocks* go on in both directions (FL72: sales bought -1.4, t -5.2; purchases 1.4, t 4.7), which speaks against the equity arm coming back.
- *Repair:* keep the trade. Sign the block by its price against the average of the minute before, not by the tick rule. Main control: the same fund, same half hour, a five-minute move of the same size on heavy volume *without* a block. Report blocks with and against TS17's direction apart. Killed if under 1.5 above that control.
- *Mine:* 1.5 at 1.4, 150 a year. Standard error about 0.35: a clear answer.

**ET-02 · Bond deals of the day: REPAIR, 7.**
- *Objection:* the footprint is weak: 0.10-0.21 sd of volume with a standard error of 0.10. The concession may be paid before 10:05, and in the new bond, not in LQD.
- *Confound:* 89 of the 183 days fall in February, May, August and November, 72 are Mondays (counted). Those are the Treasury's refunding months: long TLT until 12:55 is then long before the 13:00 auction, when dealers push it down.
- *Dirt:* 134 of 2,092 supplements come from filers who had their term sheet in the four days before and none today: yesterday's deal, filed late. Without them 169 days remain.
- *Repair:* drop those filers. Take out days with a 10- or 30-year auction. Match controls on weekday and month as well as SPY's volume. Main result is the dose: 0, 1, 2-3, 4 and more deals must rise in order; the trade is 4 or more.
- *Mine:* 1.5 at 1.4, 28 a year.

**ET-03 · The bell stops him: REPAIR, 6.**
- *Objection:* FL20 already owns the effect (10.1, t 3.0, with the *fund's* flow). TS4 is the unwelcome neighbour: weak day 1.7 (t 0.6), low made after 15:00 1.5 (t 0.3). If pressure into the bell were the cause, that row should be the best.
- *Repair:* wide form as main (124 nights). It must beat FL20's own-flow nights, not the average night. Add a free second prediction: on the same days the last half hour must fall (ET-12) *and* the night must give it back. On 58 of the 76 strict nights the day was already down over 0.5 sigma (counted), so both can be read on the same days.
- *Mine:* 7 at 2.4 (3.9 of it any night), 23 nights in two funds.

**ET-04 · He stops before the bell: REPAIR, 4.**
- *Objection:* this isn't the resident any more. With his own measure 22 events were left, so the talk changed to raw sweeps, which are price (0.72). "Flow stops" now means "SPY stopped rising", and fading a tired SPY has failed: TS24 -1.4, TS8 -0.7, TS11 in calm markets 0.4. With a persistence of 0.65 a silent half hour is more likely a pause than an end.
- *Repair:* hold price constant. Both arms need the same three half hours *and* SPY within 0.3 unit in the current one; arm one has flow under 0.1, arm two over 0.7. Only the difference counts, at least 3.
- *Mine:* 1 at 0.5, perhaps 25 a year.

**ET-05 · The gap has a judge: REPAIR, 4.**
- *Objection:* the gap adds a story, not information (TS5: 0.2, 0.7, 2.3, none significant), and the deciding cell has 102 days with a standard error of 4.5. The opposite story is as good: ignored flow met a patient, better informed seller. LL106 leans that way, TS37 in stocks the other way (3.1, t 2.5).
- *Repair:* make it the *bare* test of the area and run it first. 12:00, |E(10:00, 12:00)| over 1 (369 of 1,329 days, counted), follow in SPY to 15:58, gap ignored. Under 2, and 03, 04 and 12 lose their common reason.
- *Mine:* 0.5 at 0.5, 65 a year.

**ET-06 · Sold, not hedged: DROP, 2.**
- *Objection:* the sign can be turned round. The frightened holder hedges in *futures*, which we don't see. The arbitrageur buys them and sells the basket: stocks swept, fund quiet. That is exactly this trigger, and it is a hedge. Fund flow is also the poorer meter (correlation with SPY's move 0.53, members' 0.78, counted), so "quiet" is partly bad signing.
- *Mine:* 0 at 0.5.

**ET-07 · What the auction left behind: REPAIR, 5.**
- *Objection:* the known pattern is a dip before and a recovery after the sale (CF19, no row in the table). After weak demand that is the opposite sign; after strong demand the same. The rule mixes both.
- *Repair:* calendar of 10- and 30-year sales instead of a volume trigger. One module with CF19: always long after 13:05 as the control; then falls and rises separately. The story holds only if *falls* go on.
- *Mine:* 2 at 0.9, 24 a year. Event note.

**ET-08 · Quiet distance: REPAIR, 3.**
- *Objection:* the distance wasn't made quietly by a programme; it was made overnight. In the quiet group the *gap* is the median 63% (SPY), 72% (TLT), 85% (GLD) and 62% (HYG) of the move; in the loud group 40-50% (counted). So this is mostly gap against session. The nearest test has the wrong sign: smooth mornings followed in stocks -1.9 (t -2.4), TS43.
- *Also:* the trades are CO-03(c), TR-13 and MX-07.
- *Repair:* distance since the *open* over 1 unit, same variance split; run once as a label on those three trades, no trade of its own.
- *Mine:* 1.5 at 0.8, about 80 a year.

**ET-09 · Buy the ward: DROP, 3.**
- *Objection:* three members down 6% *and* healthy members down is what sector news looks like. The rule doesn't exclude it, and counts falls that came with the gap, which go on (PF45's control: -34). PF45 and FT32 earned *against* this fund, FL51 finds no return of funds to baskets, TS11 has t 1.4.
- *Mine:* 1.5 at 2.5.

**ET-10 · A jury of outsiders: REPAIR, 6.**
- *Support they missed:* TS21's variant "average name against SPY, last hour, 90 minutes" is almost this trade: 2.8, t 2.1, 644 trades, cost 1.1, 4 of 6 years. Its sister rows are weak (-0.7; LL80 1.4), so 2.8 is the best of a family.
- *What is really new:* the *reason*. If baskets move SPY, only non-members can tell.
- *Repair:* take TS21's event (beyond 2 deviations, every half hour 11:00-14:30, 90 minutes). Compute the gap twice: from outsiders, and from as many *members* of the same size, beta and industry. Trade where outsiders say it; the member jury must earn at least 2 less.
- *Mine:* 2.5 at 0.5, 80 a year.

**ET-11 · Adopted and orphaned: DROP, 3.**
- *Objection:* the authors expect 2 a side at 2-4.5. FL51 already gives the orphan side: zero. The adopted side has one known pocket, energy funds after USO's half hour to 14:30 (FL89 turned round, 8.9, t 2.8), and AF-05 owns it.
- *Use:* hand "parent explains over half" to AF-05 as a label.
- *Mine:* 1.5 at 3.

**ET-12 · The last half hour, with the owners: KEEP as a filter, 5.**
- *Objection:* days with owners are larger (1.30 against 1.0 sigma), and TS2 already grows with size (8.7 over two sigma) and VIX (14.2). Matching will take most of the difference away.
- *Addition:* match on VIX too. Read with ET-03. One run.
- *Mine:* 3.5 with, 2.5 without, at 0.7; 74 days, three funds, one bet.

**ET-13 · Dear funds replaced: REPAIR, 5.**
- *Objection:* half-hour correlation over 0.95 measures the market. Net of SPY the five banks track XLF at only 0.76 (2013) and 0.88 (2016), KRE and KBE 0.87 and 0.98, XHB and ITB 0.92 and 0.90. Even the raw 0.95 fails in 2013 for all three pairs. The error is 7.5 bp per half hour for the banks (counted). They cost about 2.8 (2013) and 1.8 (2017) against 5.1 and 4.0.
- *Repair:* criterion net of SPY, over 0.9, over the holding time of the trade. Leave BAC out, reweight.
- *Mine:* saves 1-2, earns nothing.

**ET-14 · One index position: DROP, 2.**
- *Objection:* the example hardly exists. Of ET-03's 76 nights only 2 have a long from the last half hour to keep; 58 have a *short*, which must be bought back anyway (counted). The rest is bookkeeping (CF37, FH-14).

---

## Order I would test

ET-05 bare (kills or feeds the family) · ET-01 · ET-02 · ET-10 · ET-03 with ET-12 on the same days · ET-07 with CF19 · ET-04, ET-08 as one-run labels. Five independent bets: blocks, deals, jury, residents, auction.

*Seen by accident:* CF19's rule text quotes a ten-year figure for its parent FL55 that includes 2018-2021. Not used here.
