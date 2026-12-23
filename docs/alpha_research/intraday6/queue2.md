# Round 6, second wave: what is tested, and how

Six pairs wrote 61 ideas from the 2012-2017 results of the first wave; two critics judged each (`talks/w2_*/theses.md`, `critique_truth.md`, `critique_practice.md`). Seventeen go on.
Read `testing_brief.md` first: it holds unchanged. For each idea read the thesis *and* both critiques; where this page rules, this page wins.

**Rules for all.** 2012-2017 only (`r5_run early`). Forecast, control and kill line are written down before pricing. At most one repair an idea, from its story. Most of these ideas come out of
2012-2017 numbers, so those years can't confirm them: say so, and set a bar that means something for later years. A module's `VARIANTS` holds only what is alive with its controls; `PRICED` holds all.
Leave out months, names or cells only for a reason that was known beforehand. **Memory:** every script that loads more than a few columns goes through the queue (`slot.py`); one-off scripts are stopped
at 6 GB. Never `join_where` on dates alone; join on names first, year by year.

## F457, falls (4)

- **CH-01, the resting bid with its own fund as ruler.** PX-06's touches (as F404), two by two: ruler (sector fund, own industry fund) by hedge (the same two). The ruler is judged at equal hedge only, and against an old-ruler bid moved down to the
  same fill rate; filled less unfilled is read without the cap. Alive if the new ruler adds 5 bp a fill at an equal fill rate and net per dollar used doesn't fall.
- **ST-08, crowd falls: the name or the market?** The same PF45 trades under three hedges (sector fund; own fund; own fund and IWM fitted jointly on 60 sessions), crowd and lonely days apart, main reading without the three largest days. It is
  the market if the better hedge takes 10 or more from crowd days and under 5 from lonely ones. A test, no trade.
- **CH-02, the silent riser's night.** Judge the night leg alone on the wide pool: silent names of ranks 1-1500 up 5% and two deviations since the open at 15:40, sold from closing auction to opening auction, own fund; control: equal risers with an item.
  LD-12 keeps its shorts over night only if the pool pays 4 or more, and 4 more than the control. Fridays apart.
- **BL-02, one ticket through the first night.** The in-session trades on calls and insider forms (EA-01, EA-07, NW-01) decide at 15:40: they stay for the opening auction only if the day's move is over one deviation our way and two thirds of the event's move still stand;
  insider purchases always stay. Reported: the added night alone. Dead under 5. It is partly LW-01, so report the shared name-days too.

## F458, gaps and who trades the name (4)

- **ST-02, nobody to catch it.** Why do deep gaps go on falling only in names with much retail trading? Rival marks: retail share, number and share of institutional holders, turnover, **and borrow** (published fails over shares, off-exchange short share).
  Decide on the *twenty* deepest gaps, thirds of trades inside size groups with last year's cuts, only trades on which all marks exist; confirm on the five deepest. A mark wins only if it holds inside thirds of every other mark and in both halves of the years.
  If the borrow mark wins, write plainly that it is a fee and not a trade.
- **NI-01, the first ten minutes name the buyer.** Same trades, ranks 1-1500, class by F453's own retail function. Thirds of net retail flow in 5-minute buckets 1 and 2 (at least 15 retail prints), short 09:41-09:43, out in the closing auction; the same slope in the
  bottom class and for non-retail flow. Places 1-10 and 11-20 apart. Dead if buying less selling is under 10. If non-retail flow sorts as well, the cause is one large seller.
- **CR-04, arm (a) only.** Over 3% of a day's volume before the bell, no item of its own, gap up, no takeover story, not up 8% yesterday: sold open to close. All three crowds, a column for names in a multi-stock article. Dead if not 12 above the silent
  cell and 12 above fund names at equal volume. Assume 10 bp of borrow when you judge it.
- **BL-03, the company at the counter.** Truth critic's form: the same names in the 90 days after an at-the-market programme is filed against the 90 days before, short open to close, no gap needed, matched on the 60-day return. Dead under 6. The table of growers only if this passes.

## F459, the night after the word (4)

One family on LW-01's trades: three questions to the same nights, counted as one.

- **NI-11, are the notes the cause?** (test) Sort by what is known before the night: names without a parsed note for 24 months against names with at least ten in the past year, matched on size, class and move. Read the difference. The notes are dead as a cause if uncovered names earn 8 or more.
- **NI-03, the crowded day.** One slope of the night and of day two on the log number of same-industry reporters, inside industries, over all nights. No exit rule unless the night falls *and* day two rises.
- **CR-02, the last sixteen minutes.** First only cuts of LW-01's trades by the 15:44-15:59 move and by the print, in units of the name. Only if the third that ran furthest earns under 4: a *second* unit by limit-on-close at the 15:43 price, judged alone (10 gross, 4 above the same
  order in names without an item). LW-01's own unit stays at the market.
- **NI-02, the late fall in a public name.** Buys only; class = retail share of *volume* over 20 sessions, 12% or more; surge as in WC-02; limit-on-close 2.5 units under the 15:40 price; ranks 1-1000. Controls: the same names bought at the close on ordinary nights, and on nights when the late move
  was up. Dead if the fill isn't 5 above the ordinary night of the same names. Expect about 200 fills a year.

## F460, one o'clock and the analysts (3 and a ruler)

- **DO-04, nobody carries it over tonight's bell.** 13:00 stretches (PF23's score) in evening reporters whose date is public by noon (schedule stories published before 12:00; filter own items on `events.parquet`, not on lists). Ranks 1-600 main, 601-1000 apart;
  next-morning reporters apart; the next open as a column. Judge the excess over the same names ten sessions earlier, with the dose by the usual results move. *Fix the sign beforehand.*
- **DO-05, the free exit.** NE60, PF12 and LK48 only, names without an item, positions stretched our way at 13:00 leave then: the paired difference to the closing auction, hedge on both sides. Controls: unstretched positions sold at 13:00; PF23's tail in names nobody holds. If the
  latter equals it, file it as a netting rule.
- **DO-10** (ruler, no trade): the residual since the open split into open-12:30 and 12:30-13:00, each in its own deviations. One table.
- **CR-01, one analyst, two crowds.** Decide on same broker, same direction, same calendar week, household against fund name, matched on the gap in own units; the same-morning groups as the pure test. The same statistic with volatility, size, news count and volume before the bell: dead if the crowd
  isn't the best of the five, or under 12 a pair.
- **CR-06, one print by the clients.** Fund names, equal gaps on equally silent mornings with and without a rating, same opening order: dead if rating less none is under 5. Downgrades bought are the main, upgrades apart.

## F461, bound by the rule (4)

- **ST-03, how many gates open.** M-01's locked *less never-locked* (lows of -8 to -10%) in four cells by the number of names freed that morning. Only that difference, 15 larger on mornings with one to eight names, speaks for the law. Orders of 5% of the opening auction.
- **ST-04, the lock without a reason.** One-point bins of the low from -7 to -13% on names that came back, those that opened at or under -10% left out, matched on the rebound: is there a step at -10%, on T+1 (later touches left in) and on T+2? Fix one sign beforehand.
- **ST-01, the morning after the bid.** UD-03 exactly, for deals of age 1 to 3, veto only if the last pre-market price is more than 1% under yesterday's close or on an 8-K item 1.02. Session 1 against fills of age 11 and more. Count first; it may be too few.
- **BL-01, one gap, two kinds of owner.** As a measurement on opening prints, declared not tradable: pairs of one industry that gap alike by 1.5% without news, household name against institutions' name, open to close, less the mean of the same pair over its ten nearest quiet mornings, one vote per
  industry and morning, gaps up and down apart. Dead under 8. The 09:25 rule beside it without its own kill.

**Not now:** NI-06 (a count already answers it), ST-07, CH-03 to CH-10, CR-03, CR-05, CR-07 to CR-10, DO-01 to DO-03, DO-06 to DO-09, BL-04 to BL-08, NI-04, NI-05, NI-07 to NI-10, NI-12, ST-05, ST-06, ST-09 to ST-11. All stay in the talks.
