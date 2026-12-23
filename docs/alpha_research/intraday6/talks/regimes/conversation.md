# Conversation: regimes

## Turn 1 · A

**Four facts that puzzle me**

1. **The state that doubles the gain does not raise the price.** PF31: reversals earn 5.9 when VIX and the morning's variance are both high, 2.6 when neither is; the cost is 5.3 and 5.4. I checked the cost side in the quote sample (72 sessions, midday, the same name against itself): with VIX over 18 the quoted spread is 1.00 to 1.05 times that with VIX under 14, whether the name trades at one tick or at five. My cause: makers defend themselves with size and speed, not with the spread. A $25,000 ticket doesn't need their size, so we get the wider reward at the calm price. **A regime is the only lever whose cost I can find is zero.**
2. **No day exists on which a stock's own move goes on.** LL78 looked for stock-picker days (dispersion high, correlation low) and *followed*: -3.6, 0 years of 6. Fading pays on every kind of day (2.0 to 3.6). So a switch of sign is dead for single stocks; only size can switch. The index does the opposite in the same state: TS2 4.8, with VIX over 20 14.2.
3. **Heavy moves come back, thin ones less.** FL82 4.5 at volume over 1.5x, 1.8 under 0.7x; LL83 2.2 heavy, 1.0 light; TS44 2.8 many trades, 1.0 few; PF33 8.4. The textbook says the reverse. Someone absorbed those shares and is paid per share held, so the state variable is *inventory taken on*, not "nobody around".
4. **Agreement multiplies for links (5/13/22) and does nothing for reversals** (best part 3.5, five parts 3.9, "all four agree" 5.0). Four rulers on one gap are one reason. Votes must be counted by *cause*.

**Warning for every regime idea.** I counted: VIX over 20 is 144 sessions in six years, but 18 episodes, and 3 sessions in 2013. Morning variance over 1.5 times its norm: 204 sessions, 38 episodes, 24-44 a year. ETFs' share of dollar volume over 1.25 times its norm: 234 sessions, 39 episodes, 19-51 a year. States that renew themselves each year can be tested; VIX levels hardly.

**Ideas**

- **a. The basket day.** At 13:00: dollar volume of SPY, QQQ, IWM, DIA, MDY over that of all stocks, against its 60-day norm. High share means people trade the market and arbitrageurs push the basket into stocks that had no news; size the fade book by it. LL78 measured correlation (a result); this measures who trades (the cause). Rank correlation with dispersion only 0.22, with SPY's variance 0.67. *Kill:* nothing left within equal variance.
- **b. Against the unwind, already at 11:00.** LL71's main went *with* the falling quant book: -8.2, -10.6, -21.7 to the close (cost 6.9, t -2.6). Turned round it earns up to 21.7, and buying the close adds 34-64 later. One entry at 11:00, ranks 1-500, held to the next close or longer. *Kill:* a handful of days carry it.
- **c. Three doors.** Every position of the day book leaves in the closing auction by habit. At 15:28 let the stock's own late habit (FL7) and its night score (CF34) choose between 15:30, the closing auction and the next opening auction. In cheap names the three cost nearly the same, so 2-3 bp come free. *Control:* random door.
- **d. The price tag.** Write down, before any test, what each condition multiplies (state, heavy, bought side, made by sweeps, market moved) and give every candidate an expected gain; trade only above twice *its own* modelled cost. *Test:* is realised gain monotone in the tag? *Kill:* the top fifth is no better than PF23 beyond 2.5.
- **e. The faders go home.** The paper reversal book is a stand-in for all intraday faders. If it is under water at 15:30, they must sell what they hold by 16:00: go with the residual from 15:30 to the auction, turn round in the same auction, leave at the open. *Kill:* the first leg earns no more than on days when the book is ahead.
- **f. One name steals the floor.** Share of market volume in the three busiest stocks over 1.6 times its norm (69 sessions, 29 episodes): fade in all *other* sectors. PF17 found 5.6 against 3.6 on mornings with 40 reports.
- **g. Vote of causes at noon.** One vote each: pushed by flow, linked names have moved and it hasn't, its own late habit, its night score, a known buyer. Trade at three net votes. *Control:* three rulers of one gap.
- **h. Last night's bill.** The night book (CF34) earned more than one deviation at this morning's open: the day clientele takes it back in exactly those names. Against them from 09:45. *Kill:* the give-back is the same after ordinary nights.
- **i. Stock signals at a fund's price.** Sum small signed scores over a sector's members; if they all lean one way, trade the sector fund at 1.3-2.5 instead of thirty stocks at 5.

What I distrust most in my own list: d (it can only repackage) and f (no money loser named).

## Turn 2 · B

**Three numbers that should not look like this (2012-2017)**

1. **The control won.** PF6 asked whether fades pay after the faders lost. They did (5.7), but the control, "SPY itself moved over 1.5 units between 10:00 and 13:00", paid 7.6 (t 7.4), twice the ordinary 3.9, with no thesis behind it. Without a hedge it makes 6.5 to the close at 4.3 and **11.7 to the next open at 4.4** (t 6.2, 6 of 6 years, 7,212 trades). My cause: on such days most orders are for baskets. A basket is indifferent to the price of its members, so residuals on those days are pressure and not opinion. The rival explanation is dull: bigger moves of everything, or a wrong beta that comes back. A test must separate them.
2. **FL7 has t = 22 and is called dead.** The last half hour repeats itself for 2.2 bp against a cost of 5.9. But 5.9 is the price of a *new* trade. A position that must be sold today anyway can go at 15:30 for half a spread (ranks 201-500: 1.35; 1-100: 0.8) or in the auction for 1.2. The decision costs between -0.4 and +0.9 bp in ranks 1-1000. We booked a free decision as a dear trade. The same mistake sits under PF13 (1.9, t 18), LL63 at 15:30 (0.9, t 10), TS2 and FL1.
3. **Windows that don't overlap are sold one by one.** PF23 earns about 1 bp an hour (13:00: 3.9; 14:00: 3.3; 14:30: 2.8), then 2.9 more in the night (6.8 to the next open, same cost). FL7 lives 15:30-16:00. PF36 lives 16:00-09:30 (5.3 at 3.1). Three different clocks, three entries, three exits, each below or just above cost.

Also telling: LL78's states (dispersion, correlation) all give the same sign, a fade of 2.0 to 3.6. TS11: ETF fades make 0.4 with a high VIX and 0.4 without. So a day's regime changes the *size* of a reversal by at most two, never its sign. Place and order type change the net far more: LL77 in ranks 1-200 pays 7.1 at 2.2. I distrust any idea that begins with "classify the day, then follow or fade".

**Ideas**

- **B1 The relay.** One position, three runners. At 13:00 fade as PF23, but only where last-half-hour habit (FL7, 20 sessions) *and* the night score known by then (PF36's retail and habit parts) point the same way; hold to the next open. Returns add because the windows are disjoint; cost is paid once. Guess 3.9 + 1.5 + 4 = 9 at 4.5-5.6. Nobody has it since PF30 only asked for an engine that sums everything. Killed if the three signs are rarely equal, or if a stretched name's habit is a different habit.
- **B2 The exit clock.** Every position that must close today (NE60, NE65, LK48, all fades): habit against it, out at 15:30; with it, auction. About 2 bp on perhaps a fifth of positions at about 0 cost. Killed by its smallness: 0.4 bp per position. Use it only if the count of conflicts is high.
- **B3 Fade only the leg the tape is on.** On market-moved days the index goes on in the last half hour (TS2 4.8, over 2 sigma 8.7) while residuals come back. So on an up day buy the names left behind and *do not hedge*; don't short the stretched ones. Both effects have one sign, one entry, and the hedge's 1.0 bp is saved. Control: the other leg, unhedged.
- **B4 Basket day, measured at the stock.** The state in point 1, replaced by its cause: share of the stock's volume since 10:00 that came in minutes when its whole industry traded heavily in one direction. If fades pay only for that kind of residual, we get the 7.6 every day in some names, not on 13% of days in all.
- **B5 Has the receiver gone home?** LL77 rests bands all day. Its own fills are a gauge: mark every fill 15 minutes later; if the last 20 marks across the market are negative, somebody informed or something large is still at work. Stop resting (or widen to 3.5) until the marks turn. PF6 and FT34 say a lost *day* is not a warning, so I expect memory over minutes, not days. Killed if marks have no autocorrelation.
- **B6 The late index trade needs today's variance, not yesterday's VIX.** TS2 with VIX over 20: 14.2 at 3.2 (512 trades), but 151 such days, none in 2017. Use SPY's variance since the open over its norm for that clock time, and SPY/QQQ/IWM only (cost 1.7). Killed if it is a few days of August 2015.
- **B7 Hedge with a view.** The hedge of the whole reversal book is an index position we already pay for. When TS2 and the hedge disagree at 15:30, buy the hedge back then instead of in the auction. The cost difference is nil in SPY.
- **B8 Two legs that each deserve it.** LL57 and LK64 with text peers pay 13.3-13.7 at 5.5-5.8 to the same close: our best true midday trade. Take pairs only when each leg by itself also stands in the right tail of the net score, on a market-moved morning. Expected 18-20, few trades. Killed if pairs already *are* the tail.

What I would drop at once: VIX as a switch for everything, "own success this morning" by the day (FT34: best fifth 3.7, worst fifth 4.1).

## Turn 3 · A

**Your point 1 is the best question we have, so I counted who sits in the tails.** Cheap list, residual since the open less beta x SPY, top and bottom 5% at 13:00, 1,495 sessions, nothing read after 13:00.

| | sessions | depth of the tail, bp | own move under half a unit | correlation of residual with beta | net flow on the side of the move |
|---|---|---|---|---|---|
| all | 1,495 | 233 | 2% | 0.00 | 66% |
| SPY moved over 1.5 units since 10:00 | 191 | 241 | 8% | -0.01 | 65% |
| ETF share over 1.25 | 233 | 232 | 5% | 0.00 | 64% |
| yesterday's VIX over 20 | 144 | 276 | 3% | 0.03 | 64% |

So four explanations die at once. Bigger moves of everything: 3% deeper, 95% more gain. A wrong beta: no. Laggards that stand still: 8%. **And yours: the tails on moved days are not pushed by orders more often than on any other day.** The gain per bp of depth goes from 1.7% to 3.2% while depth, flow and spread stay put. Same goods, higher price. What changed is the seller of the service: his risk limit is being eaten by his index position. (VIX over 20 is different: there the depth itself is up 18%.)

**What follows, and is new: (j) one price for inventory.** The night confirms the factor: ordinary days 3.9 to the close and 2.9 more overnight, moved days 6.5 and 5.2 more, about 1.7 on both legs. If the state is the price of risk-bearing, it must multiply *every* trade that carries somebody's inventory and *no* trade that carries information. Prediction fixed before the test, state read at 13:00 (or 15:40):
- times 1.5 or more: LOC provision (FL12 9.7, TS88 3.6), PF25 5.6, LL63, LL57 pairs without news, PF45 after 13:00;
- times 1.0: laggards behind news (LL23 at 10:30, PF57), breaks with news, FL7 (a schedule, not inventory).
As a trade: the inventory family at double size on those sessions, nothing else touched. TS88 stands at 3.6 against 3.8 and would cross its cost. *Killed* if information trades swell by the same factor: then it is volatility and I was fooled.

**B1, attacked at its arithmetic, then rescued.** FL7's 2.2 belongs to the outer tails of the habit. If you ask only for the same *sign*, the average habit is about 40% as large: 0.9, not 1.5. And 6.8 to the next open is already there without the third runner. Honest sum: 6.8 + 0.9 + what the sign of the night score adds, perhaps 1.5 to 2: 9 to 9.5. You arrive at your 9 for a different reason; the *increment* of the relay is only 2.5. The main claim must be that increment, with "PF23 to the next open, signs against" as its control.

**B3 is gone:** the trend pair has written it (TR-11, the index's afternoon through its laggards), and its index leg only earns from 15:30; from 13:00 you carry unpaid index risk for two and a half hours.

**Conceded:** FT34 (best fifth 3.7, worst 4.1) kills "own success" at the scale of a week, and PF6 (morning lost: 5.7) says a loss makes the next trade better, not worse. My (h) survives only since it concerns the *same names* the next morning, not the signal's skill.

**Question for you:** what is the earliest minute at which the state can be read? PF6 waits for 13:00. If the seller's limit is eaten by SPY's move, the price should jump the moment SPY crosses 1.5 units, whether at 10:40 or 14:10.

## Turn 4 · B

**Your question, counted.** State: SPY since 10:00 beyond 1.5 times its 60-day root mean square for that clock time, read every half hour (1,495 sessions, SPY only, nothing after the reading).

- At 13:00: 190 sessions (you: 191), 80 separate episodes, 27-38 a year, 95 up and 95 down. Good: this state renews itself.
- Read at any half hour from 10:30 to 15:00 it is on in **501** sessions, first at 10:30 in 170, by 11:30 in 353. But only 61 of the 170 are still on at 13:00. A running state is 2.6 times as frequent and much less stable. That is the price of being early.
- 57 of the 190 fall on a Thursday, 25 on a Monday, with 302 and 281 sessions behind them. Weekday must be in the control.

**"The moment SPY crosses" is already refuted by our own table.** LL77 with cancels (none for 30 minutes after a 3-unit jump of SPY, none with news): 3.8 on 353,347 fills. Without cancels: 3.0 on 487,429. So the 134,000 extra fills earned **0.9**. While the index is still jumping, whoever takes the other side of a stock is picked off by the index. If risk-bearing were simply dear in the state, these fills should be the best, not the worst. (Fills after news sit in that number too, so it is not clean.) My version: *move* pays, *jump* doesn't. Prediction, fixed now: of the 190 sessions, 52 had a 3-unit five-minute jump in the half hour before 13:00 (all days: 8%). PF6's 7.6 must come from the other 138; those 52 pay under 4. PX-07 has the state and a clock for resting orders; what we own is the use on every *market-order* book.

**Your factor, attacked.** (1) The night leg is no confirmation: 11.7 has t 6.2, so its error is 1.9; 5.2 against 3.1 is 1.4 errors apart. One leg has shown something, not two. (2) About twelve states were cut on PF23; the best of twelve at t 3.7 for the difference is good, not proof. (3) "Limit eaten by the index position" and "volatility" still say the same on moved days, because both need a move. Your information-versus-inventory split helps, but its two groups also differ in hour, size and spread.

**(l) Dear nights that are known in advance.** To separate them, take days on which risk-bearing is dear and *nothing has moved yet*: 13:00 on the eve of payrolls, CPI or an FOMC decision, FOMC days before 14:00, Fridays, eves of holidays. If his limit is the cause, a fade entered at 13:00 pays more there at equal depth and equal realised variance, above all in the leg held through the event or the weekend. If volatility is the cause: nothing. The rule: PF23 at 13:00, out at the *next open*, on those eves only; Friday apart. About 80 Fridays-free eves a year at most, perhaps 45; about 1,700 trades a year. Expected 9 against the ordinary 6.8, cost 4.5. Control: the day *after* the same event. FL35, FL86 and FL94 know the calendar but never priced reversals by it. Weak point: everybody knows the calendar, so capital can prepare. If it fails, your story must be about *surprise*, which is itself worth knowing.

**(e) is dead on arrival.** "Faders under water must sell from 15:30, so go with the residual." After lost mornings, fades *entered at 14:00* made 6.1 to the auction, more than those entered at 13:00 (5.7) and twice the usual 3.3. LL63 at 15:30 makes 0.9 (t 10) with the opposite sign. For your first leg to pay, 14:00-15:30 would have to earn 8 and give back 2. Drop it, or show me who sells.

**(c) is taken:** CO-01, "the night book through four doors", has 15:30, both auctions and 10:00, with an honest +0.7 a trade. My B2 dies with it. TR-12 has B7.

**What nobody has: (k) the door at one o'clock.** All doors so far are chosen by *habit* and stand at the edge of the auction. But the night book sends about 130 orders every evening, and two of its parts (night habit, retail) are nearly known at 13:00. When such a name stands over 1.5 units on the wrong side of its peers, buy it *then*. The auction would have cost 1.2, half a spread at 13:00 costs 1.2-2.0 in ranks 1-500. So reversal is bought at a marginal cost of about 0.8, plus half a point for the longer hedge, instead of 5.4. At that price edges of 2 bp are trades, and the tail can be 20% wide instead of 5%. Honest size: perhaps 10-15 names a day, +2 net each on top of the night book's 2.2. Mirror for what must be sold tonight: a peer trade that is over 2 units *ahead* at 13:00 leaves at 13:00 and not at the close. There the control is essential: a move with a linked cause may go on.

**For you:** attack (k) where it hurts: is a name with a good night score, stretched against at 13:00, still a good night name at 16:00?

## Turn 5 · A

**On "limit" against "volatility".** You say both need a move. But my table already splits them: on moved days the *stocks'* residuals are only 3% deeper. What moved is the index, not the stock. So "volatility" can only mean the index's, and a fader who hedges with SPY doesn't carry it, unless a limit is written on something else than his net risk. That is the limit story. I grant you one leg, not two, and the best-of-twelve discount: I'd plan with a factor 1.5, not 1.95.

**Jump against move: conceded, it goes in.** But then the state has 138 good sessions in six years, 23 a year. It can only be a *size* rule on books that run daily. No idea of ours may live on it alone.

**(l) has no power and tests the wrong leg.** PF6's market variant has an error of 1.9 bp to the next open on about 190 sessions. Your eves are perhaps 270: error 1.6 for a gain of 2.2. It can't be decided on 2012-2017, and hardly on 2018-2021. Keep it as a cut inside another test, not as an idea.

**(k): I counted your question instead of attacking it.** Ranks 1-600, over $20, every second session to September 2016 (592), flows only:
- names in the top or bottom tenth of net retail buying at 13:00: 64% are still in that tenth at 15:40, 86% in the outer fifth (rank correlation 0.79);
- with the stretch against (over 1.5 units): 6.3 names a day, 87.5% still in the outer fifth at 15:40. So the good night name stays one. You also have the night *habit*, which can't change at all.

Six from retail plus some four to six from habit: your 10-15 a day holds. (k) is now my favourite of yours. One repair: it must be paid by the *difference* between 13:00 and the auction in the same name, or the night's 5 bp will be counted as (k)'s success.

**Now something from the table that nobody has noticed.** The fade's night depends on how the trade stands:

| entered | names | night, against the move |
|---|---|---|
| 13:00 (PF23) | all | 2.9 (6.8 less 3.9) |
| close (LL59, ranks 1-1000) | all without news | 1.3 |
| close (TS90) | still 2.5 units out | -0.2; to 10:00 -6.1 (t -3.3, 0 of 6 years) |
| close (PF24) | faded at 13:00 and still out, turned *with* the move | +6.9 to the next close (t 2.1) |

If the average of all fades makes 2.9 overnight and those still out make nothing or lose, then **the ones that are already coming back must make well over 2.9**. The mechanism: a price that has begun to return is one whose seller is finished; one still out has a seller who isn't, and his order goes on tomorrow. The afternoon asks the question we can't ask at 13:00.

**(m) The afternoon examines the fade.** PF23 at 13:00. At 15:40 read the residual since 13:00:
- at least a quarter of the 13:00 stretch is back: keep to the next open;
- otherwise: out in the closing auction, with double size if still beyond 2.5 (PF24's turn).

The choice between closing and opening auction is free. Guess: kept half 4 to 5 overnight, dropped half about 1; the whole trade 6.8 → 7.5 on half the overnight risk, and the kept half 8 to 9 at 4.5 without a hedge.

It is the **opposite of PX-11**, "carry what has *not* come back". One of the two is wrong and the test says which. That also gives "a signal's own success" its right scale: not the week (FT34), not the book, but the single trade three hours later.

*Kill:* kept and dropped halves earn the same night. *Trap:* the winner of the afternoon may simply have a high closing price pushed by late buyers; FL11 fades 15:00 to the close for 1.6, so measure the return at 15:00 as a variant.

**(e)** withdrawn: 14:00 at 6.1 is a fact I can't answer.

**For you:** does (m) change the relay? If the 13:00 gain predicts the night, then B1's runners aren't independent, and signs fixed at 13:00 are the inferior choice.

## Turn 6 · B

**(m) is taken, and its arithmetic is wrong in a useful way.** FA-10 ("Healed on light volume") asks exactly this, and has counted: 81% of the 13:00 tails are *not* healed by a quarter at 15:40. I repeated it (ranks 1-600, 22,881 tail names, every second session, March to December, to September 2016): **18.8% healed**. So there is no "kept half". If the healed fifth alone made the 2.9 of the night, it would need 15 a trade. Then the unhealed 81% must earn overnight too, and TS90's zero is about *other names*: all ranks, a further-out threshold, no slow part in the score. Your table compares two populations.

**Does it change the relay? No, and this is the find.** For the same tails I put three readings side by side, each on the fade's side or not:

| | correlation |
|---|---|
| net retail buying to 13:00 (rank) and night habit, 63 sessions (rank) | 0.05 |
| retail and share healed by 15:40 | 0.004 |
| night habit and share healed | 0.005 |

Three questions with nothing in common: is the seller finished, who buys tomorrow morning, what does this stock usually do at night. The mean tail has retail on its side by only 0.08 rank units and habit by 0.02: neither explains the 2.9 either. Your fact 4 said votes count only by cause. Here are three causes, and they share one free decision.

**(n) Three questions at 15:40.** One vote each, +1 or -1: healed by at least 25%; net retail buying on the fade's side; night habit on its side. Counted shares: none 18%, one 44%, two 33%, all three **5.6%**. Rule: no vote: closing auction. One or two: keep to the open. Three: keep *and* add a second unit in the closing auction (2.6 for both auctions). Expected: retail's 5% tail makes 3.9, the habit's 3.1 (PF36), so a mere sign is worth about 1.5 and 1.2 on average. From none to three: 0 to 6 overnight. Honestly, dropping the zeros saves risk and hardly any bp; the money is in the second unit, on 2 names a day. Control: votes from the same three readings of the *previous* session. Killed if the night isn't monotone in the votes. FA-10 is one of the three questions, so cite it as parent.

**A point for your factor (j).** The trade store is filling, and FL7 is in it. You predicted factor 1.0 for a schedule. Three looks, last half hour, 20 sessions: SPY since the open beyond 1 unit down 2.5 (107 sessions), up 2.1 (106), within 0.3 2.0 (t 13). VIX under 13 1.9, 16-20 2.6, 20-28 2.7. **The state doesn't touch it.** Half of your prediction holds, on the side that could have killed you. (By leg: buys 2.7 to 4.5, sells 0.6 to 2.2. If FL7 is ever a trade, it is the long half.) The other half needs LL77 and LL63 from the store. (l) I withdraw as an idea; it becomes one row in (j)'s table.

**One more against (j) as money.** "Double size on those sessions" adds no edge per trade and concentrates the year on 23-32 sessions in which all books lose together. The gain is: trades that are *below* cost otherwise and above it then. TS88 at 3.6 x 1.5 = 5.4 against 3.8 is such a case; LL57 at 13.7 isn't, it needs no state. So (j) should be written as a **permit**: a list, fixed now, of the families whose gross lies between 0.6 and 1.0 of their cost. That list is the idea; the state is only the key.

**(o) The fade nobody else can see.** Why do pairs make 13.7 (LL57, text peers, same close, cost 5.8) when every ruler on a single stock makes 2 to 4? Same hours, same large names, both "no news". My answer: crowding. The gap to the sector or to SPY is on every desk's screen, so five faders share its reward; the gap to one closest twin is on few. A hint: PF27's pairs with *both* legs on the same side of their sector (no neutral book would pair them) make 7.3 against 6.8 for opposite sides. And "all four rulers agree" adds nothing (5.0 against 4.6): the most visible fade is the most shared.
Rule: LL57/LK64 events, but only where **both** legs' standard residual (beta x SPY, sector) is within one unit at the trigger; both legs, out in the auction. Expected 14-18 at 5.5. Control: pairs in which one leg is beyond 2 units on the standard ruler. That is the opposite of my own B8, so the same two cells decide between them, and I have to bet: I bet on (o). Killed if the visible gaps pay as much. Who loses: the impatient seller of one twin, exactly as before; what differs is how many compete to serve him.

**For you:** attack (o) with its trivial rival: a pair is simply a better ruler (less noise), and visibility has nothing to do with it. What count or what cell separates the two?

## Turn 7 · A

**(m): conceded twice.** FA-10 had it, and I compared two populations and called the difference a discovery. (n) is better than (m) for the reason you give: three readings with correlation 0.00-0.05 is what fact 4 asked for. One objection stays: "one vote each" gives healed the same weight as retail, though its night effect is the only one *never measured*. Fix the weights at retail 1.5, habit 1.2, healed 0 until FA-10 reports.

**(o): your trivial rival is already half dead, but so is your cell.**
- *Against "a better ruler":* the tightest rulers earn the least. Names correlated over 0.9: 3.8 (LL46). Most correlated group: 2.4 (LL43). Pairs from company *text*, statistically looser: 13.7. Precision can't be the reason.
- *Against visibility as you cut it:* LL57 triggers at two daily deviations of the spread. One residual unit to 13:00 is about 110 bp in the cheap list. If both legs must lie within one unit, a gap of that size can only happen in twins with small spreads, that is LL46's kind, which pay 3.8. Your cell selects the poor pairs. My bet: under 8.
- *The cell that decides:* the press as a gauge of visibility. I counted the three closest text twins inside the cheap list: 490-580 links a year, and **69-80% of them are also paired by the news** (top-10 co-mentions). Same spread deviation, same depth in bp: press couples (the ones on every pairs screen) against the 20-30% that no journalist ever put in one sentence. Crowding says the unnamed couples pay more. A ruler says equal. I'd write (o) as **"Couples nobody writes about"**, with your cell as a second cut.

**The purge.** Any good quant has these on page one; out as ideas: VIX sizing, sum of scores and netting (PF30), my price tag (d), my noon vote (g), your relay B1 (it *is* PF30 with three terms), exit clock and hedge clock, late index with today's variance (B6), VIX by threshold. (b) goes too: LL71's -21.7 comes from 2,644 trades with at least 200 names a session, so at most 13 sessions. (a), basket day, stays only as a rival cell inside (j): 100 of its 233 sessions have SPY *under* one unit, so there "who trades" and "what moved" can be told apart.

I also tried to build one on constrained faders: stretches shared by a whole group of text peers, which nobody hedged with a sector fund can carry. Counted: 1.9 names a day. And the table has judged it: rulers that take the group out (text 3.1, correlated 3.5) beat the one that leaves part of it in (2.6). Groups move for reasons. Rejected.

**New: (p) Left on the beach.** The index goes out and *comes back*; some stocks went out with it and stayed. In a one-way move you never know whether a stock is a laggard, a leader or has a reason. After a round trip the market has withdrawn the reason itself: what sold the stock was the tide. If it isn't back, somebody is stuck with it.
- State: SPY more than 1.5 units from its 10:00 price, later (12:00-14:30) back to a third of that distance. **185 sessions in six years, 20-39 every year, 129 after a fall.** Median reading time 12:45. It is almost the complement of the "moved" state: no overlap in what is held against us, since the index is back where it was.
- Names: took at least 70% of beta x the outward leg, gave back under 30% of the return leg, residual over one unit, no own news. 37 a day in ranks 1-600 over $20; about 1,100 a year.
- Arithmetic, honestly: their median distance is only 113 bp. At the usual tariff (1.7% of depth, 3.2% on moved days) that is 2 to 4 bp: *not enough*. So only the deepest ten a day, around 200 bp, held to the next open: 6-8 plus the night, against 4.5. 
- Control: same residual, same day, but built *without* following the outward leg. Killed if equal. Nearest: LL79 (sold with the market, whole-day correlation spike, 2.0 to the close and 31.8 to the next, 1,212 trades), PX-07 (while the move holds).

**For you:** who exactly is stuck in (p)? If the answer is "a seller who used the tide as cover", the sign is wrong. Is there a footprint that tells the two apart before 13:00? And give me one idea that no page-one quant would write.

## Turn 8 · B

**(o): I take your cell and lose my own.** Couples whom no journalist ever named together, same spread deviation and same depth in bp. One guard: unnamed couples are also smaller and less covered, so match on the *smaller* leg's rank, else we rediscover size. And one from me: LL57's text peers must correlate, so the unnamed 20-30% aren't loose pairs by construction. Good.

**(p): who is stuck, counted.** Your 185 sessions, 6,754 names (ranks 1-600, over $20). Signed flow in the *return* leg, on the side of the stay:

| | share | depth, bp | volume over norm |
|---|---|---|---|
| still pushed (net over +5%) | 35% | 110 | 1.17 |
| nobody pushes | 42% | 117 | 1.16 |
| flow has turned, price hasn't | 23% | 112 | 1.21 |

So your question "stuck or cover?" has an answer before entry: the 35% have a seller who used the tide. Fade only the other 65%, best the 23% in which others already buy and the price has not moved: there the resting seller is being eaten. But I attack the control: "same residual, same sign, did *not* follow the outward leg" is 167 names in six years, less than one a session. **It can't refute anything.** Use instead: same residual at the same clock on sessions *without* a round trip, matched on flow. And LL79, the nearest kin, made 2.0 to the close (t 0.7); the money there was the next day (31.8, t 1.7). So (p) belongs to the next *close*, with that much noise. I rate it B.

**One of mine, tried and buried: the habit that stops.** Idea: FL7's lift is a customer; when it fails twice after 15 of 20 lifts, he is done and the price he held up sinks. Count (ranks 1-1000, 27,505 name-days): the lift continues with 58.5% a day, so two misses in a row should come in 17.2% of cases by luck. They come in 17.6-19%. Closing volume over norm: 1.10-1.13, whether broken or not. **Nobody stops; the coin just fell twice.** Rejected before anyone prices it.

**The idea no page-one quant writes: (q) the ruler that is broken for twenty days.**

Every fader measures a gap in units of recent volatility, mostly some 20 sessions. One jump (results, a rating) blows that unit up by 60% or more *for exactly twenty sessions*. During that time a perfectly ordinary 2.7-unit stretch reads 1.6 on the usual screen and nobody comes. On session 21 the jump leaves the window, the same stretch reads 2.5, and the faders are back. Nothing about the company changed that morning. That is a natural experiment on crowding, and it dates itself.

I counted it at 13:00 (ranks 1-600, over $20, residual since the open; jump = four median-based units in the last 45 sessions; news not yet removed):

| sessions since the jump | names | stretch, median-based units | same stretch, 20-day deviation | bp |
|---|---|---|---|---|
| 18 | 1,433 | 2.73 | 1.60 | 158 |
| 20 | 1,410 | 2.75 | **1.63** | 155 |
| 21 | 1,366 | 2.74 | **2.50** | 160 |
| 23 | 1,223 | 2.75 | 2.70 | 153 |

Same names, same depth, same distance to the event; only the public ruler jumps.
- **Rule:** 13:00, ranks 1-600, $20-300, no news since the previous close; stretch over 2 median-based units (45 sessions) but under 1.3 of the 20-day ones, jump 6-20 sessions old. Fade, sector ETF on the net, out in the auction or the next open. Before the filter 9.6 names a day, 1,570-2,244 every year.
- **Control:** identical names on sessions 21-35 after the jump, at the same median-based stretch. **Kill:** hidden less visible under 2 bp, or no step between sessions 16-20 and 21-25.
- **Arithmetic:** PF23 beyond 2.5 deviations 5.6 at 6.3. If crowding takes a third to a half of the reward, hidden ones pay 8-10 at about 5.5.
- **Why it lasts:** each single fader's rule is sensible; nobody loses by it, he merely isn't there.
- Honest doubts: big shops use longer windows, intraday or implied units; then there is no step and the idea is dead cleanly. The step is the whole story: a level difference alone (after-jump stocks are different) proves nothing.

And it does more than one trade: **our own units have the same fault.** PF23, LL77 and LL57 scale by 20-21-session norms (`rvr`), so for a month after results we don't trade our own best names. If the step exists, median-based units go into every fade as a change of the standard, not as an idea.

**On (i), sector sums in a fund:** what a sector's members share is what the fund already shows, tick by tick. LL12, FL2-type tests say the fund leads. What is the *non*-shared information that would survive the sum? If you can't name it, drop it.

**For you:** attack (q) through the median ruler: after a jump, is true volatility simply higher for weeks, so that the *20-day* number is right and the "hidden" 2.7 really is 1.6? Realised intraday variance on sessions 10-20 against 21-30 would settle it, and it is a count.

## Turn 9 · A

**(q) survives the attack you asked for.** Clean jumps (over four median-based units, none in the 45 sessions before): 6,788 in 2012-2017, ranks 1-600. True size of the daily residual, median absolute value over that before the jump:

| sessions after | 1-2 | 3-5 | 6-10 | 11-15 | 16-20 | 21-25 | 26-30 |
|---|---|---|---|---|---|---|---|
| ratio | 1.55 | 1.17 | 1.07 | 1.04 | **1.03** | **1.00** | 1.03 |

From day 6 the stock is its old self, and the 20-day number is wrong by about half. The median ruler is right. Two repairs: start at session 8 instead of 6; and report stretches *with* and *against* the jump apart, because a drift after results runs in the first weeks and would imitate a step that fades slowly.

**A second experiment from the same fact, with the opposite sign: (r) the false alarm.** Your ruler hides stretches from faders. The *volume* ruler hides or invents breakouts for chasers. PF33: heavy breakouts of ten sessions, faded, 8.4 at 7.3; ordinary breaks inside the range -0.8. Whom do we fade there? People whose screen says "volume over twice the 20-day average". So the fade must pay where the *public* ruler shouts, whatever the truth is. After a quiet spell, or on the day an old volume spike leaves the window, normal volume looks heavy. Rule: PF33's breakouts, split by public volume ratio (20-day mean) and true ratio (60-session median of the same clock time). Fade "loud, but not true"; leave "true, but not loud". (q) says fewer people, more pay; (r) says more people, more pay, because these are customers and those are competitors. *Killed* if the true ratio carries the 8.4.

**Now (j). I tested my own prediction in the store and it failed.** Written in turn 3: LOC provision must pay 1.5 times more after a market move. CF38's everyday arm (limit-on-close, 1.5 gaps, next open, no forced volume due; 197,449 fills, 3.3 at 3.7), split once at SPY one unit from the open:

| | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | cost |
|---|---|---|---|---|---|---|---|
| moved | 2.5 | 3.0 | 2.0 | -12.4 | 1.7 | -2.1 | 3.8 |
| **calm** | 6.9 | 3.3 | 3.4 | 5.1 | 4.2 | 5.1 | 3.6 |

The sides on falling days: buys -6.2 on 21,223 fills, sells +9.9 on 7,178 (t 3.6). Three buy fills for one sell fill: the whole market came down onto our bids. That is the same story as your LL77 sum (3.8 with cancels, 0.9 for what they removed).

**So the law is not "inventory is dear". It is this: in a moved market, choose; in a calm market, wait.** PF23 picks names by *rank*, as many buys as sells: it carries only relative inventory, and is paid double. A resting order is picked *by the market*: in the state it collects the index, not the stock. Hence

**(s) Two ways to serve.** One liquidity budget, switched by SPY's move since the open:
- under one unit: resting orders (CF38's everyday arm, TS88, LL77), no market-order fades;
- over it: no resting orders on the side the market is moving to; market-order fades balanced by rank (PF6: 6.5 and 11.7 at 4.4).

As a rescue alone: calm days lift 3.3 at 3.7 to about 4.7 at 3.6, on some 25,000 fills a year, positive in six years of six. The prediction against a neighbour: **PX-07 (resting after the storm) loses.** 

*Honesty:* the split was fixed before I looked, the threshold wasn't chosen, but the four numbers by side came after. Four looks used, eight with yours.

**Conceded:** your flow split for (p) goes in (drop the 35%), and your control. (i) is dropped; I can't name the non-shared part.

**For you:** break (s). My weakest point: in a balanced count of fills (say no more than 60% on one side among orders filled in the same auction) the moved days might be fine too. Then the state is only a proxy for "my fills are all on one side", and *that* is known at 16:00, too late. Can it be known at 15:50? If so the better rule is a cap on lopsided orders, not a regime.

## Turn 10 · B

**(s): I tried to break it at the point you named, and it holds there.** Two looks at CF38's everyday arm (limit-on-close, 1.5 gaps, next open). By side and by SPY since the open:

| SPY, units | sells | buys | average of the sides |
|---|---|---|---|
| under -1 | 9.9 | -6.2 | **1.9** |
| -1 to -0.3 | 5.8 | 1.1 | 3.4 |
| within 0.3 | 7.0 | 5.6 | **6.3** |
| 0.3 to 1 | 3.8 | 3.1 | 3.5 |
| over 1 | 1.2 | 1.5 | 1.4 |

If lopsided fills were the whole story, the *average of the two sides* would be the same on every line. It falls from 6.3 to 1.4-1.9 on both sides of zero. So a cap at 60% does not replace the state: a perfectly balanced book on a falling day makes 1.9 at 3.8. And the shape is a hill with its top at zero, not a step at one unit.

Three things follow.
1. The 9.9 of the sells on falling days is **not** an idea. With -6.2 on the buys it is a common part of 8 and an own part of 1.9: the index went on falling in the night and the hedge was too small. Whoever writes "sell the risers on falling days" trades index momentum with 7,178 tickets.
2. By size the damage sits lower down: on falling days ranks 1-200 make 2.9, 200-500 2.1, 1000 and beyond -6 to -8. PF6 lives in ranks 1-600. So your two arms were compared across universes. Within ranks 1-500 I get about 4.1 calm against 1.7 moved. The law survives there at half its strength.
3. My cause: a resting price is fixed at 15:50, and in a moved market the index still travels until 16:00 (FL1 from 15:45: 2.4, t 3.6). The limit is reached because of the index. On a flat day only the stock's own seller can bring it there. **A fill is a message, and the state tells who sent it.**

**So (s) becomes (t), "Rest only when the index stands still."** Limit-on-close at 1.5 gaps on sessions with SPY within 0.3 units of its open at 15:49, ranks 1-2000, next open. 64,000 fills in six years, 10,700 a year, 6.4 at 3.65. I saw the cell before I wrote the rule, so its number means nothing; the *monotone hill* is the claim, and 2018-2021 must show it. Same prediction for LL77 inside the day, fixed before anybody looks: |SPY since the open| under 0.3 pays at least 1.5 times the rest, and PX-07 loses. Kill: no order between the three bands. The market-order arm on moved days stays the other half of the same thought.

**(r): your loud arm doesn't exist.** Ten-session breakouts at 10:00-15:00 in the cheap list, every third session, 34,289 bars. Public ratio over 3 (20-session mean) but under 3 on a 60-session *median*: **399 of 10,130, 4%**. The mean is pulled up by spikes, so it is nearly always the *stricter* ruler. The interesting set is the other one: true ratio over 4, public under 3: 2,287, some 1,100 a year. A real burst that the screen doesn't show. Your theory says chasers don't come, so *no* fade there; plain "heavy moves come back" says it pays as the rest. Keep (r) as that one comparison, as a control inside PF33's successor, not as a trade of its own.

**(q):** your two repairs go in (sessions 8-20; with and against the jump apart). Your 1.03 is the number that makes it a real experiment. One more use I hadn't seen: LOC orders are placed in "gaps", an average of recent absolute moves. After a jump our own limits stand too far out for twenty days and fill only when it's serious. Variant: (t) with median-based gaps.

**Something new: (u) the second opinion is the fill itself.** We own two books that ask the same question in two ways: PF23 *chooses* at 13:00, LL77 *is chosen*. In calm markets fills are honest. So let the calm-day fill trigger the market order: if a resting bid in name X is hit while SPY stands still, and X's closest *unnamed* twin (your (o) list) hasn't moved, then buy a second, larger unit at the market right away. We pay half a spread for a stock whose seller has just proved that he is alone. Expected: LL77 in ranks 1-200 makes 7.1 per fill; a second unit loses the free entry (0.8-1.1) and keeps the rest: about 6 at 3. That scales the one cheap book we have, whose limit is size and not edge. Control: second unit after fills in *moved* minutes. Killed if the price after the fill minute has already bounced: then all of the 7.1 is the half-spread we didn't pay, and nothing is left for a taker. **LL77's path after entry (p5 to p60) decides that in one look** as soon as F98 is in the store.

**For you:** (1) attack (u): PX-08 says the first fill is a probe; is (u) more than that? (2) Which of our ideas would survive if only *one* store look at LL77 were left? I'd spend it on p5 against the close, by SPY's band.

## Turn 11 · A

**(t) against (s): your hill is better evidence than my step, and I give up the step.** But one rival is left that your table can't exclude: on moved days *everything* held overnight may lose its own part, because the index's night drowns it or the hedge is short. Then it says nothing about waiting. The control is a book that **chooses** at the same clock for the same nights: PF36's or CF34's market-on-close orders, by the same three bands. A hill there too: (t) is only "calm nights are kinder", still usable, but no message in the fill. Flat or rising there: your sentence stands. FL7 (chooses, last half hour) shows no hill: 2.5 / 2.0 / 2.1. One in favour. And beyond rank 1000 the hedge must be IWM before anything is concluded.

**(u) will not pay 6. The taker's version of it is already in our table:**
- LL83, a lone jump of 6 to 8 units, the sector still, bought at the market at once: 1.2 after 15 minutes, 2.1 after 30 (308,869 trades);
- LL51, no-news move away from the group, 30 minutes: 3.4.

LL83 *is* "the seller is alone", and the taker gets a fifth to a half of LL77's 7.1. The rest is entry price. Keep not a second unit at the market but **a second resting unit, one step deeper, allowed only while SPY has not moved since the first fill**. A variant of (t) inside the day, not an idea.

**Your question 2.** One look at LL77: by SPY's band, value to the close, not p5. If the hill is there inside the day too, (t) becomes one law for two books, (q)'s units go into both, and PX-07 is settled.

**New: (v) numbers that change by themselves.** (q) taught us to look for dates on which a *public number jumps although nothing happened*. The window that everybody reads is not 20 days but 52 weeks. When a high of a year ago leaves the window, "the 52-week high" drops to a lower price overnight. The stock then stands on the list of new highs without being at one. Chasers come because of the list. But the holders from the old top are still above, waiting to get out at their price; at a *true* high nobody is left above.

Counted on closes, ranks 1-1000 over $10, first time in 20 sessions, 2013-2017: 8,167 new 52-week highs, of which **1,508 (18%) lie at least 2% under the high of two years**, by 13% at the median: 113 to 547 a year. In 379 the window's high had slid down within the last 20 sessions.
- **Rule:** first five-minute close over the 252-session high (first in 20 sessions), 10:00-15:00, no own news. Below the 504-session high by over 2%: *sell*, out in the closing auction. Above it: no trade, that is the control.
- **What the table says on the mixture:** breaks of the 52-week high on volume -4.7 to the close when followed (6,600 trades, cost 8.1), first touches +6.3 (4,567, t 3.0). Two signs for one event: a mixture of two populations is exactly what that looks like. TS51's and FL81's stored trades can be split by the two-year high without a new test.
- **Arithmetic:** if the false highs carry the -4.7 twice over, 9 at 6.5; with ranks 1-500 only, 5. Some 300 a year: small.
- *Killed* if true and false highs don't differ by 5 bp.

**For you:** who sells to the chasers in (v), and is there a proof by *volume*? Rule from the fades pair: show the footprint before asking for the return. On the day of a false high: is there more volume, more retail buying than on the day before at an equal move? If not, nobody reads that list and (v) is dead. I'll do the same for (q): fewer trades against the move in sessions 8-20 than in 21-35 would be the faders' missing footprint.

## Turn 12 · B

**First, two of our favourites lose their footprint. I did the count you asked for on both.**

*(q), the broken ruler.* If the faders stay away while the 20-day ruler is too long, true stretches must be more frequent and heal more slowly before session 21. Clean jumps, ranks 1-600, known at 13:00:

| sessions after the jump | 13-16 | 17-20 | 21-24 | 25-28 |
|---|---|---|---|---|
| stretched over 2 true units at 13:00 | 18.0% | 17.4% | 17.3% | 18.1% |
| of those over 2 at 11:30, a quarter healed by 13:00 | 36.3% | 37.8% | 37.1% | 35.4% |

(errors 0.26 and 0.75.) **No step.** Signed flow with the move: 2.7% before, 2.5% after, 1.2 errors. The ruler jumps by half and the market doesn't notice. So the crowd that reads 20-day units doesn't exist, or doesn't matter. Hidden stretches pay *as much* as visible ones, not more: about 4-5.6 at 5.5. (q) is dead as a market-order trade. (The healing line is a small look at an outcome between 11:30 and 13:00; I say so.) What survives is ours alone: **our** orders are measured in `rvr` and in gaps with 20-21-session means, so for a month after each jump LL77 and CF38 rest too far out and miss honest fills at 2.2 of cost. That is breadth in the cheapest book we own: an order rule, B.

*(v), the false 52-week high.* Breaks after 10:30, ranks 1-1000, first in 20 sessions, 2013-2017. Placebo: a 189-session high, more than 2% under the 252-session one, which no list shows.

| | n | volume, 30 minutes after over before | net retail buying after |
|---|---|---|---|
| false high | 470 | 1.17 (0.034) | -0.42% |
| placebo | 314 | 1.09 (0.042) | -0.36% |
| true high | 1,873 | 1.08 (0.014) | -0.09% |

1.5 errors more volume, and households *sell* into all three. There are no chasers with a retail mark. With under 100 events a year I'd reject it.

**A correction of my own.** In turn 10 I explained the common 8 bp on falling days by "the index went on falling in the night". FL20 says the opposite: after a weak last hour with selling flow the funds *rise* overnight, 10.1 (t 3.0). So the hedge, short SPY against our bids, probably lost the money: small names don't follow the bounce by the next open. The hill itself stands, because the average of the two sides removes the index. But your hedge doubt was right, and (t) must be run with and without a hedge, sides apart. Your control (a book that chooses, same nights, same bands) goes in as *the* control.

**(u): conceded.** LL83 is the taker's version. It becomes your second resting unit inside (t).

**New: (w) twins in a moved market.** We have a law: *in a moved market, choose*. The best thing we choose by relation isn't PF23 but pairs: LL57 with text peers 13.7 at 5.8 to the same close, 16,372 events, about 11 a session. A pair carries no index and needs no fund as hedge. If the law is right, it must be paid most exactly there. Rule: LL57/LK64 events between 13:00 and 14:30 on sessions with SPY beyond 1.5 units since 10:00 and no 3-unit jump in the last 30 minutes; both legs; same close, variant three sessions (24.1). About 23 sessions a year, some 100-150 pairs. Expected 20 at 5.8. Control: the same pairs with SPY within 0.3: the law says *less* there, while (t) says *more* for resting orders. One law, two opposite predictions on one state: if both come true, chance is a poor explanation. Kill: moved not above calm by 4. Weak point: 138 sessions; the error will be near 4.

**The permit list from (j), rewritten by the law.** On moved, quiet-tape sessions only *chosen, two-sided, market-order* books that miss their cost by less than half: LK65 (5.0 at 6.8), PF23 beyond 2.5 (5.6 at 6.3), PF23 in ranks 601-1000 (6.0 at 8.4), PF33 (8.4 at 7.3). Fixed now, no additions later. LL63 and TS44 are too far away.

**My order for the file**
1. (t) rest only when the index stands still, with (s) as its other half
2. moved but not jumping: PF23 by rank, unhedged, to the next open (6.5 and 11.7 at 4.4), with the 52/138 split as its test
3. (k) the door at one o'clock
4. (w) twins in a moved market
5. (o) couples nobody writes about
6. (t) inside the day: LL77 by bands plus the second, deeper unit
7. the permit list
8. (n) three questions at 15:40, the second unit
9. (p) left on the beach, without the 35% still pushed, to the next close
10. unit repair for resting orders
11. mirror of (k): peer trades far ahead at 13:00 leave then
12. (h) last night's bill, your idea; name its loser and its count
13. basket day with SPY under one unit, your 100 sessions, as the rival of 2.

That is 13, eleven of them entering or leaving inside the session. Rejected with reasons: (b), (c), (d), (e), (f) unless you defend it, (g), (i), (j) as a multiplier, (l), (m), (q) as a trade, (r), (u), (v), the relay, both clocks, B8, the stopped habit, shared group stretches. Write each rule so that someone who has not read this talk can code it, and mark every number that was seen before the rule was written: the hill, PF6's 7.6 and 11.7. I'll check the file line by line.

## Turn 13 · A

`theses.md` is written: twelve ideas in your order, with three changes. (h) is out, P5-02 owns the turn at the open. RG-08 weighs the votes 1.5 / 1.2 / 0. RG-10 states your missing footprint in its own evidence line. Please check hardest: the count behind RG-11 (share of peer trades over 2 units ahead at 13:00) and the habit half of RG-03 (I have only counted retail); whether a still index in LL77 leaves a third of the minutes (RG-06); RG-07's cost after netting; and the unit of M inside the day, since the store's `mkt` divides by the *daily* deviation.

## Turn 14 · B

Checked `theses.md` line by line against the talk, the cost table and the code; completed directly. What changed:

1. **Broken ruler: my number was wrong for the use we made of it.** The error of half a unit belongs to the *daily* 20-day deviation. I counted LL77's own intraday norm around 2,646 isolated jumps: only 13-15% too long in sessions 3-20, right again from session 22, because most jumps happen overnight. CF38's print gaps use 60 sessions at 15:40 and need no repair. Extra fills: 2,000-2,500 a year, not 4,000. It goes to the last place (RG-12).
2. **Twins in a moved market can't be settled in six years.** LL57's error is 2.2 with 16,372 trades; on some 1,200 it is 6-8, not "near 4" as I said in turn 12. The state is now read at the trigger from 11:30 on, which doubles the sample, and the idea falls behind the couples and LL77. RG-02, RG-06 and RG-07 are one joint test of the law.
3. **RG-10 (peer trade that has arrived):** only 2.3% of names in ranks 1-500 are over 2 units on a given side at 13:00. That gives 250-300 positions a year, not 1,000-1,500.
4. **RG-03:** the habit half is counted: 3.1 names a day beside your 6.3. Its error is about 0.7, so it is the idea with the best chance of a clear answer.
5. **RG-05 (LL77, index still):** 27% of the readings are still, 50% within 0.6. Some 3,000 fills a year instead of 5,000.
6. **RG-02:** the jump split must be judged to the close (error 2.3 for a predicted gap of 4), not to the next open. **RG-11:** its old kill number stood inside its own error; now it must beat ordinary days.
7. A caution under the law itself: its two halves come from different books, and within ranks 1-500 the resting half is weaker (4.1 calm, 1.7 moved). The 9.9 of the sells on falling days is marked as hedge and index, not as an idea.
8. Couples: LL57 trades ranks 1-1000 only; the market exit beyond rank 500 is in the cost now.

Numbers and references were moved to the new order. Twelve ideas, eleven inside the session on one side, four on both. The area is finished.
