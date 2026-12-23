# w2_night: critique, lens PRACTICE

*2026-12-23. Independent critic. Own counts from parquet files, 2012-2017, no returns after an event. "Cost" is a round trip in bp.*

**Three faults that run through the file**
- **"Class" has two meanings.** The file defines it as retail *trades* over trades, ranked within size groups. DG's 67.6 used `retail_share`: retail *volume* over signed volume, ranked over all 2,000 names. NI-02's 12% and EV61's table use the *day's* volume share. Use DG's function everywhere, else the parents' numbers don't carry over.
- **12% is far beyond a top fifth.** The top fifth starts at a share of 6.6-9.2%; only 5-7% of names exceed 12%. Numbers seen above 12% can't be quoted for a top fifth (NI-08).
- **The top class third isn't a third of the gappers.** It holds 49% of my deep gaps, and DG's own means (-2.3 / 11.1 / 67.6 giving 36.0) need about half too. So NI-01 and NI-10 have more trades than stated.

## NI-01 The first ten minutes name the buyer: REPAIR, 8
- **Known in time:** yes. Retail flow lies in 5-minute buckets and excludes the auctions, so buckets 1 and 2 are enough. No one-minute build.
- **Count:** class names 2-9% down, ranks 1-1000: about 1,150 a year; net buying above its own median 560, about 500 after locks. The file says 270.
- **Cost:** 19 / 30 / 51% of them lie in ranks 1-200 / 201-500 / 501-1000. Half the morning spread times 1.75, plus auction and hedge: 10-11. Confirmed.
- **Gross:** 22 is high. Places 11-20 of the gap list make 2, the deepest gaps (65) are excluded, and part is gone by 09:41. I say 16.
- **Repair:** DG's class function; flow = retail buys less sells over their sum, buckets 1-2, at least 15 retail prints (counts are in `trade_buckets`); entry 09:41-09:43. Places 1-10 and 11-20 apart. Kill: buying less selling under 10 (error about 10).

## NI-02 The late fall in a public name: REPAIR, 7
- **Orders:** fine. 15:40 is before the cut-off (15:45 on NYSE until 2019), and a limit-on-close below the market fills only when dislocated. Buys, so no borrow.
- **Count:** 1,740 fills down on the day over 12%; without news since the last close **1,103, or 184 a year** (128-219), on 495 sessions, up to 30 on one day, not 290. The class and surge filters take more: about 150.
- **Practice:** some 25 orders (my estimate) rest each evening for less than one fill, and they fill together when the market drops after 15:40.
- **Gross:** top of a search after four looks. I say 10 at 3.8.
- **Repair:** class = 20-session volume share of 12% or more; surge = WC-02's `_private` over 3; the main table equal-weighted *by session*.

## NI-03 The crowded day pays a day later: REPAIR, 6
- **Rule and evidence differ.** The notes table counts *morning* reporters. The rule counts everybody since 16:00 yesterday, whose notes were written last night. As written, six or more gives about 900 trades a year, not 250. With today's reporters only it is about 430.
- **Hole:** 6.6% of the names have no industry code and would form one large "industry". Drop them.
- **Power:** day two in the crowded cell has an error of 5-6, so "dead under 5" decides nothing by itself.
- **Not cited:** EV68 (crowded release days, untested).
- **Repair:** crowd = results first known since 23:30, same known two-digit code; bins 1-2 / 3-5 / 6+ (over 10 leaves some 80 a year); compared with the same industry's quiet days. Decide on the slope of night and day two together. A free column of LW-01.

## NI-04 The committee orders for half past nine: DROP, 3
- **The debt is noise.** The usual gain is about 12 bp; a normal night of these names is 75-100. "Under a third of it" means "under +4 bp". In 2013 and 2016, 78% of the triggered nights stood *against* the word, by a median of 15 for all of them. It is a small overnight reversal.
- **Ceiling:** the whole debt is some 25 bp; earning 9 needs a third of it back in an hour. LW-01 adds only 0.6 from the open to the close.
- **Count:** only a third of word nights have a print after 08:00; about 480 trades a year (the file's 500 is right).
- Keep one line in LW-01's table: open to 10:30 by the night's return.

## NI-05 Owners with a committee: DROP, 3
- **The measure isn't the story.** The largest "trust and bank" names at the end of 2014 are BlackRock Institutional Trust ($626bn), BNY Mellon (382) and Northern Trust (331), index and custody money, then Bank of America and Deutsche, brokers. Those and two Canadian banks are over half of the $3.7tn my name search finds. State Street ($1,004bn) escapes the pattern.
- **Data fault:** one small adviser shows $701bn, a scale error. $8tn has no type.
- **Can't be coded** without asking: no word list, no rule for index houses.
- Expected top less bottom 2, not 5.

## NI-06 Class or fence?: REPAIR, 5
- **The count nearly answers it.** The upper class half holds 46% of the cheap third and 54% of the dear third (43,922 name-days, 2013 and 2015, F444's cells, all members, not only list names). To explain 4.7 bp through a shift of 9 points, the class halves would have to differ by some 50. The list makes 8 in all. The fence isn't the class.
- **What is left:** class as a second, additive sort.
- **Repair:** P5-01 in the dear third, without the retail part; class halves, buys and sells apart (TS88's sells have no slope). Trade dear and high class if it beats dear and low class by 3. About 2,600 a year, 11 at 3.4.

## NI-07 The sales desk calls tomorrow: DROP, 2
- 120 a year, falling to a fifth from 2012 to 2017; error 9 for a kill line of 7. The publication time is the feed's, not the broker's. Only a column of a rating table.

## NI-08 Yesterday evening's riser, sold for the night: DROP, 3
- **Count and gross come from different rules.** A top fifth gives about 160 a year before the surge filter; the stated 70 and the -12 belong to shares over 12%. At the top fifth's edge (6.6-9%) EV61's risers make -3. Honest gross 5.
- **Cost:** 4.4 before borrow, in public names just after results, where loans are dear. No fee is known before 2018. Below cost. Keep the cut in LW-01's evening group.

## NI-09 Leave at ten where ten is cheap: REPAIR, 4
- Count right (281 releases a year in ranks 1-200, about 340 with calls). Extra cost 1.5-2.5, right.
- 3 for 2 earns 1, with an error above 2: it can't be shown.
- **Repair:** nothing to build. Cut the already priced "out at 10:00" by rank, matched with the same names' open. Use it if ranks 1-200 add over 4.

## NI-10 The deep-gap short through day two: REPAIR, 5
- **"For 0" is wrong.** A short closed the same day normally pays no borrow; one held overnight does, three days' worth over a weekend. For hard names at 5-50% a year that is 1.4-14 bp a night.
- **Count:** about 580 a year, not 390.
- **Gross:** on half size 9 at best. I say 7, less 1-5 of borrow.
- **Repair:** price the *full* size as an increment (day one's close to day two's close), split into night and day, with 25% a year as a second borrow rate. Dead under 12 on full size.

## NI-11 Nights with a note and nights without: KEEP, 7
- Cheap, and it decides how NI-03 is read.
- **Power:** 5-6,000 word nights in two years, about 1,600 with a note; error of the difference about 3. Enough for a gap of 10, not for ratios of one third and two thirds. Read the difference.
- **Traps:** notes follow large moves and covered names, and an overnight move can cause the note. Main sample: names with ten parsed notes in the past year; show notes that came before and after 20:00 apart.

## NI-12 Abroad was asleep: DROP, 2
- **"Data: have" is wrong.** Treasury auction dates aren't in our macro tables (searched; F440 says the same). Without them 48 minutes days remain, about 4 trades a year after the filter.
- With them, the forecast (6) hardly beats the error (4-5). Statement days gave SPY 1.0 to the next close, and minutes gave nothing in the session (EV147). The test can't decide.

## Order I would test
NI-11, NI-01, NI-02, then NI-03 and NI-09 as columns of LW-01, NI-10 as a column of DG, NI-06. Only NI-01 trades inside the day on a new trigger.
