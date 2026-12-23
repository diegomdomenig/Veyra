# Critique of area "w2_night": truth and novelty

*Independent critic, 2026-12-23. Gross bp, 2012-2017; "expected" is my guess. No store looks; counts on April-June 2015 and on 13F filers at the end of 2014.*

## Five objections to the whole list

1. **"Class" is defined wrongly.** The file says retail *trades over all trades*. DG's sort (`f77.retail_share`) and the store's column are retail *shares over signed volume*.
   Counted: at 12%, the file's definition leaves **1** name of the first 1,000; by volume it is about 50. Use `retail_share` everywhere.
2. **Six ideas are one family.** NI-03, 04, 05, 08, 09 and 11 are cuts of LW-01's nights. One table, one count of cuts.
3. **Kill lines finer than the error.** LW-01 scatters by some 105 bp a night and 315 to the next close; DG by some 500 a day. NI-01, 03, 07, 09, 10 and 12 can fail or pass by luck.
4. **Neighbours left out or not read:** NI-01's "knife catchers" is M-02's story; NI-04's nearest rule was tested and its story failed; NI-11 is the test side of EV20.
5. **LW-01 already leans against cause (a):** 12.0 over all ranks but 9.3 in ranks 1-1000, so the smaller names, which fewer analysts cover, earn *more*.

## Idea by idea

**NI-01 The first ten minutes name the buyer: repair, 7.** The best question here. Three faults.
(a) The premise "the public buys the fall at the bell" looks wrong: of 262 such name-days (gaps 2-9%, top class third, ranks 1-1000) retail was a net *buyer* in 09:30-09:40 in only 40%.
(b) 22 is too high. Places 11-20 of the gaps make 2, the cut at 9% removes the best depth, and half the gain is gone by ten.
(c) The two arms differ with an error near 14, against a line of 12.
*Repaired:* ranks 1-1500, top class third of the twenty deepest, *thirds* of net retail flow 09:31-09:40, no own-norm median. Beside it the same slope in the bottom class third, and the slope on non-retail flow (if that sorts as well, it is a large seller and not the public).
Expected 15 at 11; 400 a year.

**NI-02 The late fall in a public name: repair, 7.** By retail share the bought half goes from -1.0 to 10.9, the sold half from 8.1 to 5.3. Half the sum (reversal) rises 3.6 to 8.1; half the difference (these names simply rise at night) goes from -4.5 to +2.8.
So **about 60% of the slope looks like a night drift of the class**, not a late fall. And private market orders go to wholesalers, hardly into the closing auction.
And who came is not who owns: only about half of the days with a share over 12% belong to names whose usual share is that high.
*Repaired:* volume share; buys only; the 20-session class and today's share as a two by two. Two new controls: the same names bought at the close on ordinary nights, and on nights when the late move was *up*. Dead if the fill isn't 5 above the ordinary night of the same names.
In its favour: MS-06's fence hardly sorts TS88 (3.8 against 2.7), so this isn't the spread again. Expected 9 at 4; 200 a year.

**NI-03 The crowded day pays a day later: repair, 5.** Day two of 1,500 trades has an error of 8 for a hoped 5. The sign isn't fixed by what we know either: crowded evenings pay peers *more* (LK44 11.7 against 4.9), busy brokers less (LK45 5.7 against 11.7).
*Repaired:* no exit rule. One slope of LW-01's night and of its day two on the log number of reporters, inside industries, all 18,200 nights. Expected in the crowded cell 8 at 3.9; 250 a year.

**NI-04 The committee orders for half past nine: repair, 4.** "Under a third of the usual gain" is under 4 bp, measured with a last pre-market print that is off by far more. What is really selected is a night that went *against* the word, joined back towards yesterday. That is FH-08 with news.
FH-08 (no news) made 11.8 to the close, but gaps that went *with* the day made 34.3 when faded: gaps fade, whatever yesterday did. LW-01's whole half hour is worth 5.6, the cost of this trade 6.6.
*Repaired:* a column of LW-01: night at 09:25 in units of the name's normal night, in thirds, against the return from the opening auction to 10:30; the same thirds in no-word movers. A trade only if the word's lowest third beats theirs by 5. Expected 5 at 6.6; 500 a year.

**NI-05 Owners with a committee: drop, 3.** The measure isn't the story. By name, at the end of 2014, State Street, Bank of New York Mellon, BlackRock Institutional Trust, Norges Bank and Northern Trust hold **61%** of the value of all "banks, trusts, insurers and pensions" I could find.
Mostly index owners: the sort is PF34's. The clean rest is small against $8.3tn unknown. And committees that vote meet monthly; nothing says their orders are ready at 09:30 the next day.

**NI-06 Class or fence?: repair, 7.** The question is answered by a count. Within F444's nine cells (rebuilt roughly) the correlation of class (by volume) and fence is **-0.01**; high-class names are 54% of the cheap third and 52% of the dear one. Class can't be what the fence measures, so finding 9 is not "the public's names". (One quarter, all members: repeat it on the list's fills first.)
What is left: two unrelated sorts of our most precise parent.
*Repaired:* does class add to the fence? P5-01 without its retail part, buys and sells apart (NI-02's drift would lift buys and hurt sells), less the ordinary night of the same names. Dead if class adds under 3 over both sides together. Expected 11 at 3.4 in the corner; 2,400 a year. At 3 a side in thin auctions the cost is 6.9.

**NI-07 The sales desk calls tomorrow: drop, 2.** 98 events in 2017, an error of 9, a Benzinga stamp that isn't the broker's, an entry after the price has moved. EV126's in-session row (19.6 at 9.2, t 1.6) already holds most of it.

**NI-08 Yesterday evening's riser, sold for the night: drop, 2.** Found by cuts in EV61 (308 risers in six years), 70 a year, no borrow fee, a control that the pair itself withdrew. Lesson 7.

**NI-09 Leave at ten where ten is cheap: drop, 2.** Hopes for 1 bp net with an error near 4 on 2,100 trades. LW-01 pays less in large names; finding 11 says no.

**NI-10 The deep-gap short through day two: repair, 5.** No discovery, but it adds gross without a spread. Its parts come from different lists, and OF-02's -14 is names that fell *in the session*, not DG's gaps. The error of day two on some 2,300 trades is about 10, so a line at 8 decides nothing.
*Repaired:* DG's own trades, all of them: first night and day two as two columns, by class. Keep only if both are positive in the top third *and* above the twins'; report the worst 1% and return per unit of risk. Drop the lock. Expected 7 on half size at 0.5 (borrow unknown); 390 a year.

**NI-11 Nights with a note and nights without: repair, 6.** The right first test, but it can acquit notes falsely. The feed catches 28 per 100 while most covered names surely get one, so "without" is full of missed notes, and the two-thirds line passes under cause (a) as well.
*Repaired:* sort by something known *before* the night: names with no note in the feed for 24 months, against names whose last eight releases mostly got one, matched on size, class and move. (a) says about nothing in the first; (b) and (c) say equal. Report the note / no-note split beside it, by the note's direction. If uncovered names earn 8 or more, notes are dead.

**NI-12 Abroad was asleep: drop, 3.** Bold, but the story fits either sign: published work on index futures has foreign desks *reversing* the American close when Europe opens. LW-01 found no effect of the hour; EV147's minutes make 0.1-1.2 to the close. (In its favour: the file says EV137 was given back by the next close, but only SPY's was; the seven funds still had 15.0 of 17.9.) Fifteen days a year, error 4-5 for a hoped 6.

## What I'd run, in this order

1. **One LW-01 table:** NI-11 repaired, NI-03 as a slope, NI-04 as thirds, NI-08 and NI-09 as single lines.
2. **One class table for auction nights:** NI-02 and NI-06, always less the ordinary night of the same names. Print that night by class first; it may be the real finding.
3. **One DG table:** NI-01 and NI-10.

After this only NI-01 and NI-04 trade inside the session, below the third that the brief asks for.
