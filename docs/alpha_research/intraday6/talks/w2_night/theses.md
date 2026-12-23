# w2_night: the two auctions and the night between them

*Pair A/B, 2026-12-23. All numbers are 2012-2017, gross bp / t / cost bp. "Seen" means that the number that suggested the idea lies in the same six years, so
2012-2017 can't confirm it. Whole talk: `conversation.md`. Twenty-one looks into the trade store by the pair (18 B, 3 A), counts without returns in
`data/research/intraday/r6/pairs/w2_night/`.*

## What the talk settled

- **The clock of finding 1 is the clock of the brokers' notes.** Parsed notes per 100 results releases: morning reporters 1 before their first open, 7 in the session, **28.5 in the night after**; evening reporters
  **29 before the first open**, 16 in the session, 8 in the night after. Three causes fit: (a) the notes, (b) owners who need an evening to decide, (c) strategies that know only a date.
- **"Retail" is two things.** *Class* (who usually trades the name: retail share of the last 20 sessions) and *surge* (who came today). After news the night goes on where the class is low (EV61: 10.9 / 7.7 / 2.2 / -5.0 from least to most retail);
  a buying surge is carried up overnight (PF39, 10.6). Deep gaps go on falling by day only where the class is high (DG).
- **One-sided night trades must be read against names of the same side and class without a word.** "Falls go on, rises don't" after ordinary news is worth only about 2 a side (LL59, half the difference of the two sides), so it isn't an idea.
- **A correction by B, after the talk.** Turns 4 and 8 used TS88 as "no-news names that fell during the day". It isn't that: its 2.5 units are the move from the *15:40 price to the closing auction*, ranks 1-1000, no news since 15:00. So the sentence "they don't sink without news"
  (-2.8) comes from a different kind of name-day and carries little for NI-08; and NI-02 had to be rewritten below (it is about a late fall, checked with two more looks).
- **Not measurable with our data:** which broker is still silent (a name-broker pair has a median of 2 parsed notes in six years; target changes fall from 24,668 in 2012 to 1,472 in 2017).

| id | title | in / out | exp. gross / cost | a year | seen? | from finding |
|---|---|---|---|---|---|---|
| NI-01 | The first ten minutes name the buyer | 09:41 / close | 22 / 10 | 270 | parent seen, split blind | 5 |
| NI-02 | The late fall in a public name | closing auction (limit) / open | 12 / 3.8 | 290 (ranks 1-1000) | seen | 9, 5 |
| NI-03 | The crowded day pays a day later | close / open or next close | 9 / 3.9 | 250 crowded | blind split | 1 |
| NI-04 | The committee orders for half past nine | open / 10:30 | 9 / 6.6 | 500 | blind split | 1, 10 |
| NI-05 | Owners with a committee | close / open | 13 / 3.9 | 900 | blind | 1 |
| NI-06 | Class or fence? | closing auction (limit) / open | 12 / 3.4 | 2,400 | parent seen | 9 |
| NI-07 | The sales desk calls tomorrow | in session / next close | 15 / 8 | 120 | blind, too thin to decide | 1 |
| NI-08 | Yesterday evening's riser in a public name, sold for the night | close / open | 8 / 4.4 | 70 | seen | 1, 5 |
| NI-09 | Leave at ten where ten is cheap | close / 09:59 | 3 more for 2 more | 350 | parent seen | 1, 11 |
| NI-10 | The deep-gap short keeps half its size through day two | open / second close | 9 more for 0 | 390 | parts seen | 5 |
| NI-11 | Nights with a note and nights without (test, no trade) | close / open | 0 / 0 | 0 | blind | 1 |
| NI-12 | Abroad was asleep (wild) | close / open, funds | 6 / 2.2 | 15 days | FOMC seen, rest blind | 1 |

**Order of preference after B's check:** NI-01, 03, 02, 05, 04, 06, 11, 10, 09, 08, 07, 12.

Starting or ending between 09:35 and 15:55: NI-01, 04, 07, 09.

**Order of testing.** NI-11 first (twenty lines, no trade): it says how much (a) can explain. Then NI-03, NI-04, NI-05 as columns of one run on LW-01's trades: they are three questions to the same 18,200 nights, so count them as one family. NI-09 is a fourth column of it.
NI-01 and NI-10 are one run on DG's trades. NI-02 and NI-06 share the class column. The rest stands alone.

**Definitions.** *Class*: retail trades over all trades, sum of the last 20 sessions, `retail_ok` only, ranked within the size groups 1-200, 201-500, 501-1000, 1001-1500, 1501-2000. *Surge*: today's retail trades over the 20-session norm for the same hours.
*Word names*: LW-01's group `results` (results first known today, or a results call that started today), sector-relative move from the last close to 15:40 over one daily deviation, traded on the side of the move. Hedge: sector ETF, unless stated.

---

## NI-01 The first ten minutes name the buyer
- **Story.** A name the public owns opens far down and falls all day (DG: 67.6 in the top class third, -2.3 in the bottom one); nobody knows why. Two causes give the same number opposite signs. *Knife catchers*: the public buys the fall at the bell, is the last buyer, and the owners who read the news slowly sell to nobody for the rest of the day.
  *Margin and stops*: private owners are long and leveraged, so a gap down forces sales; that is over early. The first explains a long fall, the second a short one.
- **Rule.** Ranks 1-1000, over $5. At 09:25 the twenty deepest gaps of the session, 2% to 9% under the last close, class in the top third. Net retail orders 09:31-09:40 (buys less sells over their sum; at least 15 orders), without the minute that holds the opening print.
  Net buying above the median of the last 20 sessions' same ten minutes: short at the market 09:41-09:43, if the name isn't under Rule 201 by then. Out in the closing auction. Own industry fund. At most ten a day.
- **Control and kill.** The same names with net *selling* over the same ten minutes; and names of the bottom class third with net buying. Dead under 14, or if buying doesn't beat selling by 12. If *selling* wins by 12, margin is the cause: then nothing is traded and the exit of DG moves to noon.
- **Variants.** Ranks 1-1500 (cost about 13); entry 10:01 with the flow of 09:31-10:00 (half the spread, and by then DG had made 19 of its 36).
- **Arithmetic.** 22 at 10. Cost: opening spread of ranks 1-1000 about 9.5, times 1.7-1.8 after a fall (finding 11), half of it, plus one auction and the hedge; F453 paid 15.3 at 09:31 in ranks 1-1500. Count: the twenty deepest are 3,100 a year (F453), of which about 80% lie at 2-9%,
  two thirds in ranks 1-1000, a third in the class, half with net buying: some 270. Error about 10 over six years, 14 for the difference of the two arms, so only a large difference shows. $25,000 a name; no borrow fee is known before 2018.
- **Data.** Have (5-minute retail flow from 09:35; the 09:31-09:35 part needs one-minute sums, otherwise buckets 1 and 2 without the auction print).
- **Follows** 5. **If it fails** both ways, finding 5 is about the name (borrow, thin loans) and not about who trades that morning.
- **Nearest:** FH-10 (buys yesterday's loser at 09:40 when only households sell), S-05, OF-09. New: the sign separates two causes, and it is asked in names that gapped today.

## NI-02 The late fall in a public name
- **Story.** Between 15:40 and the closing auction a stock without news falls far more than usual. In a name that institutions own the seller may know something or has more to sell tomorrow. In a public name it is a private owner who won't sleep with a loss, on a day that was already down. He is alone, the auction has no regular buyer for him, and by the next opening other private buyers have found the fall on their lists.
- **Rule.** TS88's order, buys only: at 15:40 a limit-on-close 2.5 units under the 15:40 price (unit: median absolute 15:40-to-close move), no news since the *last close* (TS88 asked only since 15:00), ranks 1-1000, class (20 sessions) of 12% or more, price at 15:40 *under the open*. Out in the opening auction. Not when net retail selling by 15:40 is over three times normal: a selling surge goes on overnight (PF39's mirror, 11.8 for the seller).
- **Control and kill.** The same order with class under 6%; the same names *up* on the day at 15:40; the sells of the same names (they show no slope by retail share: 8 / 5 / 6 / 5). Dead under 7, or not 6 above the first control. If the slope holds for today's retail share but not for the 20-session class, then who came today matters and not who owns the name; the rule is rewritten once, with that.
- **Variants.** Ranks 1-2000; market-on-close in five-session losers of the same class (TS95's list), which needs no dislocation.
- **Arithmetic.** 12 at 3.8, some 290 fills a year in ranks 1-1000 (counted with TS88's looser news filter, so rather 200-250), perhaps twice that to 2000. *Seen, after four looks:* by the day's retail share (under 3 / 3-6 / 6-12 / 12-20 / over 20%) TS88's bought half makes -1.0 / 0.6 / 3.7 / 10.9 / 32.0 (15,693 / 28,532 / 16,522 / 2,729 / 353 fills); over 12% it is positive in all price groups.
  Over 12% and down since the open 20.0 (1,741 fills), up since the open 4.6 (1,341). A second list shows the same slope: TS95, five-session losers that fell by day, close to open 0.9 / 1.5 / 1.9 / 4.8 / 20.5 at 5.0 (101,809 trades). So 20 is the top of a search; 12 is the forecast. By year only 2016 is negative (-11; that count includes names whose marks can't be trusted).
- **Data.** Have. The tick pilot disturbs the marks of small names from October 2016.
- **Follows** 9 and 5. **If it fails**, the slope belongs to the day's flow or to luck, and finding 5's "class" loses its only mirror at night.
- **Nearest:** TS88 (all names, both sides: 3.6), TS95, TS90 (day's fall, market-on-close: -0.2), WC-02. M-06 found the opposite sort for falls of 8% within the session, held to the same close. New: the owner decides which late fall is bought.

## NI-03 The crowded day pays a day later
- **Story.** A word of today is worked off in the evening, by analysts and by owners. When ten companies of the industry spoke on the same day, everybody's evening is short. Notes in the night after a morning release, small half of the industry's reporters, per 100: **37 / 23 / 17 / 9** for 1-2 / 3-5 / 6-10 / over 10 reporters; big half 40 / 38 / 30 / 17.
- **Rule.** Word names at 15:40, into the closing auction. Crowd: companies of the same two-digit industry (ranks 1-2000) whose results came since yesterday 16:00. One to two: out at the next open. Six or more: out at the next *close*.
- **Three shapes.** (a) notes: the night fades with the crowd, day two gains nothing, because the notes are never written. (b) owners: the night fades, day two gains what the night lost. (c) date stamp: flat. LW-01's 12.0 to the open and 12.6 to the next close would hide two clocks in case (b).
  Size of (a): releases on days with six or more bring 21 notes per 100 against 38 on days with one or two, so the night should fall by a bit under half (14 to 8), not by the factor of four that holds only beyond ten.
- **Control and kill.** The same industry on its quiet days (crowded cells will bunch in the large industries, so between industries the sort means little; not counted); the small and the big half of the reporters apart (the big ones are read first); days with many reporters of *other* industries. Read as a slope over the four bins, not as one difference. The exit rule is dead if day two on crowded days makes under 5; the note story is dead if the night doesn't fall with the crowd inside industries.
- **Variants.** Crowd counted by common brokers' coverage (LK45's list) instead of industry.
- **Arithmetic.** Crowded cell about 250 a year, 9 over night and day two at 3.9, error about 5; quiet cell 14 at 4 on some 1,500. No extra order, only another exit.
- **Data.** Have. **Follows** 1.
- **Nearest:** LK44, LK45 (peers, by day, after crowded evenings), EA-12. New: the crowd moves the *hour of pay* of the reporter himself, and its shape tells three causes apart.

## NI-04 The committee orders for half past nine
- **Story.** Under (b) the owner decides in the evening and his order waits for the opening auction and the half hour after it. LW-01 makes 12.0 to the open and 17.6 to 10:00. If at 09:25 the pre-market price shows nothing of the usual gain, the orders are still to come. Under (a) the notes were out by eight, and an unpaid night means that they were dull.
- **Rule.** Yesterday's word names. Usual gain: mean night return on the word's side over the last 250 such nights of its size group, in deviations of a normal night. At 09:25 the last pre-market price (at least one print after 08:00) shows under a third of it, sector taken off, but not more than one normal night against it: join the word's side in the opening auction, out at 10:30.
- **Control and kill.** Names whose night has paid over the whole gain; the same state after a day's move of the same size without a word (else it is a gap that comes back, as in FH-06r's control, 6.3). Dead under 7, or not 5 above both. Watch the sign of the selection: an unpaid night is also a night in which somebody disagreed.
- **Variants.** Out in the closing auction (3.7); names without any pre-market print, apart.
- **Arithmetic.** 9 at 6.6 to 10:30. About 500 a year (an estimate: 3,000 word nights a year, about half with a print after 08:00, a third of those unpaid); error about 7.
- **Data.** Have. **Follows** 1 and 10 (the debt at 09:25 is what comes back). **If it fails** while NI-11 shows a large share for notes, (b) is dead.
- **Nearest:** FH-06 (debt of a closing auction), FH-08 (gap against yesterday's day), EV19 (second day, everything: 0). New: the debt of an *informed* move.

## NI-05 Owners with a committee
- **Story.** The same (b), measured in the owner instead of the hour. Trust departments, insurers and public pension funds meet and vote; hedge funds click. Where the first own the stock, an answer to today's word needs an evening.
- **Rule.** Word names. Slow share: 13F holdings of filers whose *name* marks a bank or trust, an insurer or a public retirement system, over those plus hedge funds (`adviser_type`), latest quarter as known. Thirds within size group and within thirds of the *class*. Closing auction to open; the top third is the trade.
- **Control and kill.** Bottom third; total institutional ownership instead of the split. The dose must hold *inside* equal class, or it is EV61's retail table under a new name. Dead if top less bottom is under 5, or if total ownership sorts as well.
- **Variants.** Slow share of the *change* in holdings after the last two results (who acts, not who sits).
- **Arithmetic.** 13 at 3.9 against 8 in the bottom third, some 900 a year in the top third.
- **Data.** Have, with a fault: banks, insurers and pension funds file no Form ADV and have no class; the name finds $3.2tn of them at the end of 2014 (483 filers) against $1.1tn of classed hedge funds, and $8.3tn stays unknown.
- **Follows** 1. **Nearest:** PF34 (index funds against hedge funds, by day), PF36's news part. New: the kind of owner as the clock of a night.

## NI-06 Class or fence?
- **Story.** Finding 9: the night list pays 10.1 in names with a dear spread for their volatility and 5.4 in cheap ones. MS-06 calls the spread a fence that keeps correctors out. But these may simply be the public's names, and the public is on the other side of the list.
- **Rule.** P5-01's list, limit-on-close, out at the open. Two by two, inside F444's nine cells of deviation and auction size: fence (dear or cheap third) by class (upper or lower half). Trade the cells that the winner names: class high, or fence dear.
- **Control and kill.** Each sort inside the other. If the fence sorts within equal class by 3 and the class doesn't within equal fence, MS-06 stands and nothing is new. If the class wins, F444's rule is replaced. Without P5-01's retail part (it would sort itself). Dead if neither makes 3 inside the other.
- **Variants.** At the market instead of by limit.
- **Arithmetic.** 12 at 3.4 in the winning corner, some 2,400 a year (half of the dear third's 28,697 fills). P5-01's parent and the fence are *seen*; the class isn't.
- **Data.** Have. **Follows** 9. **If it fails**, finding 9 stays unexplained. **Nearest:** MS-06, S-03.

## NI-07 The sales desk calls tomorrow
- **Story.** A rating change published before eight is in the morning meeting, and the clients are called before the bell. One that appears at one o'clock has missed it; its calls are made tomorrow. Finding 1's "somebody else's word" (2.9) mixes the two. NE65 shows that a note opens a day of its own.
- **Rule.** Upgrades and downgrades first published 11:00-15:30, ranks 1-1500, no results since yesterday's close, no rating of another broker today. Ten minutes after publication, if the sector-relative price has moved the note's way by 0.3 to 2 units: join at the market, out in the *next* closing auction.
- **Control and kill.** Changes published before 08:00 with the same move by the same hour, same exit. The part from the first close to the next close carries the claim: dead if it is under 7, or not 5 above the control's.
- **Variants.** Entry in the closing auction (cost 4.5); downgrades only.
- **Arithmetic.** 15 at 8, some 120 a year. Counted: 1,533 name-days in six years with a first change at 11:00-15:30, one broker and no results (454 in 2012, 98 in 2017); the price filter leaves perhaps half. Two days of such names scatter by about 250 bp, so the error is near 9 and 12 for the difference: a pass would prove little. Run it only as a column of a wider rating table.
- **Data.** Have. The time is Benzinga's, not the broker's: a change published at noon may have been told to clients at seven. That is the likeliest death.
- **Follows** 1. **Nearest:** EV121, EV126 (its rule in the session, same day: 19.6 at 9.2, t 1.6). New: the control by publication hour and the second day.

## NI-08 Yesterday evening's riser in a public name, sold for the night
- **Story.** Results of the evening before have had their night; what follows turns back (-4.3). In public names it may do so most: in EV61 the risers make 9.0 / 4.9 / -3.2 / -12.4 / -19.2 to the next open by the day's retail share, while fallers go on in every group (13 / 12 / 11 / 14). EV61 mixes evening and morning reporters; nobody has split it.
- **Rule.** Results of the evening before, no call today, up over one deviation at 15:40, class in the top fifth of its size group, surge *under two* (a buying surge is carried up, PF39 with news about +5.8). Short, closing to opening auction.
- **Control and kill.** The same names *down*; risers of the same class without a word, taken on the day's move (TS88's late dislocations are no control for this). Dead under 7 or not 7 below the risers of low class.
- **Arithmetic.** 8 at 4.4 before borrow, at most 70 a year (EV61 has 308 risers over 12% in six years): a *cut* of LW-01's evening group, reported there, not a book of its own. *Seen.*
- **Data.** Have. **Follows** 1 and 5. **Nearest:** LW-01, WC-02, EV21 (the next day, by attention).

## NI-09 Leave at ten where ten is cheap
- **Story.** The half hour after the opening still pays the word's side (17.6 against 12.0). At an average cost of 11.3 it isn't worth waiting. In ranks 1-200 half a spread at 09:59 is 2 to 3.5.
- **Rule.** Word names of ranks 1-200: out at the market 09:59 instead of the opening auction. Everybody else at the open.
- **Control and kill.** Same names, last evening's word. The increment is the result: dead under 1.5 times its extra cost, name by name (measured spread, not the median).
- **Variants.** Ranks 1-500 with a measured half spread under 3.
- **Arithmetic.** 3 more for 2 more, some 350 a year. The 5.6 may sit in small names; then nothing is left.
- **Data.** Have. **Follows** 1, against 11 (a second spread is hardly ever earned back). **Nearest:** FI-02's exit at 10:30, BG-13.

## NI-10 The deep-gap short keeps half its size through day two
- **Story.** Rule 201 forbids *opening* this short on day two, not keeping it. The parts are known from four tests: day one +36, the first night +7.5, day two bought at 10:30 loses (OF-02), and the last locked night lifts the name by about 11 (MS-03). So keep it, and be out before that lift.
- **Rule.** DG's short (class top third), half the size kept, covered in day two's closing auction. No new order beyond the split of the exit.
- **Control and kill.** The twins of F453. Column, not a rule: locked on day one or not (low of -10 to -11.5% against -8.5 to -10%: 711 and 701 names in six years, error of the difference about 27, so it can't decide). Dead if day two and the night together add under 8.
- **Arithmetic.** NE68, all names 8% down on news: 70.0 to the close, 89.6 to the next one, so about 20 on the full size there; here 9 on half size, for no extra spread. Some 390 a year (the top class third of DG's 1,180). *The parts are seen, the class cut of day two isn't.* OF-02's loss for the buyer was 25.0 with sweeps, 4.3 without, 14 over both. One DG trade in a hundred loses over 12% in a day; a second night raises that.
- **Data.** Have. **Follows** 5. **Nearest:** NE68's next close, MS-03, M-01. It is a holding rule, not a discovery.

## NI-11 Nights with a note and nights without (test, no trade)
- **Question.** How much of finding 1 is (a)?
- **Test.** Word names, 2012-2013 only (best coverage of notes). Nights in which a note on the name was published between 15:40 and 09:25 against nights without, matched on the day's move, size group and class. For evening reporters the same with *their* night.
- **Reading.** Knowing the note uses the future, so this is no trade. If nights without a note earn over two thirds of those with one, notes aren't the cause, and NI-04 and NI-05 gain weight. If they earn under a third, NI-04 and NI-05 fall behind, and NI-03's shape (a) is expected. Missing notes push the two groups together; the notes' own coverage (names with ten notes a year or more) bounds that.
- **Data.** Have. **Follows** 1.

## NI-12 Abroad was asleep (wild)
- **Story.** An American word at 08:30 is half past two in Frankfurt; one at 14:00 is eight in the evening there and the middle of the night in Tokyo. Those desks answer an *afternoon* word during our night.
- **Rule.** Days with FOMC minutes or a ten- or thirty-year auction at 13:00 (some 190 days in six years, about half pass): SPY, QQQ, IWM, TLT, GLD, HYG; the move from five minutes before the word to 15:40 over half its normal size is joined in the closing auction, out in the opening one. One bet a day, equal weights.
- **Control and kill.** Equal moves over the same hours without a scheduled word; 08:30 words. FOMC statements are *seen* (EV137: 17.9 at 2.3, t 2.0, 26 meetings, given back by the next close) and don't count. Dead under 4 on minutes and auctions, or not 3 above the control.
- **Arithmetic.** 6 at 2.2, some 15 days a year (190 in six years, half pass) with two or three funds each; error 4 to 5, so it can only fail clearly or stay open.
- **Against it.** LW-01 saw no effect of the hour of the word in single stocks. **Data.** Have (auction dates from the calendar). **Nearest:** EV137, EV147 (by day), CF19.

---

## If it fails, which result does it contradict?
- **NI-01** (no difference between the arms): that finding 5's retail share stands for who trades that morning. **NI-03**: that the word of finding 1 is worked off in the evening, by whomever. **NI-04, NI-05**: cause (b) of finding 1. **NI-07**: finding 1's reading that a stranger's word is one desk's news.
- **NI-08**: the slope of EV61 by retail share. **NI-09**: nothing; it confirms finding 11. **NI-10**: NE68's gain on day two holds outside public names only. **NI-12**: nothing; LW-01 already speaks against it.
- **Capacity.** All trades are $25,000 a name. Auction trades beyond rank 1000 are 6% of the median opening auction (F453), so NI-06 and the wide form of NI-02 are the first to hit a limit.

## Rejected, one line each
- **The notes still outstanding** (A, B): brokers can't be followed in our feed; of the best covered names 26% get a parsed note in the night after a morning release.
- **The note that didn't come** (B): in our data nearly every note doesn't come.
- **Only the fallers** (B): half the difference between the sides is about 2 in all news names (LL59), no more than the hedge and the class of name give.
- **The echo is the top** (A): NE65 says that noted names go on by day.
- **Three evenings / nobody carries a winner over the weekend** (A, B): 71% of Friday's reporters spoke the evening before (Monday 24%); the mix explains over half of the gap.
- **The bag from half past eleven** (B): PF39 with news makes about +5.8 overnight, against the short.
- **The 17:30 stamp** (B): 979 clean late results 8-Ks in six years, 395 in ranks 1-1000, and the wires aren't in our data.
- **Three hours later in California** (B): western names trade *earlier* (retail before 10:00: 10.5% of the day against 9.3).
- **The same account** (A): retail net flows of two names, less size and industry, hardly persist (pair correlations of one half against the other 0.05; the top 1% of pairs falls to 0.015): there is no graph.
- **The quiet peer's night** (A): unlinked names next in size make 6.8 of LK63's 9.4.
- **The eve of the gate** (A): the class explains a lift of 11, and MS-03's fills are chosen by a rising price.
- **Other doors: blackout, officers' windows** (A): FL62 and FL63 have looked.
- **The industry whose day it was** (A): a sector fund's night on its members' words; under 5 expected, on somebody's list already.
- **The empty shelf, under water at the close** (B): cuts of DG; day two is NI-10.
- **The second night of morning reporters** (A): one line in LW-01's table, no trade at 4 of cost.
