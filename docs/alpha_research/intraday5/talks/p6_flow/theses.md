# Pair p6_flow: retail trading and order flow. Nine theses

**Read this first.**
- We tried 48 variants in 8 probes (all used). The best one, F-01, was found with the **opposite sign** to the one both of
  us had predicted (probe 7, t 3.0). Probe 8 then showed its structure, but on the *same events and years*. Its t of 2.9 is
  not a second piece of evidence. F-02's gap is 1.8 standard errors and was chosen after a first look.
- We do not know why F-01 works. Our story (a run is the mirror of an institution's order) lost its main evidence in turn 19.
- All probe numbers are 2012-2017, gross basis points per trade. "w/o 6" is the mean without the six best days. "Counts"
  are flows and same-day prices, mostly for 2014 and 2016. No return of 2018-2021 was looked at for a new idea. Tables of
  rounds 3 and 4 (2012-2021) are quoted by thesis id.

**Definitions used below**
- *Retail net* of a window = (retail buys - retail sells) / (retail buys + retail sells), shares, off-exchange prints signed
  by the sub-penny rule. *By count* = the same with numbers of prints.
- *Early closes* are left out everywhere. Signals at 15:40 use flow up to 15:40; the order goes into the closing auction.
  The NYSE cut-off was 15:45 until March 2019, so five minutes are left to compute and send.
- **Tick-pilot rule, for every thesis that uses retail marks (none of our probes had it):** a name takes part only while
  its 20-day retail share of trades is between 0.5 and 2 times its 250-day average, with at least 40 retail prints a day.
  From October 2016 to September 2018 about 1,200 small caps traded in nickel ticks and many lost their marks: in ranks
  1501-2000, 20% of the names fell under 0.3 of their earlier retail share (0.2% in the months before).
- **Never compute "the rest" as signed volume less retail.** The total is signed by the tick rule, retail by the sub-penny
  rule; the difference moves against retail by arithmetic. Use sweeps or other on-exchange flow.

---

## F-01 The finished run: after eight days on one side the public stops, and the stock goes its way

**Story.** The public buys (or sells) the same stock for eight sessions, in many orders of normal size, without looking at
the price. While it lasts nothing is paid. When it stops, the price moves to the side the public had been on, for days. Who
is on the other side is **open**. Three readings: somebody's patient order has ended and its pressure fades; the public is
right on average, as Kaniel, Saar and Titman found over a month; plain reversal of the drift during the run. The controls
separate them. If it lasts, it is because retail flow is used as a *level*, and here the event is that something no
longer happens.

**Rule.** Ranks 1-2000. For each name: mean and deviation of the full-day retail net over the 240 sessions *before* the
last eight (at least 100 valid). A run: all eight of the last eight sessions on the same side of that mean, and their average
beyond 1 deviation. At 15:40 today's retail net (since 09:30) is on the **other** side of the mean: the run has broken. Trade
**with the old side** in today's closing auction, SPY hedge, out in the closing auction three sessions later.

**Controls that would refute it**
1. *The same eight-day price drift, same size group, no run* (nearest: TS95, five-day reversal: 0.7 by day, -0.5 at night). If it
   pays as much, this is reversal. Against that: the average drift in a run is only 0.13-0.17 deviations against retail.
2. *One day on one side beyond a deviation (the day before on the other), then a break, in two legs* (close to open, open to close). From close to close it
   is 0.1 on 171,405 trades, but "against retail's latest side by day, with it at night" is a known clock that could hide
   two opposite halves in that zero. It could explain the day leg of 5.6, not the night of +1.5 (derived, 7.1 less 5.6) nor the growth to 12.6.
3. *The ladder*: runs of 4, 6, 8, 10, 12 days. If 6 and 10 earn nothing, eight was ours and not the market's.

**Variants**
- (a) The break is confirmed by **count**: the count net is also on the other side of its own mean, built from the same 240
  sessions. 65% / 62% of breaks. In the rest the old side returns next day almost as often as in an unbroken run (0.70 / 0.67
  by count, against 0.72 / 0.69), so they should earn about zero and the true ones 19 instead of 12.6.
- (b) Split by the price during the run: against the old side or with it (54% / 52% are against). Fading pressure
  puts all the gain in the first half. If both halves earn the same, that story is dead and the trade remains.
- (c) The ladder above, and holds of 1, 3 and 5 sessions.
- (d) Crowd temperament (F-02): leaning, middle, chasing. **Do not trade a short leg in chasing crowds**; only show the split.

**Expected** 6-9 gross (shrunk from 12.6), cost 4.0. **Throw it out** if the exact rule earns under 4 on 2018-2021. That
test is weak: with about 5,000 breaks the noise is near 5, so a true 12.6 fails about once in 17 and a true zero passes about
once in five. A pass therefore needs the ladder and control 2 as well.
**Capacity.** Closing auctions; median rank about 900. The engine filled 0.84 of the $25,000 ticket. About 1,300 trades a year.
**Data.** Have. Counts are in `trade_buckets`.
**Where from.** The talk. B's missing buyer (2, idea 8) and A's abandoned favourite (1, A7) became one trigger in turn 10; the
sign came from probe 7 (11); hold and controls 12; count split 17; controls 15 and 20.

| Probe | Trades | Gross | t | Cost | w/o 6 | 2012-2017 |
|---|---|---|---|---|---|---|
| close to close (sign turned) | 7,783 | 7.1 | 3.0 | 3.7 | not known | 1, 7, 5, 12, 7, 9 |
| **3 sessions** | 7,788 | **12.6** | 2.9 | 4.0 | 9.4 | 10, 9, 4, 23, 19, 14 |
| next open to close | 7,659 | 5.6 | 2.6 | 3.6 | 3.7 | 1, 5, 2, 14, 12, 0 |
| run unbroken, with the old side (sign turned) | 21,295 | 0.2 | 0.1 | 3.5 | not known | 2, 1, -3, 1, 2, -1 |
| one day, then a break (control) | 171,405 | 0.1 | 0.2 | 2.9 | -0.2 | |

Longs 13.3 and shorts 12.1 over three sessions. 2015 and 2016 carry much of it; without them it is about 9.
The close-to-close trade was run against the old side (-7.1; -8.4 without that
side's six best days). Its w/o-6 figure for the side we trade was never computed: the log's 8.4 is not it. Counts: persistence of
the side is 0.81 / 0.76 after eight days; reaction to price explains 2% of a run; breaks do not cluster by sector; known sellers
(at-the-market programmes) and buyers (buybacks) hardly show in runs, which speaks against the order story.
**Nearest tested.** PF12 (three days of one-sided flow, still running; its retail control -3.9 open to close), TS67 (flow
turning within the day, -0.9), FL84 (end of a child-order clock, 0.2). None waits for a retail run to end.

---

## F-02 Fade the three-deviation move where the crowd chases

**Story.** In some stocks the public buys rises and sells falls; in others it leans against them. Where it chases, it adds
to every push, and a move without news goes too far. The other side is the crowd itself. The trait is stable and slow, and one
has to look for it: nobody publishes it.

**Rule.** Ranks 1-1000, price over $10. *Temperament*: slope of the full-day retail net on the day's return in daily
deviations (cut at 4), over 250 sessions, at least 100, known the evening before. Terciles **within groups of 200 ranks**; the top
third chases. Trigger: from 09:50 to 14:55, the first 5-minute close more than 3 daily deviations from yesterday's close, in a
name that opened less than 1.5 deviations that way, no news. Five minutes later trade against the move, own sector ETF
at its beta, out at the close.

**Controls.** The leaning third, same move. Terciles of *price* and of *spread* within the size groups in place of the slope
(rank correlation of the slope with price 0.25): if they sort as well, this is a cost and liquidity trait. Past reversal of
the name (TS66, 2.8) as a rival sort.

**Variants.** (a) Falls and rises apart. (b) Slope by *count* of prints. (c) 2.5 and 4 deviations. (d) Slope as a number inside
a model of all no-news fades, not a cut.

**Expected** 12-15 gross, cost 8.2. **Capacity.** Good: ranks 1-1000, 0.94 of the ticket filled; about 520 trades a year.
**Data.** Have; the tick-pilot rule matters here (false slopes).
**Where from.** The talk: B's trait (2, idea 3), found again by A in the split of probe 5 (9), confirmed on both sides (10),
attacked as size (11), held within size (12).

| Probe | Trades | Gross | t | Cost | w/o 6 | 2012-2017 |
|---|---|---|---|---|---|---|
| **chasing, within size, both sides** (falls 22.4, rises 21.2) | 3,129 | **22.0** | 5.1 | 8.2 | 16.4 | 25, 35, 36, 22, 12, 6 |
| leaning, within size, both sides (falls 13.8, rises 9.1) | 2,785 | 11.7 | 3.1 | 8.0 | 7.4 | 22, 19, 16, 1, 21, -1 |
| down, chasing / leaning (not within size) | 1,583 / 1,642 | 24.9 / 15.2 | 3.7 / 2.7 | 8.6 / 7.6 | 15.8 / 7.7 | |
| up, chasing / leaning (not within size) | 1,018 / 1,275 | 18.8 / 8.1 | 3.5 / 2.1 | 8.8 / 7.9 | 13.6 / 4.5 | |

The gain fades over the years (36 in 2014, 6 in 2017, below its cost). Chasing beats leaning in 5 of 6 years. The *follow* half of the idea is dead: NE68 57 leaning against 74
chasing, peer score 24.6 against 29.8. Stability of the slope: half-year 0.35-0.42, year to year 0.45 and 0.32.
**Nearest tested.** PF45 (down 8% without news, 44.6; its mirror 11.4), TS66 (sorted on past reversal, 2.8).

---

## F-03 The dealers' run that ends

**Story.** Dealers sell short to fill a patient buyer, so a *high* off-exchange short share for eight days suggests that
someone is being filled; a *low* one suggests a patient seller. When it ends, the price loses that support. The other side is
whoever follows the drift he made. It may last because everybody reads the short share as a bearish *level*.

**Rule.** Ranks 1-2000. Short volume over total volume (FINRA, daily, off exchange) less the mean of the 240 sessions before
the last eight, in deviations. A run: eight sessions on one side, mean beyond 1 deviation. On day *d* the share is on the other
side; published in the evening. Next opening auction: **high run ended: short; low run ended: long**. SPY hedge, out at the
close of the third session. The direction is fixed here, before any test.

**Controls.** *The same eight-day drift without a run* decides this thesis: runs drift +0.38 / +0.29 deviations (high) and
-0.97 / -0.24 (low), so plain reversal could be all of it. Second: the run goes on. Third: a one-day deviation that ends.

**Variants.** (a) Entry at the next *close*, to see how much the opening takes. (b) Ladder 4, 6, 8, 10, 12. (c) Short share beyond
the part explained by retail buying (as FT21). (d) High and low runs apart.

**Expected** 5 gross, a guess and not a measurement; cost about 4. Part is gone when it is published: the price moved -0.20 / -0.06
(high) and +0.16 / +0.06 (low) deviations on the day of the break.
**Capacity.** Opening auctions: 5% is about $90,000 in ranks 1-500, $18,000 in 501-1000, $6,000 in 1001-2000. Several thousand
breaks a year (13,000-16,000 run days a year on each side, 0.80-0.83 persistence), so ranks 1-1000 are enough.
**Data.** Have. **Not probed.**
**Where from.** The talk: B's mirror principle (12), counted by A (13), direction fixed in 19, deciding control by B in 20.
**Nearest tested.** FT21 (short share beyond retail buying as a level, 3.4 to the next close), PF40, FT22. None uses runs or
their end. It overlaps with F-01 in 1-1.4% of cases, so it is a separate trade.

---

## F-04 Retail nights, signed by the number of orders

**Story.** "Retail" is two groups. Many small orders on one side are a public: it comes back the next day (0.66 / 0.64 on the
same side). A few large tickets have no memory (0.49 / 0.50). Every retail thesis so far signed by *volume* and mixed them. The
night gain on retail's side (PF49, 4.2) should belong to the public, whose next orders meet in the opening auction. The other side
is whoever must supply the auction. The basic effect is widely known; the split may not be.

**Rule.** Ranks 1-2000, at least 40 retail prints by 15:40. Count net and volume net since the open, each in deviations from
its own 250 sessions. At 15:40 take the 2% highest and 2% lowest by **count**: long and short in the closing auction, SPY hedge at
the overnight beta, out in the next opening auction.

**Controls.** *Volume-only* names (volume net beyond 1.5, count net under 0.5): should earn zero. If they earn as much as
count-only names, retail is one thing and this is empty.

**Variants.** (a) **The two disagree** (each beyond 0.75, opposite signs; 4,315 / 7,892 a year): with the side of the many. Never
formed. (b) Count-only names (5,588 / 9,298 a year). (c) The day's largest half-hour move splits the session: count net built up
*before* it (blind) against *after* it (led); attention should pay only the second. (d) Retail over 10% of volume (PF49: 6.8).

**Expected** 6 by count, 0 by volume only; cost 2.9. **Capacity.** Entry at the close good, exit in the opening auction is the limit
(figures in F-03). **Data.** Have (`retail_buy_n`, `retail_sell_n`). **Not probed**; counts only.
**Where from.** The talk: print sizes in turn 17 (A), the two groups in 18 (B); early and late from 16 (B) and 17 (A), merged in 20.
**Related probe.** Probe 1, night, own return of the stock: up and bought +10.6 and down and sold -11.8 (known, PF39), down and bought +2.3
(t 0.9, 7,615), up and sold -5.1 (t 2.4, 8,020). Additive: retail's side is worth about 7.5 a night, the day's direction 3.8.
In 33 ETFs retail's side is worth 0.1 (6,429).
**Nearest tested.** PF49 (by volume, 4.2, t 7.6), PF39 (frenzies, 19.8).

---

## F-05 Silence at the high

**Story.** A stock runs, everybody comes, then everybody stops trading, and the price stays up. Nobody who owns it wants
to sell there. PF14 *shorted* this and its control lost 9.2 (t -3.8, 0 of 10 years). The other side is the short who
expects the fall once the buyers are gone.

**Rule.** *By day:* ranks 1-500, from 11:30 to 15:00: up over 2 daily deviations; the 15-minute rate of all trades was over 8
times its norm and is now under 30% of its peak; price in the top quarter of the day's range. Buy at the market, sector hedge, out in
the closing auction. *By night:* ranks 1-2000, the same state **still true at 15:40**: buy in the closing auction, out in the next
opening auction.

**Controls.** The same fall in the trade rate with the price *back in the middle* of the range must not pay. For the night:
the same rise and position in the range with trading still busy.

**Variants.** (a) News and no news. (b) Peak over 5 and over 12 times. (c) The mirror at the low, sold (PF14's mirror used retail
counts only). (d) Night exit at the close of the next day.

**Expected** 6-9 by day at a cost of 6-7: thin. By night unknown sign and size; cost about 5. The weak spot: by size the known number is
9.0, **0.9**, 13.8 (ranks 1-500, 501-1000, 1001-2000), and the hole in the middle is unexplained. The average cost was 13.3.
**Capacity.** Good by day in ranks 1-500. **Data.** Have. **Not probed.**
**Where from.** B's opening (2, idea 4); restricted and given its control in 16 and 17; the night clock from 18. A resting buy
order was proposed (17) and dropped (18, 19): it fills when somebody does sell.
**Nearest tested.** PF14's control, sign turned.

---

## F-06 The large ticket without a public

**Story.** Some days retail-marked volume is far to one side while the number of orders is normal: a few large tickets sent
through a wholesaler, no crowd. Somebody chose to trade once, in size. Is he right? He is better off or better informed than the
crowd, or he is an institution's programme with sub-penny fills. The other side is the wholesaler, who has long since hedged.

**Rule.** Ranks 1-2000, at least 40 retail prints. At 15:40 the volume net is beyond 1.5 of its own deviations (250 sessions) and the
count net is under 0.5. **With the ticket's side** in the closing auction, SPY hedge, out at the close three sessions later.

**Controls.** *Count-only* names at the same threshold. And the same days where one single 5-minute bucket does not
dominate: if the effect is the ticket, it needs the ticket.

**Variants.** (a) Out at the next open (this is F-04's control; there it should be zero). (b) Day return under 1 deviation, so
that he did not chase. (c) Average print over 3 times the name's normal. (d) Five sessions.

**Expected** 0-5, sign less certain than in any other thesis here; cost 4. **Capacity.** Closing auctions. 7,685 / 11,103 name-days a
year. **Data.** Have. **Not probed.** Its former argument, that it "faces the rest of the tape head on", was the sign error of turn
19 and must not be used.
**Where from.** The talk: count of turn 18 (B), thesis by B in 20.
**Nearest tested.** TS76 (*against* retail buying 5 times normal: 1.6 after 3 sessions, 11.4 after 5, t 0.8), PF49. Both by volume, crowd and ticket mixed.

---

## F-07 The faller that retail sells: a tilt on PF45

**First line: the gap between fallers sold and bought by retail shrinks as the sample gets cleaner: 38 at 8% down, 13 at 5%, 6 at
three deviations.** This is a tilt, not a trade of its own.

**Story.** A frightened public sells steadily through a fall without news; buyers of the last hours of the day are paid for standing
there. In a *steady* sale it comes back; a *sudden* burst at a broken level goes on (-4.5).

**Rule.** PF45's trade (down in the session, no news, long to the close, sector hedge). Weight 1.5 when retail net since the open is under
-0.05, weight 0.5 when over +0.05. Trigger in deviations: 3 down, opened less than 1.5 down, ranks 1-1000. Always out at the close.

**Controls.** Equal weights. The split by sweeps instead of retail (38.1 against 33.7 at 8%: nothing). Not "the rest sold": that measure
is faulty.

**Variants.** (a) By count. (b) Together with F-02's chasing third. (c) 8% and 5% down.

**Expected** +2 to +4 over PF45's equal weights; cost 8.0 in deviations, 12.4 at 5%. **Capacity.** As PF45. **Data.** Have.
**Where from.** B's opening (2, idea 10), sharpened by A in 5; cut down to a tilt in 9 and 20.

| Probe | Retail sold | Retail bought |
|---|---|---|
| 8% down | **64.5** (t 3.4, 966; w/o 6: 34.7) | 26.7 (2.5, 1,037) |
| 5% down | 21.5 (3.9, 6,126) | 8.5 (2.1, 5,954; 2017: -17) |
| 3 deviations down | 22.1 (3.8, 2,535; 2017: -1) | 16.0 (2.9, 2,010) |

**Nearest tested.** PF45 (44.6), CF25 (retail sells 4 times normal, then calm: 8.3, t 1.0).

---

## F-08 The live run in two legs

**Story.** While a run lasts, standing against it from close to close earns nothing (-0.2 on 21,295 trades). Known retail numbers
point both ways: with three days of one-sided retail flow, open to close, -3.9; retail's side at night, +4.2. The zero may be two
halves with opposite signs: the price goes against the public while others work, and with it when only the public's orders wait.
The only reason left for it is this clock; the "pressure of an order" behind it fell in turn 19.

**Rule.** Ranks 1-2000, retail run by **count**, unbroken as of last night (as F-01, with 3-4 days or 8). *Day:* against
the public's side from the opening to the closing auction. *Night:* with it, from the closing to the opening auction. On the
break: stop, and F-01 takes over.

**Controls.** The same two legs after a one-day imbalance of the same size, and after three days one-sided *by volume only*. If the legs of
a live run are no larger, there is only the clock and no run. This table is also control 2 of F-01, so it has to be made anyway.

**Variants.** (a) 3-4 days ("the young run"). (b) 8 days. (c) Day leg alone. (d) Ranks 1-1000.

**Expected** 4-5 a leg, cost about 3 a leg: hardly anything is left. The whole profit has to come from two auctions a day in small names
(median rank 840-900). **Capacity.** Poor: opening auctions there take $6,000-18,000. **Data.** Have. **Not probed** in legs.
**Where from.** The talk: B in 14, put down by B as a diagnosis in 16, the young run by B in 18, merged by A in 19.
**Nearest tested.** PF12's control (three days of retail by volume, open to close, -3.9, t -4.9), PF49 for the night.

---

## F-09 The wholesaler's price improvement (to build)

**Story.** The fourth decimal of a retail print is the improvement the wholesaler gives. If he wants stock, he should improve
sellers more than buyers. The gap would be a quote of his inventory, given away in every print.

**Rule.** Per name and day to 15:40: volume-weighted improvement on retail buys less that on retail sells, in tenths of a cent, less its own 60-session
mean, in deviations. The 2% where sellers are improved most: he wants stock. Long from the closing to the next opening auction; the
other 2% short. SPY hedge.

**Control.** The same sort on retail net alone (PF49), and improvement after removing what retail net explains. If the improvement never moves
with imbalance, it is set by contract and the thesis is dead **before any return is looked at**.

**Variants.** (a) As a filter of F-04. (b) Open to close the next day. (c) At the end of a run (F-01).

**Expected** We promise nothing: A would not put money on it as a trade. **Cost** 2.9. **Capacity.** As F-04.
**Data.** **To build:** one more pass over the trade files we already have access to; no purchase. The pass is worth it without the trade: storing
each print's sign by *both* rules repairs the error of turn 19, print sizes separate programmes from people, and tick-pilot names can be marked.
**Where from.** A's opening (A9); kept in 16 and 17. **Nearest tested.** None; PF49 is the closest use of the same prints.

---

# Rejected

| Idea | Turn | Why |
|---|---|---|
| Position turns at the bell: frenzy shorted next day, panic bought | 1 | probe 1: 6.1 (t 1.3, all from 2012 and 2014) and -1.4 |
| Dealers stuck short overnight; the unexplained rise | 3 | rest bought 11.5, rest sold 9.8: no difference. The split uses the faulty "rest", so less certain than we wrote; the zero in ETFs supports it |
| Slow transfer between retail and institutions | 4 | built on the faulty "rest"; the seller did not come back on day two |
| First disappointment after a frenzy | 5 | 6.8 (t 0.6), -3.2 without six days |
| Fallers made by sweeps | 5 | 38.1 against 33.7 |
| Against retail by day, with it at night, as a law after large moves | 6 | mirror refutes it: risers bought by retail fade 16.1, sold 28.8 |
| The flip: faller sold short from the close to the open | 6 | 24.1 (t 1.8), 3.0 without six days |
| Stop run | 6 | -4.5, negative in six of six years |
| Surrender point of a crowd | 7 | 13.5, between its two controls (21.5 and 5.4): a dose, no turning point |
| Retail as a detector of hidden news | 7 | AUC 0.80 against 0.81 for all other volume; side 0.48-0.55 |
| Graph of common owners, by net or by bursts; what the frenzy is paid with | 2, 7, 8 | links are noise (0.01 from one year to the next) |
| Retail in ETFs, fallers and nights | 8 | -1.2 against -4.2; night 0.1 |
| Sold against the crowd's habit | 8 | wrong sign: 14.7 against 26.2 |
| Temperament as a switch to *follow* | 9 | NE68 and the peer score both favour the chasing crowd |
| Flow or temperament as judge between two linked legs | 9, 10 | 8.5 against 10.2, below LK64 by volume (11.3) |
| Missing sweep buyer | 2 | the side repeats at only 0.70 even after 8 days |
| Map of who leans (blocks, dark, odd lots) | 10 | tick-rule signs build the answer in; ends in the smallest names |
| Order's remainder priced in advance (drift times days left) | 12 | gain grows after the break is known; built on the order story |
| Live orders in other people's news (peer score) | 12 | a retail run covers about 600 trades in ten years; with short share the noise of the gap is 14 |
| Orders with an owner on record (at-the-market, buybacks) | 13 | 16-18 breaks a year; no step before the blackout |
| "Wait while the seller is live" as an execution rule | 13 | kept days cost nothing, so waiting gains nothing |
| Finished run measured against linked peers | 14 | 43 / 38 clean breaks a year; peers read the pressure worse than the stock's own drift |
| Closing auction as a mirror | 14 | the side repeats at 0.575 |
| Short leg after a run in a chasing crowd | 15 | opposite sign on a third of a table; both kinds of run are the same process |
| Resting buy order in the silence | 17 | fills in the counterexamples |
| Extreme retail days in SPY | 1 | about 150 nights in six years: cannot be decided |
| Trapped buyers, break-even price, flow surprise, longer nights, dark share without retail, evening follow, retail as a filter for orders at the open | 1, 2 | not refuted, not probed: a good quant has them. Dark without retail (split of LK68, 8.1) is the first to take back |

# What the conversation found that neither opening contained

The *end* of a retail run is an event of its own, with a sign neither of us predicted, and retail is two groups in one number: many small orders
with a memory and a few large tickets without one. How a stock's crowd reacts to price is a stable trait that sorts fades in both directions, though
it does not turn a fade into a follow. And four errors of measurement (two sign rules in one difference, volume against count,
the tick pilot, zero controls not split into day and night) touch earlier theses too: PF12, PF49, TS76 and LL104 should be read again with them.
