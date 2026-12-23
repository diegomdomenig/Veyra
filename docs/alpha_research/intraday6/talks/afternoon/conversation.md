# Conversation: afternoon

## Turn 1 · A

**Three facts that puzzle me (2012-2017)**

1. **Forced index trades pay only in the last two hours.** FL46: buying what the S&P 500 equal-weight fund must buy, from 14:00 on the day, makes 11.1 (t 5.1, cost 5.0). The same names held three sessions into that close: t 1.2, afterwards nothing. FL47 momentum: 5.5 on the day, nothing over 5 or 10 sessions. Cause: the front-runners' own inventory is noise before the day; on the day the buyer's volume is a large share of a thin afternoon. So the unit isn't "event", it's "shares that must trade at 16:00 over what the auction usually trades".
2. **The habit has a start time.** FL7 in the last half hour 2.3 (t 23), 15:00-15:30 0.3, 12:00 0.2. The flow starts at 15:30 like a machine. The half hour before is empty: no drift, no information. That is an hour in which one could wait in the queue for free.
3. **The same half hour trends in the index and reverts in the residual.** TS2 4.8, over 2 sigma 8.7, VIX over 20 14.2; single stocks' distance from peers at 15:30 comes back (LL63 0.9, t 10). Cause: convex products (leveraged funds, vol hedges) sit on indices, nobody has to chase a residual.

**Ideas**

**A1. The hedge date is printed in the prospectus.** Banks sell notes on single stocks to the public (reverse convertibles, autocallables, "trigger" notes). The initial level is the *closing price* on the pricing date, the payout the *closing price* on a printed valuation date. The bank buys its delta into the first close and sells it into the last one. Pre-trade hedging of these notes is documented in the literature for the pricing day. The final day is better for us: date, notional and strike are public months ahead. Our filing index alone lists 47,557 forms 424B2 and 25,601 FWP from the banks in 2012-2017; the text must be fetched (free). Rule: sum delta to be sold at that close over the usual auction volume; over 10%: short 14:00, cover MOC; and buy MOC, sell MOO. Autocall variant: on observation days a close above the trigger ends the note and the whole hedge is sold, so rallies just over the trigger are sold. Nobody has it because it takes 70,000 ugly documents for small capacity. Kills it: most notional is on Apple-sized names, 0.1% of an auction.

**A2. One ledger of forced closes, entered at 14:00.** Fact 1 for every rule-based trade: equal weight, low volatility, S&P share changes after offerings (a Friday), acquirers issuing shares to complete a deal, additions. Net shares over auction volume, *netted across funds*, so names bought by one and sold by another are the control. Kills it: only 10 dates a year, and FL47 low volatility made 0.4.

**A3. The dealer empties his shelf before the number.** Names that report after today's close. Whoever provides liquidity will not carry stock into the release, so from about 14:00 he sheds: temporary moves *don't* come back in the afternoon, they go further, and come back at the next open on top of the news. Rule: scheduled evening reporters, residual move from open to 14:00 beyond 1.5 units, no news: follow to MOC; second trade: against the whole day's move MOC to MOO. EV76 held reporters blindly; this is the sign of inventory. Kills it: news sigma of 500 bp in the second leg, leaks in the first (then no reversal).

**A4. In the queue before the clock strikes.** Signal of FL7 + PF13 agreeing, |t| of the stock's own habit high, ranks 1-300. At 15:00 rest a limit on the near side; cancel on news; what isn't filled by 15:29 crosses. Out MOC. Fills between 15:00 and 15:30 are adverse only as much as that half hour has information, and fact 2 says it has little. Cost about 1.2 for the auction plus a third of a half-spread, against 3-4 expected in the tail. CF36 waits five minutes *after* 15:30, when the flow already runs away from the limit. Kills it: fills happen where the flow turned.

**A5. The offering that has no price yet.** About 1,750 first-of-two 424B5 in 2012-2017, over half before 10:00: the deal is launched, the price is set off tonight's close. Buyers want a low close and Rule 105 forbids them to short, holders can sell and buy back at a discount: supply until 16:00, none after pricing. Short 11:30 to MOC. EV31 starts after pricing, EV97 in the session without a story. Kills it: borrow, and debt deals in the count.

**A6. The cash market went home.** Corporate bond dealers stop around 15:00. HYG and LQD trade another hour without an anchor. Move after 15:00 not explained by SPY and TLT beyond 1.5 units: against it MOC to 10:00. Control: TLT, whose futures stay open. Cost 2. Kills it: credit's slow *momentum* (TS17).

**A7. The rating agency speaks after lunch.** Benzinga has 944 stories in the session on Moody's/S&P/Fitch downgrades, 635 of them 11:30-15:30. Bond people read them first. Short 10 minutes later, to the close and next close; fallen angels separately. Kills it: equity analysts of S&P mixed in, price already gone.

**A8. Where leveraged funds are bigger than the market.** GDX, SMH, XBI: quarterly fund reports on EDGAR give assets by fund, so assets x L(L-1) x return over the last half hour's volume is known without purchases. Only fund-days over 5%. FL1, FL2 and CF50 used dollar volume or need shares from 2017.

**A9. The floor broker's headline.** Benzinga carried a floor desk's count of Dow names with closing imbalances to buy or sell, 15:45-15:59, about 60-130 days a year in 2013-2016: published imbalance data we didn't know we had. SPY with it to 16:00 at 0.5 bp, against it overnight. Small, but it tests what an imbalance feed is worth before anybody buys one.

## Turn 2 · B

**Three numbers that should not look the way they do**

1. **A foreseeable flow that nobody front-runs until the last two hours.** FL46: equal-weight S&P names on the quarterly rebalance day, 14:00 to close: 11.1 at 5.0 (t 5.1, 2,295 trades, 24 days). The three sessions *before* earn 16.2 with t 1.2, i.e. noise. But the equal-weight fund trades one or two million a name into auctions of fifty million and more. That cannot move a stock 11 bp. So the flow is bigger than its label, or the label is wrong. And no control was ever run on other afternoons: only the *industry* baskets were tried on other expiries.
2. **The last half hour repeats (FL7: 2.3, t 23), but the volume doesn't help.** 12:00-12:30 repeats 0.2, 15:00-15:30 repeats 0.3. So it belongs to the close. Yet names with large usual auctions repeat as much as names with small ones (PF13: 2.3 / 2.5). An average over 267,000 trades hides rare days and names where the same client really does come back, and all the others where nobody does. *Find the days.*
3. **The same ticket earns more if you don't close it.** PF23 at 13:00: 3.9 to the close, 6.8 to the next open, cost 5.4 / 5.6. PF6 (market moved): 7.6 / 5.3, then 11.7 / 4.4. The ordinary day residual sold at the close earns only 0.9 overnight (LL59). Popular story: faders must be flat at 16:00 and push the stretch wider. Refuted by our table: at 15:30 the peer gap still *closes* (LL63 0.9, t 10), first-to-last is -0.5 (t -5). Only the index goes on (TS2 4.8).

**A fact I counted tonight (volume only, no returns).** For each day I correlated the stocks' abnormal closing-auction volume with the day before's. Usual value 0.13. Vanguard's index provider CRSP changed in September 2017 from a one-day to a **five-day** transition, 20% a day, Wednesday before the third Friday to the next Tuesday. In our data: 14 Sept 2017 0.40, 19 Sept 0.39, the day after the window 0.06; 14 Dec 0.41, 19 Dec 0.31, then 0.09. Same weeks of June 2017 and September 2016: nothing. Names abnormal (1.6x) on the first *two* closes: 87 and 99 (usual week: 46). Still abnormal on day 4 / 5: 59% and 65%, usual 25%. Median closing volume of those 4x normal, ranks 100-850.

**Ideas**

- **B1 Five closes in a row.** An index fund tells you on Wednesday and Thursday what it will do on Friday, Monday and Tuesday. Names abnormal on both closes; side = sum of residual moves 15:30 to auction on those two days. From Friday: enter 15:30, leave in the auction; turn round after the fifth. Nobody has it: PF13 averages over all days. Killer: Friday is triple expiry, the side may be unreadable from two half hours. In-sample only two windows, so the rule must be fixed now and judged later.
- **B2 Whose winners are sold on the last afternoon?** FL46's signal at 14:00 on (a) quarterly expiries, (b) the other eight expiries, (c) all other Fridays. (a) only: index funds; (a)+(b): option hedges on in-the-money calls, three times the days; all three: plain reversal and the thesis is dead.
- **B3 One ride, two habits.** The 20-day last-half-hour habit (2.2) and the 63-day night habit (2.9) have correlation 0.02 (counted). About 28 names a day are in the top tenth of the first and top fifth of the second, 25 on the short side. Buy 15:30, sell at the next *open*: one half-spread and one auction for both.
- **B4 The bank under its average.** CF12 14.3 / 8.0. The bank's optimum isn't "buy dips", it is "buy while the price is below the average since the start". Fall of 1 sigma under the average: support; same fall above it: none. A sharp control inside the same programme.
- **B5 The pricing window.** Stock mergers with a *floating* ratio: arbitrageurs short the buyer in equal slices during the averaging days. Published: -3.2% in the window, +2.5% after (1994-2000). Sell 10:00, cover at the close every day of the window. Killer: few deals.
- **B6 A block makes the machines run.** Orders that follow a share of volume must catch up after a big off-exchange print. Trigger: block over 5% of a day's volume, no price change; side: the *other* prints' flow since the open, not the block's. Killer: cost 4 against a guess of 5.
- **B7 The same kind of day.** Last-half-hour habit measured only over earlier days of the same kind: month ends, expiries. The client is a calendar, not a person.
- **B8 Fund larger than its pond.** Leveraged-fund demand over the ETF's usual last-half-hour dollars; trade only the most extreme fund (gold miners, small oil, biotech), not SPY.

## Turn 3 · A

**Conceded:** your first number sinks the story of my A2. An equal-weight fund with $1m a name can't move a $50m auction by 11 bp. "Shares that must trade over the usual auction" is tiny there, so the ledger would not have picked the trade that motivated it. I keep the ledger only for flows that really are large (acquirers' new shares, share changes over 5%), and I need another explanation for FL46.

**What I counted tonight (auction volume over its 20-session median, members rank under 1500, 2012-2017, no returns).**
- Correlation of a stock's abnormal auction on a third Friday with its own three months earlier: quarter months 0.38, **ordinary expiries 0.21**. Every other offset from -6 to +7 days: 0.01-0.06. So the same names swell on *every* expiry, quarterly or not.
- Month end against the month end before: 0.07. Against the one **three** months before: 0.20.
- Two abnormal auctions in a row (1.8x): the third is abnormal in 28% against 14% usually, 45 names a day. After three: 34%, 13 names a day.

**From this, a mechanism for FL46 (AF-new 1, "Cashing in the calls").** A customer holding an in-the-money call sells it on Friday afternoon to a market maker. He exercises, but until then he shorts the stock. A customer with an in-the-money put sells it, the market maker buys the stock. Result: winners since the option was opened are sold, losers bought, only between lunch and 16:00, only on expiry Fridays. That is exactly FL46's sign, without any fund. Prediction your control (b) can't make alone: it lives in names whose *afternoon volume* swelled on earlier expiries (sensitivity from past expiries only, no option data needed), and it is absent in winners whose volume never reacts. If the insensitive winners fall just as much, it is plain reversal. Twelve dates instead of four. Taken neighbours: FL76 (pull to strike), OP10 (needs options). Neither uses the volume habit or the winner's side.

**Attack on B1.** In our years it has two windows, one of them a triple expiry, and the side is unreadable where you need it: residual 15:30-to-auction has a deviation of about 25-30 bp, the push you look for is perhaps 5. Two half hours give a sign that is right 57% of the time. And index funds that know the trade cross internally between the mid- and small-cap fund, volume with no net side. So the volume is certain and the direction isn't. Can you name an input that gives the side *without* the late price? Otherwise use B1 as a place to stand with limit-on-close orders on both sides (CF38's logic, 9.2 at 3.4 on Russell and quarterly expiries), not as a direction.

**Correction to B7.** "Month end" isn't one kind of day. My count says a client of month ends comes every third month (index reviews in February, May, August, November; quarter ends in the others). Three cycles, not one, or the habit is averaged away again.

**AF-new 2, "The client from yesterday and the day before".** Your "find the days" with my count: two abnormal auctions running, no calendar reason, no news, both late residuals on one side. PF13's average holds all days; here there is evidence that a programme is *live*. And join it to your B3 and my A4: rest from 15:00 (empty half hour), out at the auction if only the day habit speaks, at the next open if the night habit agrees. My worry: volume persists at 28%, not 60%. Is 2x the base rate enough to turn 2 bp into 5?

## Turn 4 · B

**Conceded, twice, with counts.**

*My first number was wrong, and it sank your A2 for no reason.* I opened the rule: FL46 ranks names by lag **over dollar volume**, so it takes the least liquid S&P members (median liquidity rank 470). For exactly those names, 24 rebalance days, no returns: the equal-weight fund (assets from memory, $3bn in 2012 to $14bn in 2017) had to trade $0.9m a name in 2012 and $3.7m in 2017, into rebalance auctions of $9m and $30m. That is **10% of that evening's auction and half to three quarters of a usual one** (0.49 / 0.47 / 0.56 / 0.63 / 0.74 / 0.62 by year). One-sided, known, sent by one client. So the ledger *would* have picked this trade. A2 lives, and its unit is right: forced shares over the auction.

*B1 has no direction.* You asked for the side without the late price. I tried the rule book: names crossing the 70% and 85% borders of cumulative market value, September and December 2017. They are **not** the names with swollen auctions: 0-9% of the crossers were abnormal on three of the five closes, 11-12% of their neighbours. And as you say, small to mid is one Vanguard fund selling to another. So: volume certain, side unknown. B1 becomes your place to stand: limit-on-close on *both* sides on closes 3 to 5, only in names abnormal on closes 1 and 2 (87 and 99 names; about 60% swell again, usual 25%).

**Attack on "Cashing in the calls".** The mechanism may be true, but it isn't FL46. That rule picks names at rank 470 *because they trade little*, and these have the thinnest option markets of the index. Your mechanism needs the opposite names. So they are two trades with opposite selection, and that is the best test we have:
- fund story: pays in proportion to lag x assets / auction, only on four dates, more in 2017 than 2012;
- option story: pays in names whose volume swells on *ordinary* expiries, on twelve dates, and **only on the winners' side**. Holders of in-the-money calls sell them; holders of in-the-money puts often own the stock and simply deliver it. If losers rise as much as winners fall, your clerk doesn't exist.
Before that: weekly options since 2010 spread the clerk over every Friday. If the third Friday beats other Fridays by nothing, dead.

**A5 is taken:** the "trend" pair has it tonight as TR-09 (offering launched, not priced; open to close; about 28 a year; control CF11's 46). Your version from 11:30 only gives up half a day. Drop it or prove that the afternoon alone pays.

**A3, a doubt with a number.** Holding evening reporters blindly gave -1.9 (EV76), so nobody is paid on average. Your sign needs the residual from open to 14:00 to *continue*. In all names it reverts (PF23 at 14:00: 3.3, t 12). So your control is ready: PF23's fades in names reporting tonight must LOSE. That is worth something even if the follow fails: it takes losers out of the reversal book.

**New, B9: Knock at half past three.** We both ask "find the days". The habit's average mixes evenings when the client came with evenings when he didn't. He can't hide the first five minutes: he starts at 15:30 (your "like a machine"). So: habit list as in PF13 (both signals agree, ranks 1-500). At 15:36 look at 15:30-15:35: signed flow on the habit's side *and* bucket volume over its own 20-day norm for that bucket. Only then enter, out in the auction. The unconfirmed names are the control: they should earn about zero, because nobody is there. Not taken: FL8 repeats yesterday's flow, CF36 averages scores, neither checks attendance today. Arithmetic: half the names attend, so 2-3 becomes 4-5, less what the first five minutes already took; cost 2.5 in ranks 1-500 (half of 2.7, 1.2 for the auction, no hedge if both sides are even). What kills it: the gain sits in 15:30-15:35 itself. The trade store can say that in one look (path after 5 minutes against the close for FL7), if it fills in time.

**B10, the same logic a day earlier.** After an evening when the client *came* (confirmed at 15:36, abnormal auction, late move on his side), tomorrow's odds are your 28% against 14%. After an evening when he *failed* to come following two visits, the order is done, and the push is given back: sell what he bought, next open to close. The end of an order is information nobody uses because it is made of silence.

## Turn 5 · A

**A5 dropped** (TR-09 has it, open to close is better). **A6 dropped too:** TS17's own numbers contradict me. Credit moves from 11:00 go *on* to the next close (7.5, t 4.5), so fading the last hour stands against a measured effect.

**Your arithmetic saves the ledger, our table attacks it again.** FL46 isn't alone. Every "day of the change, 14:00 to close" I can find:

| flow | gross |
|---|---|
| Russell migrations (236 trades, 6 days) | +44 |
| equal weight | +11.1 |
| momentum fund | +5.5 |
| low volatility fund | +0.4 |
| large offering's second Friday / acquirer's new shares | +0.5 / +1.7 |
| S&P share updates | -2.3 (after +31 in the five sessions before) |
| S&P 500 additions, last session | **-30.2** (t -3.3); deletions, short: **the bounce is +42.6** (t 2.8) |

So "forced shares over the auction" ranks these wrongly: additions have by far the most forced buying and *fall* into the close. The missing term is **what arbitrageurs already hold for the index fund**. Additions are named in a press release, every desk buys, and by the last afternoon more is warehoused than the funds want. Equal weight has no list of names, one must compute it, so nobody has warehoused it.

**New idea, "Sell the advertised trade after lunch".** Net pressure = forced shares minus warehoused shares. Warehoused = abnormal volume since the announcement on the side of the abnormal move. Trade the sign of the *difference* from 13:00 to the auction: with the fund where nothing was collected, against it where too much was. It explains the table's two ends with one number and says in advance that share updates (up 31 beforehand) should give back on the day, which they did (-2.3). It dies if, within equal weight alone, names with a pre-run do as well as names without one. That is a test inside 2,295 trades, not on 86 additions.

**Attack on B9.** The attendance check asks for signed flow at 15:30-15:35 on the habit's side. Signed flow is this library's most reliable *wrong* sign: 15:00-15:30 flow into the close -0.5 (t -5.8), sweeps -0.7 (t -8), one-sided first-half-hour flow -0.9 (t -4). What you'd buy at 15:36 is a five-minute push that partly comes back. Repair: attendance = **volume only**, over the slot's norm *and* over what the whole market does at that minute (an ETF basket at 15:30 isn't the client). The side comes from the habit alone. And if price has already moved on the habit's side by over half its daily average gain, stand down.

**Count for your B10** (rank under 1000, 2013-2016): two swollen auctions running with both late moves on one side: 24 names a day. Next evening: swollen again 31%, **normal or below 45%**. So about ten no-shows a day, enough. But "the push is given back" must be measured from the push: two late half hours are perhaps 40-60 bp, ordinary reversal alone returns some. Control: same late moves *without* swollen auctions.

**New, "One ride, three habits".** B3 made better by the first half hour: that habit pays 3.3 (t 8), the best of all, and fails only because it needs a spread at 10:00 of its own. I counted rank correlations of the 20-day late habit, 63-day night habit and 20-day first-half-hour habit: 0.05, -0.08, -0.05. Independent. Names agreeing on all three (top 20% / 30% / 40%): **21 a day long, 21 short**. In at 15:30 with a waiting order from 15:00, out at the *open* or at 10:00 only if the third habit agrees and exceeds the extra cost (half-spread at 10:00 less 1.2: 0.3-1.4 in ranks 1-500). Expected 2.5-3.5 + 2.5-3 + 2-3 = 7-9 against 3.5-4.5. Three clients, one ticket. Control: habit names whose next window *disagrees*.

**New, "The vehicle".** TS2 is paid in ETFs at 4.8 (14.2 with VIX over 20). The same signal can be held in stocks: beta 1.6, ranks 1-200, entry half a spread, auction out: cost 2.2. Pick those whose residual lagged since the open, for at 15:30 residuals come *back* (LL63). Index up over 1 sigma: buy the ten laggards with the highest beta per bp of cost. Two effects with opposite signs, same direction in one name. Where does that break?

## Turn 6 · B

**You read one sign backwards, and the right sign makes a better idea.** In the rule of FL40 a deletion has side -1, "traded that way". So +42.6 is what the *short* earns. There is no bounce: deletions fall another 43 bp between 13:00 and the close at which the funds sell them. Same in CF24: left the 400/600, short from 13:00: +48.0 (t 1.9); left the S&P 500, its own list: +26.4. And additions fall 30.2, joiners of the 400/600 do nothing (+1.1).

So on the last afternoon **everything falls, whichever way the index fund trades**. Forced buying does not lift, forced selling does press. Your "forced minus warehoused" says why, if you add one asymmetry: *buying ahead of a fund is easy, selling short ahead of it isn't.* Additions are warehoused in full (auction 175 times usual, 5.4 days of volume, 6.8% of the company; counted, 105 names). The warehouse is emptied that afternoon and in the auction. Deletions (76 times usual, 2.8 days of volume, 6.3% of the company, 46 names) have no warehouse: a desk must borrow a shrinking stock and stand short in front of a possible bounce. So:

**B11 "With the seller, never with the buyer."** Every forced *sale* known from public rules, short 13:00 to MOC; every *advertised* forced purchase short too; purchases only where nobody publishes a list (equal weight). Your number (volume since announcement) then only has to decide the purchases. Prediction inside FL46, never looked at: the sold winners pay more than the bought losers. That is also what your call-seller story predicts, so the two sides don't separate them; ordinary expiries do.
Weak spot: 46 + 32 deletions in six years. An event note, unless equal weight and share *reductions* show the same side.

**B9 attendance: agreed.** Volume only, over the slot's norm and over the market's own swelling at that minute. Stand-down when price has already paid half. Accepted as written.

**"Three habits" is better than my two. One attack.** The first-half-hour habit starts from the *opening print*. If a name prints low at the open every day (thin auction, market order sells), the habit is a bad print and not a client, and it steals from the night habit: a low print is a poor sale for you at the open and a gift at 10:00. Your correlation of -0.08 with the night is the trace of that. Test: third habit measured 09:35-10:00. If the 3.3 shrinks to 1, the third client was an opening print.

**"The vehicle" is taken tonight,** nearly word for word: TR-11, laggards with beta over 1.2, 15:30. Drop it.

**New, and it swallows most of what we have: B12 "The timetable".**
Every rule in the library picks a *stock* and has a fixed clock. Our own numbers say the clock is where the cost sits: PF23 earns 2.9 more by leaving at the open at no extra cost; the night list turns round at the open; the late habit begins at 15:30. So let each stock choose its own entry and exit.
- Four slots: 13:00-15:30, 15:30-close, night, open-10:00. Five doors with known prices: half-spread at 13:00, half-spread at 15:30, auction 1.2, auction 1.2, half-spread at 10:00 (by size, from the cost table).
- For each stock at 12:55 and again at 15:25: expected residual bp in every slot = sum of the effects that own that slot, each a fixed bucket mean from 2012-2017, halved (reversal score; late habit, crowded, peer gap; night list; morning habit).
- For each stock the contiguous run of slots with the largest |sum| *minus the two doors*. Trade it if the net exceeds 1.5 bp. Never two tickets where one would do; a sign change between slots at an auction is one double order.
- No model: a table of means and an enumeration of ten windows.
Control: same scores with the clocks fixed to the best single window; and doors shuffled among sizes. Dies if the stock's own window doesn't beat the best fixed window by 1.5 bp net.
Expected: PF23 alone 6.8 at 5.6. Names where reversal, habit and night agree: 3.9 + 2 + 4 = 9-10 at 4-5 in ranks 1-700. My worry, and I'd like you to shoot at it: adding means assumes the effects are independent *within* a name. You counted three correlations near zero; reversal and night list (style, news) may well overlap.

## Turn 7 · A

**Conceded: I read the sign wrong.** `f158_sp500_changes.py`, `day()`: "additions long, deletions short". Deletions *fall* 42.6. "With the seller, never with the buyer" is the better law, and it belongs to you.

**Attack on B12, "The timetable".** It isn't an idea about the market, it is an accounting rule, and it is taken: PF30 (one inventory, trade only if the change in the sum beats the cost at that minute), PF38, FT39. It also picks the best of ten windows by the same means that made each window look good. The largest of ten noisy sums is biased upwards most where names have the fewest facts. Keep one line for the owner, not a thesis.

**Which of ours would any good quant have?** I looked at the other pairs' open talks, and the answer is embarrassing: attendance at 15:30 is in "flow" ("the regular guest at the door"), one ticket through several habits is in "continuation" *and* "fades", the pricing-day note is FI-14, the floating merger FI-15, rating agencies were counted by "livenews" and died (153 cuts in 2014, 16 in 2015). **Out: B9, B3/three habits, B5, B12, A4, A7, vehicle.** We come back with less, but it's ours.

**A3 tested without returns, and it's dead as written.** Orders of three one-sided days without retail (PF12's kind), ranks 1-1000, 2013-2017, share of the flow deviation that continues:

| session | whole day | last half hour | log volume |
|---|---|---|---|
| 5 to 1 before the last one | 0.26 | 0.14 | 0.01-0.12 |
| **last session before results** | 0.20 | **0.05** | 0.38 |
| first after | 0.08 | 0.06 | 0.95 |

(errors 0.022). I expected a rush to finish before the number. The opposite: the client has *left* by 15:30, while volume is 46% above normal. So **"The client who won't wait for the number"**: on that one afternoon we know in advance that a programme ends, which is your B10 with a printed date. Against its three-day push, from 13:00 on the last session, out in the auction, never through the number. 1,949 cases in five years, 390 a year. Control: the same programmes a week earlier, when he is still there. My doubt: PF12 also gave no large push to hand back.

**New, far out: "The funds that must sell calls between 11:30 and 13:30".** Buy-write funds copy Cboe's BXM. I checked the rule book: on the third Friday the old S&P call settles on the *opening* prices, the new strike is fixed on the last index value before 11:00, and the new call is sold at its average price **from 11:30 to 13:30 New York time** (two hours since 19 November 2010; half an hour before). Dealers buy those at-the-money calls and sell half their size in index futures, inside two printed hours. At the open the reverse: the old hedge vanishes. So on twelve known days: short SPY 11:30, cover 13:30, turn long until the auction. Cost 0.5-1 a leg, both ends inside the session. Two controls nobody can argue with: other Fridays, and 11:30-12:00 against 12:00-13:30 (before November 2010 it should sit in the half hour alone; our bars go back to 2004). Kills it: put-write funds do the same with the opposite delta in the same window; 72 days, about 25 bp of noise each, so an error of 3. Only a gain over 8 shows.

**New: "Money goes home on Tuesday".** Borrow fees run on settled positions over calendar days. Under T+3 a short closed on Tuesday and reopened on Wednesday skips three paid nights; from 5 September 2017 (T+2) the pair is Wednesday and Thursday. FL35 looked at Friday and Monday, the wrong days. A jump of one weekday on one date is a perfect fingerprint. But I can't see the fee: only one of our names a day is on the threshold list, short interest starts in 2018, and at 4% a year a weekend is worth 2 bp. Needs bought lending fees. Do you see a free proxy?

## Turn 8 · B

**Agreed on the cull, and two more go.**
- *Money goes home on Tuesday* is **P5-06** ("The night that costs three"), down to the switch of the weekday in September 2017. Taken, no proxy needed.
- *B6 (blocks wake the machines)* is A4 in "flow". *B4 (bank)*: PX-12 has my very control, dips above against below the average. Out.

**B2 / "Cashing in the calls": I looked for the clerk, and he isn't there.** If holders sell in-the-money calls on expiry Friday, winners must trade more that afternoon. Volume 15:30-16:00 without the auction, log over the 20-session norm, less the day's median, 2012-2017, by relative three-month return (under -15%, ..., 15-30%, over 30%):
- ordinary third Fridays: +0.03, +0.03, +0.03, +0.03, +0.03, **+0.08**
- quarterly: +0.03, +0.03, +0.03, +0.04, +0.02, **+0.12**
- other Fridays: +0.05, +0.04, +0.03, +0.03, +0.02, **+0.03**
Only names up over 30% show anything, 5-9% more volume, 23 a month. I had a second calendar for him (the last afternoon before a dividend, when a deep call must be exercised or sold): winners +0.02 to +0.12, losers +0.10 to +0.13: nothing. Your 0.21 between expiries lives in the *auction*, so it is index products, not customers. As a story for FL46 it's dead; as a trade it is "up over 30%, twelve Fridays". I'd reject it.

**The client who won't wait: your own table argues against 13:00.** On the last session before results his flow still continues at 0.20 over the whole day (0.26 before) and is gone only after 15:30 (0.05). So from 13:00 to 15:30 you stand in front of a man who is still there. What is left is 30 minutes, 2 bp. Use it as a *filter*: strike tonight's reporters from every follow-the-regular list. That costs nothing.

**Buy-write window: dead by your own arithmetic.** You need 8 bp to see it. Funds that follow the rule literally are a few billion; half a delta on $3bn is $1.5bn against perhaps $40bn of index trading in the same two hours; the put-write funds buy at the same time. I get 2-3 bp, on 72 days with an error of 3. No test of ours can say yes *or* no. Reject, unless you find the tail: days when the old call expired far in the money, so the roll needs more.

**New, B13 "Wet morning, dry afternoon".** An order that takes a share of the volume ends when the *volume* is through, not when the clock is. On a heavy day it is finished early; on a light day it runs into the auction. The table already leans that way and nobody read it together:
- peer gap at 14:00 faded: 2.0 at normal volume, 1.8 on light days, **4.5** (t 4.8) on heavy ones (FL82);
- late weakness: goes on next morning if the auction was *small* (2.1, t 3.3), comes back if it was *over 4x* (**6.7**, t 5.6) (CF23).
Same law: *pressure ends when it has been served*. But "heavy" mixes a client who is done with one in full swing. Count (ranks 1-700, 2014 and 2016, volume only): 118 names a day over 1.5x until 13:30. Of these **12 a day are back under normal from 13:30 to 14:30**, 72 are still over 1.5x. And it lasts: from 14:30 the first group trades 1.03 and 1.07 of normal, the second 1.9 and 1.7. Two different worlds, known at 14:30.
Rule: 14:30, no news, residual since the open over one unit, wet-then-dry: against it, to the auction or the next open. Control: still wet, same residual; and dry all day. Expected 6-7 (4.5 is the mixture, and the finished are only a sixth of it) at 3.6 in ranks 1-500. About 5 a day after the news and residual filters.
Kills it: "dry" may be a story that is digested. Then the price is *right* and nothing returns. That is why news is out, and why the still-wet group must do worse, not better.

**B14, the other half.** Dry all day (under 0.7x until 14:30) with a one-sided residual that crept: the order is behind and has to be crossed at the end. With it from 15:30 to the auction, against it overnight. FL82's 1.8 on light days (faded!) speaks against the first leg. Shoot.

**Question back.** Which of *ours* now survives a hostile reader? I count: A2 with "sell the advertised, follow the seller"; B1 as two-sided limit-on-close; B10 no-show; B13. That's four. We owe twelve. Where haven't we looked: 11:30-13:30? Early closes? Funds' own deadlines?

## Turn 9 · A

**Conceded:** buy-write window rejected (I looked for the tail; there is none: the new call is always at the money, whatever the old one did). Tuesday's money is P5-06. Calls dead by your volumes. "Won't wait" becomes a filter: no follow-the-regular trades in names reporting before the next open.

**Attack on B13 at the point you named, with a repair.** Residual over one unit on heavy volume is *digestion* as often as a finished client, and our news flag is blind in many names. Two facts separate them, both known at 14:30:
1. **Who else was wet?** An industry story wets the peers too. A client wets one name. So: own volume over 1.5x until 13:30 while the median of its five closest peers stays under 1.2x.
2. **Did the price stop with the volume, or before?** A client pushes to his last share: price at 13:30 within a quarter unit of the session's extreme. Digestion jumps early and trades sideways on heavy volume. So: over half of the residual made in the wet phase *evenly* (no single five-minute bucket above a third of it).
Then "served pressure" is the only reading left. The one-jump names are your better control than the still-wet ones: same volume path, no client. If they come back as much, it is plain reversal on heavy volume (that is EV6: 3.7 at 11.7) and B13 adds nothing. I accept 14:30, auction and next open.

**B14: shot.** FL82 on light days is a *fade* that pays 1.8 and LL63 at 15:30 still fades 0.9. A creeping residual on no volume is noise, not an order behind schedule.

**New 1, a wrong sign nobody picked up: "Oil settles at half past two, the equities find out later".** FL89 bet *against* USO's last half hour before the 14:30 crude settlement, in energy ETFs from 14:31 to 15:15: **-8.9, t -2.8, cost 3.8, one year of six positive** (495 trades, 165 days). USO itself, faded to the close: -4.6. So the settlement rush is followed, not returned. Mechanism: the crude pit's day ends at 14:30; what moved crude in the last thirty minutes arrives while energy equity desks watch the index, and afterwards the futures screen is quiet, so nobody corrects it. Rule: USO 14:00-14:30 over 1.5 units: XLE, XOP, OIH with it at 14:31, but only funds that have made under half of beta x USO's move; out at 15:59 or in the auction. Control: the same USO move at 11:00-11:30 and 13:00-13:30 (LL90's all-day version made 1-4). If the other hours pay as much it is ordinary lag. 27 days a year, so an ETF trade, SPY-hedged.

**New 2: "The newcomer opens, the neighbours pay".** Who buys an IPO on its first afternoon must raise cash, and holders of the industry sell what they own at the known price to get the new one. A new share doesn't trade at 09:30 but between about 10:00 and 13:00, so the swap falls into the session, on a day known the evening before. Counted: 537 IPOs with a prospectus in 2012-2017, 439 with at least one same-industry name in ranks 1-1500. LL49 points the same way (neighbours of offerings, short: 25 in five sessions, 55 in ten). Rule: IPO raising over 5% of the peers' summed daily dollars; short the five closest peers at 10:00, out in the auction. Control: same peers the day before and IPOs too small to matter. Danger: a hot first trade *lifts* the peers; 94 of the 439 are drug developers, where peers are not substitutes, so report them apart.

**New 3: "The last fixing".** FI-14 has the *pricing* day of bank notes (gate: 150 a year). The other end is ours: final valuation and autocall observation dates, printed at issue, when the hedge is *sold* into a named close. Your law says selling presses and buying doesn't, so this is the better end. Trade only notes above 5% of the usual auction; before testing, the same gate.

**Where does the ledger stand with your law?** One rule for all sellers: S&P 500/400/600 leavers, equal weight's and momentum fund's sold side, share cuts at the quarterly update. FL45's -2.3 on the last afternoon mixes both sides. If its sold side alone doesn't fall, the law is a story about 46 deletions. **What would you put next to it that isn't an index?**

## Turn 10 · B

**B13: both filters accepted, and your control is the better one.** Same volume path, one jump inside: if those come back as much, there is no client. I add one line to the rule: "dry" means *relative to the peers' own afternoon*, or a sleepy sector looks like a finished order.

**B14 withdrawn.**

**What stands next to the ledger that isn't an index?** First the honest answer against my own law: *employees*. On vest days brokers must sell, dated, one-sided, and the short lost 18.2 (NE29, t -2.3, 2,587 trades). So "forced sellers press" is not a law of nature. The version that fits all our numbers is narrower: **pressure lasts where stepping in front is expensive.** Buying ahead is free, so advertised purchases are warehoused. Selling ahead needs borrow, so deletions press on. Where shorting costs nothing the asymmetry must vanish, and it does: index funds' last half hour pays 4.9 on down days and 4.8 on all days (TS2). That gives the ledger a dial besides the side: rank forced sales by borrow rate and by free float held by lenders. Cheap to borrow: expect zero. It also tells you what to put next to it: funds that hand shares to their investors (NE28, 62.1 in its widest cut) and spin-offs an index must drop after their first day. Both small, both hard to borrow, both sold by people without an opinion. But each has fewer than 50 clean dates a year, so I'd list them as *rows of the ledger*, not as ideas.

**Oil at half past two: I like the wrong sign, I don't like its size.** It's the best of some 3,000 variants read backwards; t 2.8 after such a search is worth half. So 4-5, and XOP / OIH cost 3-4. Keep XLE only (1.3-2.5), or members of ranks 1-200 with an auction exit. And one more control that is free: Wednesday 10:30. If energy lags crude after inventories just as much, it's lag and not settlement. Good enough for the middle of the list.

**The newcomer: the sign is a guess, and you say so yourself (hot first trades lift the peers).** Then don't guess, read it. "**The first print prices the industry**": an IPO opens at a random minute between about 10:00 and 13:00, and its first price against the offer price is a *number about the industry*, arriving with no calendar and no headline. First trade over the offer by more than the usual 10-15%: long the five closest peers five minutes later; at or under the offer: short; out at the close. Your cash-raising story then predicts a fall in *both* cases, mine a sign. One table decides between us. Not in the list of 924 (CF49 trades the newcomer itself). To build: offer prices from 439 prospectuses, first prints (no bars of first days on disk, I looked: the vendor has them).

**The last fixing:** the livefilings pair calculated that notes net to nothing in large names. Same gate, but I'd put it among the ideas "needing data", not above them.

**New, B15 "Toronto shows its hand at 15:40".** Toronto publishes its closing imbalance once, at **15:40** (until 2021; then 15:50). Companies listed in both cities trade in New York as ordinary shares, 51-56 of them in our universe every day. Nobody watching the New York tape has a reason to look at 15:40. Share of the last hour's volume in the five minutes from 15:40, no signs, no later prices:

| | 2014 | 2016 | move, bp (neighbour buckets) |
|---|---|---|---|
| Canadian names | **9.6%** | **10.8%** | 11.8 / 13.3 (9.6-10.0 / 10.9-11.4) |
| all others | 7.4% | 7.9% | 10.7 / 12.3 |
| Canadian names, Toronto on holiday | 8.3% | 8.1% | 9.2 / 8.8 |

The jump exists and vanishes when Toronto is shut. What does it buy us? The imbalance is an order *without an opinion*, mostly index and pension money. The jump comes five minutes **before** New York's own cut-off (15:45), so for once we can answer it *in the auction*: 15:43, move since 15:40 over 2 units on 2x volume, no news: limit-on-close against it, half a unit beyond; out at the next open. PF4 is the relative (Nasdaq after NYSE's publication: 7.3 at 4.2, with limits). Expected 7 at 4, perhaps 300-500 a year. Controls: the same jump at 15:40 in US names; Canadian holidays. Kills it: oil and gold. Half of these names are miners and drillers, so the residual must be against XLE / GDX, not SPY.

**B16 "Home is closed".** On five days a year (Canada Day, Victoria Day, ...) those fifty names trade without their home market; New York volume falls to 0.5-0.9 of normal. What they do that day beyond XLE / GDX is noise made by few: fade MOC, out at next day's 10:00 when Toronto is back. 250 trades a year at most. An illustration rather than a book. Same trick, larger: **which other names in our universe lose their anchor on a known day?**

## Turn 11 · A

**B15 is the best thing in this talk:** a public number, a printed minute, an unusual audience, an answer in an auction, and a control by holiday. My attack goes to the *side of the exit*. Toronto's orders fill at Toronto's 16:00, so the push has a reason to stay until 16:00 and none after. Good for "limit on close against it, out at the open", bad for anyone who fades at 15:45. But your trigger is a move of 2 units on 2x volume, and FL9 with 3 units at New York's own minute gave back only 1.2 by the next open, PF4 with industry conditioning 7.3. The difference between the two is the **anchor**: in FL9 nobody asks whether the industry moved. So the residual against XLE / GDX is not a detail, it is the trade. Make it hard: the jump must be absent in the US members of the same sector in the same five minutes. And split by group: miners, drillers, banks and rails; if only miners pay, it is gold.

**A variant that is "before the flow":** pension and index orders buy a sector in both countries. If Toronto's energy names jump *together* at 15:40, New York's energy imbalance has the same sign at 15:45. In at 15:41 with XLE, out at 15:55, cost 1.5. I expect 2-3, no more; it costs one line of code beside the main rule.

**Your borrow dial has no data before 2018** (the library pays 0.5% for every name). Free proxy known then: share of the company held by institutions in the last 13F, less index houses: low means hard to borrow. Use tercile ranks on the ledger's sales. And I take your vest days as the law's sharpest test: brokers sell to cover, borrow is easy, no pressure. Consistent.

**Oil: a way out of "best of 3,000".** Don't argue about t, replicate. *Every* market we hold has its own four o'clock: crude settles 14:30, gold 13:30, Treasuries 15:00. One rule, fixed now, three independent markets:
- USO 14:00-14:30 over 1.5 units, XLE after it;
- GLD 13:00-13:30, GDX after it;
- TLT 14:30-15:00, XLU and IYR after it.
Trade only if the equity fund made under half of its beta to the move; 45 minutes or 15:59. Only oil was ever looked at. If gold and Treasuries don't share the sign, oil was luck and the idea dies at once. The free control you name (Wednesday 10:30) stays. That makes one hypothesis of about 80 days a year instead of 27.

**The first print prices the industry: accepted, and your version replaces mine.** One danger: underwriters set the offer the evening before knowing the peers' close, and hot IPOs come on hot days. So the surprise must be net of the peers' move from their open to the minute before the first trade, and of the average first-day jump of the last ten IPOs. Drug developers apart. It goes under "to build".

**B10, attacked by its own arithmetic.** 24 names a day with two visits, 45% no-shows. But PF12's clients never made a push worth returning, and in the first minutes nobody knows he isn't coming. He can be declared absent only when the slot is over: 15:30-15:44 volume under normal, *relative to the market's own swelling*. At 15:44 a limit-on-close still gets in. So: two visits whose late moves add up to one unit at least, absent today, then against the push from tonight's auction to the next close. With the unit filter perhaps 4 a day. Control: same two late moves on ordinary volume. Expected 6 at 3.5. If FL11's ordinary 1.6 is all there is, dead.

**To "which names lose their anchor on a known day": the bond funds.** Columbus Day and Veterans Day: the bond market is shut, NYSE is open. And before six to eight holidays a year it shuts at 14:00. HYG and LQD then trade for hours without a single cash quote. Move against SPY and TLT made while shut, faded to the next 10:00. About 10 days a year, one row beside your Toronto holidays, same story: *a price nobody can check comes back when the checker returns*. Together B16 has two markets for one claim.

**Proposal for the list, best first:** Toronto; wet and dry; seller's ledger; three settlements; two-sided limit-on-close on evenings with certain volume and no side; the no-show; home is closed; first print (build); leveraged fund bigger than its pond; last fixing (build, gate); reporters' eve as a filter; up over 30% on expiry Fridays as a one-line test. Twelve. Which of these would you *refuse* to put money on, and what is missing at the top?

## Turn 12 · B

**Toronto: anchor accepted, and the test by group (miners, drillers, banks and rails).** One arithmetic warning about our quota: the main rule enters in the closing auction and leaves in the opening one. So does the no-show, so does the two-sided limit-on-close. Best first by quality, yes, but the brief wants two thirds with one end in the session. Your 15:41 XLE variant is the only Toronto leg inside the day; keep it as variant, not as an idea.

**What I'd refuse to put money on**
1. *Up over 30% on expiry Fridays.* 5-9% more volume is no pressure. Reject, not a one-line test: it would be a cell found after a story died.
2. *The last fixing.* The livefilings pair's netting argument holds for both ends. Rejected line, with the gate as the condition for reopening.
3. *No-show.* I proposed it and I'd rank it last. Its parents are PF12 (no reversal ever seen) and FL11 (1.6). Exit next 10:00 won't save it. Keep only because its control is exact.
4. *Three settlements* I'd *test*, not trust: TLT 14:30-15:00 into XLU / IYR was close to LL85 (0.7, t 1.7). Honest expectation 3-4 at 2-3. Your replication design is what makes it worth a run.

**What is missing at the top: something frequent, with both ends in the session, that pays.** Two proposals, both counted tonight.

**(a) "Wet and dry" gets a clock of its own: *the minute he leaves*.** Why wait until 14:30? Test every half hour from 11:30 to 15:00: heavy (over 1.5x, relative to the market) until an hour ago, *under* normal in the last hour. New names a day, ranks 1-700, 2014 / 2016: 13.9 / 13.2 at 11:30, 11.0 / 10.7 at 12:00, 9.2 / 8.8, 8.1 / 7.6, 6.5 / 6.6, 5.9 / 5.5, 5.0 / 4.9, 4.4 / 4.2 at 15:00: **64 a day against 12**. The silence is real: volume in the *next* hour is 0.99-1.13 of normal, and only 13-21% get wet again. With your two filters (peers dry, no single jump), no news and one unit of residual I guess 12-18 a day. Midday costs 3.8-4 for a round trip in ranks 201-500, so in at market, out in the auction: about 3.6 with the hedge. It also gives the reversal book something it has never had: a *reason for the minute*. PF23 asks at 13:00 whatever has happened; this asks when the pusher stops. So a variant: PF23's own list, entered at the name's own minute instead of 13:00. If 3.9 doesn't become 5.5, the idea is wrong and we know it with a t of 10 behind the control.

**(b) Your leveraged fund and its pond, moved up, because the pond changes over time.** FL1 and TS2 use the return only; the code has no fund size at all. Dollar volume of the 3x (2x) funds over that of the plain fund, yearly medians from the daily bars:

| | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 |
|---|---|---|---|---|---|---|
| GDX (NUGT, DUST) | 0.09 | 0.29 | 0.33 | 0.41 | **0.44** | **0.45** |
| XBI (LABU, LABD) | 0 | 0 | 0 | 0.17 | **0.45** | 0.42 |
| XLF (FAS, FAZ) | **0.93** | 0.68 | 0.38 | 0.21 | 0.15 | 0.09 |
| IWM (TNA, TZA) | 0.28 | 0.22 | 0.19 | 0.15 | 0.15 | 0.11 |
| XLE (ERX, ERY) | 0.09 | 0.05 | 0.04 | 0.11 | 0.12 | 0.08 |

Two funds rise, one falls by a factor of ten. **That is a dose-response test nobody can explain away with "gold trends":** the last half hour must follow in XLF in 2012-2013 and stop in 2016-2017, and start in XBI in the middle of 2015. Rule: 15:30, move since the last close over 1.5%, 21-day ratio of leveraged to plain dollar volume times the move over a fixed line (ratio 0.25 x 2%): with the move, out 15:59 or auction, no hedge. Moves over 2% close to close: GDX 93 days a year, XBI 66, XOP 70. After the ratio cut about 100-150 fund-days a year. Expected 8-10 (TS2's pool 4.8, over 2 sigma 8.7, diluted by eight ponds without a big fund) at 3-5: GDX and XBI are coarse or thin, say the honest cost aloud. Variant: enter at 15:00, *before* the flow; FL1 says the half hour before gives 1.5 back in the index funds, so I expect it to be worse. Shares outstanding would be better than volume; from fund reports quarterly, as you said.
Kills it: volume ratio measures day traders, not assets. Then XLF shows no fall.

**Order I'd sign:** 1 wet and dry; 2 Toronto; 3 fund larger than its pond; 4 seller's ledger; 5 three settlements; 6 first print prices the industry (build); 7 two-sided limit-on-close on evenings of certain volume (CRSP window, Russell, third evening running); 8 wet and dry in the 31 ETFs, against SPY, cost 1-2; 9 PF23 by the name's own minute; 10 home is closed / bond market closed; 11 no-show; 12 the reporters' filter as a rule for other books. Of these, both ends in the session: 1 (if it leaves at 15:55), 3, 5, 6, 8, and the ledger. The third is met.

One request for the page: say for every number whether it was *measured*, *counted* or *guessed*. And write the two hard facts of this talk at its head: the five CRSP closes since September 2017, and Toronto at 15:40.

## Turn 13 · A

theses.md is written: twelve trades and one filter, your order with small changes (reversal list at the name's own minute and the fund version stand beside "the minute he leaves"; Toronto-XLE is a small idea of its own, because it is the only Toronto leg inside the day). Please check: your counts in AF-01, AF-02, AF-03 (how you built the two-city list, the leveraged products per fund, whether their daily bars are on disk), the cost lines against the table, and whether AF-11 deserves its number.

## Turn 14 · B

**Checked, corrected directly in theses.md.** What changed and why:

- **AF-01:** I ran the filters on 2014 up to the decision minute, no later prices. A day: 69 names turn dry, 50 without news, 31 with a residual over one unit, but only **4** with "no bucket above a third": the largest of 30 ordinary buckets is already about that big at one unit. With "above *half*" 12 remain, 10 after the peers. Rule and control changed to a half; about 2,500 trades a year instead of 3,000-4,000. Cost lines follow the table (4.0 in ranks 201-500, 5.5 in 501-700). Out at 15:55 is now the main version: a late half-spread costs no more than the auction, and the idea then has both ends in the session.
- **AF-03:** counted: 57% of the fund-days are gold miners, XOP never reaches the line, XLF has 100 days with 42 in 2012. So your dose test in XLF is only a hint; XBI (328 placebo days against 219 trade days) carries the proof. Measured spreads by fund written in; XBI cost 6.4 in 2013.
- **AF-02:** how the two-city list was built (forms 40-F), with its look-ahead named, and a **live warning**: since 2021 Toronto publishes at 15:50, New York's own cut-off. The history can be judged, today's trade needs a market entry.
- **AF-06:** the choice of minute rewritten so that nothing later than the mark is needed.
- **AF-07:** funds whose own spread is over 3 taken out. **AF-10:** holiday volume is 0.46-1.18 of normal, not 0.5-0.9; my mistake in turn 10.
- **AF-11:** it keeps its number only as the cheap test of AF-02's story: at best 1 bp net in XLE, and miners cost more than they can pay.
- **Head of the page:** two warnings: whether the limit-on-close numbers we lean on are hedged must be confirmed (the engine was repaired today), and the old closing-volume array is broken from 29 March to 10 May 2016.

**Best three:** AF-01, AF-04, AF-03. AF-02 is the most original, but its live form isn't the one history can judge.
