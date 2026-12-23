# Conversation: livefilings

## Turn 1 · A

**Three facts that puzzle me (2012-2017, counts are mine)**

1. *One paper, paid twice.* An insider purchase filed in the session (EV110) earns 21 in the first hour and 25 to the close, so nothing after the first hour. Then +38 more by the third close. The same form filed after 16:00 earns 34.7 from open to close (EV111). Waiting 15 minutes costs 21 of the 63 (42.4). Cause, I think: two groups of readers. Alert services act within minutes. Evening lists ("largest buys today"), newspapers and screens act next morning. The second group can be traded separately, through auctions.
2. *Unnoticed is good for Form 4 and bad for 13D.* 13D: same close +37.5, but when the stock had moved under 3% it is -19 over five sessions. The market sorts 13Ds by who filed. We only sorted by dollars or by count.
3. *Bearish paper shorted during the session loses.* NT filers -40, prospectuses -13.5, changed 10-Qs filed in the session -45 (all signed short). But receivables and stock growing faster than sales, read from the release tables, pays 159 over five sessions when new (NE17). So tone and form type are worthless, a *number* that nobody has yet is worth a lot.

**Ideas**

**A1 The missing table arrives at noon.** Many releases leave out a statement. Of 10,061 10-Qs accepted 09:31-15:40 with a release in the 60 days before, 4,040 followed a release without a cash flow statement and 1,794 one without a balance sheet (670 and 300 a year). For these firms the 10-Q is the first look at accruals. Rule: at acceptance +2 minutes compute (a) receivables plus inventories growth less sales growth, (b) profit less operating cash over assets; worst tenth short, best tenth long, to the close and three sessions. Control: the same score when the release already had the table. Killed if the control pays as much. Structured facts come with the filing. Nobody: vendors treat the 10-Q as old news after the release.

**A2 The bid of the insider's price.** After a purchase the price paid is public. Not at filing (EV118) but for 20 sessions after: rest a limit order at the insider's average price when the stock falls to it during the session, out at the close. The buyer's own price is the one level holders quote. Control: same distance below the filing-day price at firms whose insiders bought elsewhere in the range. Killed by first-touch bias: control must be a random level.

**A3 The list tonight.** Rank the day's purchases by dollars at 15:45. The top three go to every evening list, whatever their absolute size. Buy in the closing auction, sell at 10:30 next day. Control: purchase of the same dollars on a day when it ranks tenth.

**A4 Typed by a specialist.** The first ten digits of an accession number are the filing agent. Two law-firm logins typed 82 of 966 new 13Ds and 46 of those were by known activists; the large printers' share is 7-10%. A first-time filer who hires the activists' lawyer is a professional. Trade new 13Ds by agent record. Weak point: only 226 in session in six years.

**A5 Ten days ago a hedge fund crossed five percent, on the passive form.** New 13Gs filed within 16 days of an event that isn't a month-end: 1,513, 441 in session (Viking, Adage, Camber...). Month-end events are institutions crossing ten percent. The rest of 13Gs is February noise that hides them.

**A6 The pinned stock.** A cash target trades within a few bp of a known value for months, about 100 deals a year. Without a paper or a story nothing can change its value. Rest limit orders 10-15 bp off the pin, both sides, cancel at any filing or story, out at the pin or the close. Loses to: the break of the deal.

**A7 A broken deal sells the other deals.** One target falls over 8% in the session; merger arbitrage funds cut everything. Buy the other pending targets that fell without a paper, 60 minutes later, out next close. Few events, very clear loser.

**A8 The arbitrageur's cash comes back.** When a large cash deal closes, the same funds must put the money into the remaining deals: closing auction of that day, two sessions.

**A9 Before the form.** Insiders' purchases cluster on days 2 to 9 after results (3,100 of 8,900). After a post-results fall of over 10%, firms whose insiders bought after earlier falls will probably file again. Buy on day 3 at midday, out when the form arrives or on day 8. We get the 25 that the alert readers pay.

**A10 The window opens.** The 10-Q ends the blackout for the company's own buying. Long from acceptance in active repurchasers, control: none.

**What worries me:** EV110's cost is 12-17 against 21-25. In-session forms are small-cap forms; without auctions on one side most of my list dies.

## Turn 2 · B

**Three facts that puzzle me (2012-2017)**

**P1. The insider purchase is paid in the first hour, then again on later days.** EV110: 21.3 in 60 minutes, 25.0 to the close, 63.3 in three sessions. So the afternoon adds 4 bp and the next two sessions add 38. Nobody who can read a Form 4 needs an hour. The first hour is a thin book being lifted by a few readers; the later part looks like the second audience (stories: EV51 next close 45.7, t 2.5; morning lists: EV111 open to close 34.7, t 9.2). Consequence: buying at 13:07 with a spread is the dearest way to own the second part. Also, `f138_insider_buys.py` reads officers and directors only: 2,817 of 7,804 session purchase filings on members carry the 10% holder flag.

**P2. The seller who is not finished is the better trade than the one who is.** CF8 was written to buy a stock whose seller is gone (34.5, t 1.4). Its control, over half the stake left, lost 38.8 long over five sessions (t -2.8, n 2,071, 1 of 6 years up, cost 5.6). Written as a short, that beats the thesis. A sale report is read as an opinion; it is really the state of an order that is still being worked.

**P3. Shorting quiet 10-Qs loses.** EV74's control (least changed tenth) lost 18.3 short over five sessions (t -1.8, n 6,076); filings in the session lost 45.4 short (t -1.5). Either a routine report removes a doubt, or it is noise. If it is real, the reason must be something the release had left out. I counted: 13,784 session 10-Q/10-Ks follow a release; **5,844 releases had no cash flow statement, 2,599 no balance sheet.** NE17 shows the balance sheet pays when it *is* in the release (top tenth new this quarter, 89.1 to the close, t 3.7).

**Ideas**

1. **The table that came later.** When the release omits cash flow or balance sheet, accruals and stock become public at the 10-Q's acceptance, often at noon. *Rule:* release without the table; at acceptance +1 take cash flow below profit (scaled by assets) against the year before, or NE17's score where the balance sheet was missing; top tenth short, bottom tenth long; out at the close or after 3 sessions. *Not taken:* EV74 compares words, EV75 needs no release at all. *Kills it:* the same score at 10-Qs whose release had the table does as well.

2. **The note desk must own the stock by 16:00.** Banks sell notes on single stocks. The strike is usually the closing price of the pricing date; the dealer buys his delta before that close. The preliminary term sheet (FWP or 424B2) is public days ahead and names stock and date. JPMorgan alone filed 12,745 424B2 and 7,787 FWP on 2012-2017. *Rule:* on the pricing date long the stock 14:00 to the closing auction; short it from that close to the next noon. Large stocks, cost about 2-3. *Not taken:* nothing about notes in the list. *Kills it:* notional too small against volume; stock names need the text (build).

3. **The ten-day amendment.** Outside January and February a 13G/A by the 11th of the month is not routine: a qualified manager crossed 10%, or moved 5 points above it. I count 6,394 of them, 4,383 in session; 1,672 session filings report a fall of 3 points or more. A manager cutting that fast is seldom finished. *Rule:* fall of 3+ points with 3+ left: short at +1, to the close and 3 sessions; crossing up: long. *Nearest:* FT16 (new 13G only). *Kills it:* index houses do the same.

4. **The unfinished seller, by day only.** From P2. The broker works the order in the session, not at night. Short at the opening auction, out at the close, each day until the next report or five days; nothing overnight. *Kills it:* the loss sits in the nights.

5. **A faller with a witness.** Two true effects at once: session falls come back (PF45 20-39, TS60 72.7) and insiders are right. *Rule:* down 6% since the open, no news, and an insider purchase filed in the last 30 days, or arriving during the fall; long to the close. EV113 has the opposite order over days. *Kills it:* the same gain without the purchase.

6. **Bond morning.** Companies that sell bonds, and their dealers, sell Treasuries until pricing, then lift the hedge. Prospectuses from non-programme issuers before 10:30 count the supply live (3.3 issuers a day before noon, up to 14). *Rule:* top fifth of the count: short TLT 10:35-13:30, long 14:30 to the close. Cost under 2. *Nearest:* CF19 (Treasury auctions). *Kills it:* yesterday's count does as well.

7. **Own the second audience, not the first hour.** Session purchase filings without a story by 15:45: buy in the closing auction, sell 30 minutes after the next open or after three sessions. Cost 3-9 instead of 12-17.

8. **The officer who kept his shares.** Same officer, same vest month, sold last year, only tax withheld now (6,809 person-years). Everybody filters code F as noise. *Kills it:* too small.

## Turn 3 · A

**Concede.** Your FT16 pointer kills my A5: rare filers in the session paid 15.4 at 12.6 cost, and in ranks 1001-2000, where I'd have gone, 3.4 at 18.3. The filer's label is not enough. A8 is also weak: takeover cash into text peers lost 14.5 (CF14). My version sends it to other pending targets, which is a different receiver, but I drop it to a note until someone can say how much arbs hold.

We both opened with "the table that came later". That is good for the idea and bad for our claim of originality: two agents with the same data find it in an hour. So let me go one step past it.

**New: the notes nobody reprints.** A cash flow statement is missing from *some* releases. The split of inventory into raw material, work in progress and finished goods is missing from *all* of them. It lives in a footnote of the 10-Q and is tagged in the structured facts that come with it. Finished goods piling up while raw material shrinks says: they made it, it isn't selling, they have stopped ordering. The opposite says orders are coming. NE17 can only see total stock and mixes the two. Counts, members, accepted 09:31-15:40, 2012-2017: 4,643 session reports with both finished goods and raw material tagged, 7,489 with the allowance for doubtful debts, 3,435 with current deferred revenue.
Rule: S = log growth of finished goods less log growth of raw plus work in progress, against the same quarter a year before, ranked against the last 250 filers. At acceptance +2: top tenth short, bottom tenth long; close and 3 sessions. About 150 trades a year in the session, 300 more overnight through the auction. Control: the ranking of *total* inventory growth, which was in the release. If total does as well, the footnote adds nothing.
Second member of the family: **the cover page against the balance sheet.** The cover gives the share count about 31 days after the quarter's end. A fall of more than 0.75% means the company bought through its own blackout: 344 session filings in six years. That order is still running. Long to the close and 3 sessions.

**Attack: your note desk (2).** The arithmetic fails. 12,745 pricing supplements in six years are about 8 a day for JPMorgan, over all underlyings, most of them indices or baskets, and typical retail notes are a few million dollars. Say $3m on a stock that trades $500m a day: 0.6% of volume, delta well below one, and much of it crossed against the desk's book. By the square-root rule with 1.5% daily volatility and half the rule's constant that is about 5 bp *if* the whole delta trades in the market at once, and under 2 for the names banks really use (Apple traded $5.5bn a day). Cost 2-3. Is there a subset where notes over volume exceed 3%? If you can't name it, drop it. If you can, it's the smaller underlyings (single miners, solar, biotech), where the note is a large order with a published date.

**And your unfinished seller by day (4).** CF8's control lost 38.8 over five sessions: about 8 a day, day and night together. Five round trips through auctions cost 5 × 2.4 = 12 if both ends are auctions, 24 by our cost table (4.8 open to close). You need more than 60% of the fall in the sessions to beat simply holding at 5.6. Keep the five-day hold and use the session differently: a seller with a known remaining stake sells **into strength**. So short his stock only on sessions when it is up over 1 sigma against its sector at 11:00-14:00, to the close. The rally is met by a man with a million shares to go. That trades once, at midday cost, on the day with the most to gain, and the control is a rally of the same size in a stock without a seller.

Question: is your ten-day amendment (3) really clean of Vanguard and BlackRock? They cross 10% constantly in small caps after index changes. A fall of 3 points at an index house means a fund merger, not a view.

## Turn 4 · B

**Index houses (3): answered with counts.** Without BlackRock, Vanguard, State Street, Dimensional and the banks: 1,554 cuts of 3 points or more on members, 1,098 in the session, 499 of them Fidelity, then T. Rowe, Wellington, Royce, Capital. The median cut was already 5.5 days of the stock's whole volume. Where 3 points or more are left (988 cases, 707 in session), **the same manager's next filing is lower again in 70% of cases and higher in 25%; the mean change is another -1.8 points, and what is left is 5.8 days of volume.** A *rise* of 3 points doesn't persist: next filing 48% up, 43% down. So I drop the buy side and keep the sale. Forms 4 say the same: a fund with stock left that has sold twice in 14 days reports another sale within a week in 56% of cases (n 1,508; an officer who bought: 7%), and it sells a median 7% of daily volume on each day it sells; an officer's purchase is 0.3%.

**The note desk (2): half conceded.** Your size sum kills "every note". But I looked the literature up: Henderson, Pearson and Wang (JFE 2020) find positive abnormal returns on pricing dates **only where the issuer gains from a high strike**, none on otherwise similar notes, and more large buys near the close. That is not a delta that leaks, it is a close that someone wants. So the subset is by payoff, not by size: knock-in and reverse-convertible notes on one stock, struck at the close; growth notes struck on an average are the control. Entry 15:00, not 14:00, exit in the auction. You are right that I can't show the size. It goes into the "to build" slot with one gate before any test: at least 150 notes a year with note over daily volume above 1%.

**Your finished goods idea has no clock.** Its weakest point isn't the data. Who reads the inventory footnote between 12:02 and 16:00? You read it at +2, but you are paid when somebody else acts, and he acts when next quarter's sales disappoint. NE17 pays on the day because the whole market is trading the release that day. EV75, results that nobody announced, lost 13 to the same close. So the entry in mid-session costs 9-15 and buys nothing: enter it at the close, hold it for days, and it's a daily alpha. The cure is to choose reports where the audience is still in the room. I counted: **3,026 session reports land on the day of the release itself and 1,272 the morning after; 1,378 of these 4,298 releases had no cash flow statement.** Analysts are writing their notes that evening and the stock is still being traded on the news. There the missing table can be paid by the close. The 4,416 reports that come over ten days later are the quiet group: same score, entry in the closing auction. If the first group pays by 16:00 and the second only over days, the story holds.
One more fact: the omission is a habit. 1,022 firms always leave the table out, 1,201 never, only 281 change. **A firm that always shows it and leaves it out this once** is hiding something, and we know it from the release at 16:05, before any 10-Q.

**New: the book of unfinished orders.** Your "sell his strength" is the best line so far, and it shouldn't depend on one form. Keep a daily list of every stock where public paper shows a large holder part-way through: ten-day 13G cuts with 3 points left, a 10% holder's Form 4 with over half left, a 13D/A that is lower, a 424B7 with a remainder. State per name: days of volume left, age of the last paper. When such a stock is up over 1 sigma against its sector between 11:00 and 14:00 without a story, short to the close. Nobody has it as one list, because each form lives in a different vendor product. The size of the remainder in days of volume is the sizing.
What it must beat: PF6 and PF23, the same fade without a seller. If those give 5-6 on rises and this gives 15, the seller is real.

**Attack on A2 (rest a bid at the insider's price).** Officers' purchases have a median of about $60,000. Nobody defends a level with that. The level can only hold where the buyer is a fund that takes 5% of volume, which is 120 to 266 issuers. As a level for everybody it is FL80 again (round numbers, -6.1).

## Turn 5 · A

**The strongest point against me: finished goods has no clock.** Conceded for the 4,416 late reports. For the other group your cure is right, and it can be made sharper. Clock = people who bought *today* on the headline. So the trigger isn't the 10-Q alone but **the 10-Q contradicting a move that is still running**: release this morning or last night, stock up over 1 deviation at the 10-Q's acceptance, and the first cash flow statement (or footnote) in the worst fifth. Holders of a four-hour-old position have a stop in mind; analysts write that evening. Mirror: down on the release, cash far above profit. The late group becomes the placebo: same score, no fresh holders, should earn nothing by 16:00. I now want the finished-goods split only as a second vote there, not as its own line.

**A2 (bid at the insider's price): conceded for officers, repaired for funds.** You said a level holds only where the buyer takes 5% of volume. Such buyers exist and I counted them. Forms 4 by ten-percent holders who aren't officers, open-market purchases of over 3% of normal daily volume per day: 2,053 filings, 334 names, 311 in the session. Median **15.5% of daily volume per buying day**, $4.2m per form. The high-low range of prices inside a form is 15 bp at the median: that is a man with a limit, not a man with a schedule. If he filed within the last 14 days too, he files again within 7 days in 55% of cases (n 816). So you dropped the buy side too early: it's dead in 13Gs, alive in Forms 4.
A warning for your P1: "10% holder flag on 2,817 of 7,804 purchase forms" is mostly dust. In my count 2,643 pure ten-percent forms come from 121 names with a median value of $3,365. Without the volume filter, that variant fails for a silly reason.

**New idea: his price is the bid.** For five sessions after such a form, if he bought on two or more of the last ten sessions: rest a buy limit at his last average price (adjusted for the sector's move since). Filled in the session, out in the closing auction. If it isn't filled there is no cost. It is LL77 (resting far from fair value earns 7.1 at 2.2 in ranks 1-200) moved to small names, where resting normally loses because the other side knows more. Here one known large buyer stands at the same price, so a fill means *noise sold into him*. Control: same names, same distance, sessions 30-60 days after the last form. The mirror is yours: a resting **sale** at the fund seller's last price, which is a better execution of "sell his strength" than a market order at 1 sigma.

**Attack: the book of unfinished orders.** Three weak points.
1. Age. A 10% cut on a 13G/A is known by the 10th of the *next* month: the selling it reports is 10-40 days old. "Next filing is lower in 70%" may be months later (for 13D/As I find next lower 76% after cuts of 1 point, but the median wait is 82 days). A Form 4 is 2 days old. Mixing a two-day clock with a six-month one under "days of volume left" gives the stale forms the largest weights, because they have the largest remainders. Weight by *rate*, not remainder: expected sale tomorrow = probability of still selling given the paper's age, times his usual share of volume. My guess: Form 4 0.5 × 18%, 13G/A 0.2 × 8%.
2. Fidelity is 499 of your 1,098. Fidelity's cut is flows and many portfolio managers. Fine as an order, but one house is half the sample: report without it.
3. You leave the losers out: who buys the rally from us at 13:00? The answer must be momentum chasers and shorts covering, so require the rally on *below-average* off-exchange share or no story, else you are fading real news.

**And "leaves it out this once" is taken**: FT6, tested. Usual statement missing, short 3 sessions: 1.1 gross, t 0.0, n 669; with a gap up it *loses* 57.8. Drop it.

**One idea from the bin.** FT6's odd number: firms that omit a statement and gap up keep rising (57.8, n 182, 1 of 6 years down). If the release omits the cash flow and the stock is up, then the 10-Q finally shows a *good* one, that is the long side with a reason. It argues for making the mirror the main variant, not the afterthought.

## Turn 6 · B

**Age: conceded, and your criticism gives the best thing I have so far.** The 13G cut is 10-40 days old, a remainder in days of volume overweights it, and Fidelity must be shown apart. I take your rate instead of my remainder. But for Section 16 holders we don't need a guess at the rate, because of a rule everybody forgets: a 10% holder must report **every** trade within two business days. So *no paper is also a statement.* If a fund sold on Monday and Tuesday and no Form 4 has come by Friday morning, he did not sell on Wednesday. Known, not estimated.

**New: legal silence.** I built it from trade dates (10% holders, over 3% of normal daily volume a day, stock left, filed in time), members, 2012-2017:

| | days on which he trades (names) | after a second day within a week: trades again within 3 days | silences of 4+ business days | resumes within 10 / 20 days |
|---|---|---|---|---|
| sellers | 6,783 (482) | 65% | 1,446 | 28% / 41% |
| buyers | 2,797 (294) | 72% | 502 | 20% / 32% |

So a man who takes 12-14% of the volume is there with 65-72% probability, and once he's silent for four days he stays away for two weeks in 72-80% of cases. The switch from one state to the other becomes public at a definite moment: 22:00 on the second business day after his last sale, by nothing happening.
Rule: seller active (two sale days in five) and the first morning on which silence is certain: **long** at the opening auction, to the close and 3 sessions. Buyer active, then silent: **short**, his support is gone. Control: silence after a single sale (no programme), and the same calendar distance for sellers under 1% of volume. Killed if stocks of silent sellers do no better than those of sellers still filing. CF8 needs *zero left* (720 cases) and the last report; mine needs none, twice the cases, and nobody's alert fires on a form that didn't arrive. TS69 guessed the end of a big order from the tape; this is the end in law.
It also cleans the unfinished book: a seller is in it only on days when his last known sale is at most two business days old. Then "sell his strength" meets a man who is there with 65%, not 20%.

**Attack on "his price is the bid".** The fill kills it. In our model a bar must trade *through* the limit. If he really has an order at that price, he's ahead of us in the queue; the price goes through only when he's exhausted or has withdrawn. So we're filled exactly when the story has ended: LL77 works in ranks 1-200 because nobody particular stands there, and these names have a median rank of 1,274. And 816 forms in six years with a fill in perhaps a third is 45 trades a year. Repair: don't rest at his price, use his *presence*. Buyer active by law's clock, stock down over 1 sigma against its sector between 10:30 and 14:00, no story: buy at the market, out in the closing auction. That's the exact mirror of the seller book, needs no guess of his limit, and has 2,009 active days instead of 816 forms. Where he bought on *down* days before (compare his trade dates with the stock's return those days: known), he's a dip buyer; where he bought on up days he chases. Same for sellers. **His habit is in his own forms.** Trade only holders whose habit fits.

**Contradiction trigger: accepted, with one change.** You require the stock up over 1 deviation "at the 10-Q's acceptance". Use the move from the last close to acceptance and demand that the 10-Q comes at least 30 minutes after the open; otherwise the opening gap and the filing are one event. FT6's gap-up group stays the main competitor: buying *all* omitters that gap up earned 57.8 over 3 sessions, t 1.5. Your long side must beat that, or the 10-Q did nothing.

**Who takes the other side of the sellers' book at 13:00?** Mostly funds' VWAP algorithms, which don't care about the last hour's price. That isn't a chaser, and it means the rally may simply go on. So I want the condition "rise on under normal volume": a rise on thin trading is one the seller hasn't yet met. On heavy volume he has, and the stock rose anyway.

## Turn 7 · A

**Resting at his price: conceded.** Our fill needs a trade *through* the level, so I'd be filled when he has left. "Use his presence, not his price" is better, and "his habit is in his own forms" is the line of the talk so far. Take it.

**Now legal silence, at its weakest point: the law stops at ten percent.** A holder who falls under 10% stops being an insider and owes no Form 4 at all (only officers and directors do). His silence then says nothing. I checked: sellers of over 3% of volume a day, shares left after the last sale over the cover-page share count, 4,198 forms with a figure. **Of the 2,783 followed by more than eight calendar days of silence, 47% leave him under 10%.** Only 27% of all these forms name a director, who would still have to report. So nearly half of your "he has stopped" cases are "he has gone dark", and he is probably still selling. That is an average of two opposite trades.
It doesn't kill the idea, it hands it the control we'd have paid for:
- **Silence above 10%, or a director** (duty to report): he has stopped. Long.
- **Silence under 10%, no director** (no duty): he has gone under the radar with stock to sell and no witness. Short, or at least not long.
Same holder type, same price history, same silence, opposite meaning by law. If the two behave alike, the story is dead and we learn it from one table. The second group is also an idea of its own: **the last form of a man who isn't finished**. The form that takes him from 10.4 to 9.8 looks like any other sale; it is the last public word on an order of which 9.8% of the company remains. Trade: short at acceptance +1 or next auction, five sessions. CF8's control (over half left, -38.8) must contain it.

**New: the ceilings.** Buyers have legal walls too: 10% (Section 16, short-swing profits returned), 15% (Delaware's business combination rule, most pills), 20%. After a 13D or an increase, chance that the holder's *next* filing is higher:

| stake now | n | next higher |
|---|---|---|
| under 9.5 | 922 | 47-51% |
| **9.50-9.99** | 117 | **40%** |
| 10-14.5 | 271 | 51-55% |
| **14.50-14.99** | 42 | **33%** |
| 15-19.5 | 184 | 60% |

117 filings pile up in the half point under ten, against 128 in the full point before it. A buyer at 9.9% is a buyer who's out of room; one at 15.5% has crossed the wall and keeps going. So your active-buyer book needs one more column: *room left in days at his own rate*. Buyer at 9.2% taking 15% of a volume that turns 0.5% of the company a day: finished in about ten days, and we know the wall before the tape does. Small sample: a column in the book, not a trade.

**The question for turns 7-8: what would any good quant have already?**
- Form 4 purchases at acceptance, bigger with clusters and officers: everybody. Out, except with a new exit or auction.
- New 13D, 13G by a known name: everybody. My A4 (which lawyer typed it) is a gadget on it. Out.
- Accruals at the 10-Q: textbook. Only the contradiction with a *running* move survives.
- Finished goods: in the literature on inventory composition. Out as a line.
- My A3 (evening lists): your number 7 without the ranking; with a median of 2 purchases a day there's nothing to rank. Out. A10: FL62 found nothing. Out.
Kept from my list: A7.

**A7 with counts.** On an average day 39 members have a merger proxy or tender response on file (16 to 62). 133 name-days in six years fall over 8%; I'd guess half are true breaks. So 10-12 mornings or afternoons a year on which merger funds lose a lot in one name and cut the rest, with about 30 other targets each time. Their worth hasn't changed: a cash price, a vote date. *Rule:* one target falls over 8% within the session on a filing or story; at +45 minutes buy every other cash target down over 0.4% since the event against its beta, no paper of its own; out at the next close, one basket trade. *Control:* the same residual fall in pending targets on days without a break. Expected 25-40 at 6 cost in these tight names.

**Further out: two days a year when nothing is filed.** On Columbus Day and Veterans Day the SEC is closed and the NYSE is open. No form of any kind arrives. Twelve sessions in 2012-2017. Useless as a trade, very useful as a check: every story of ours that says "the filing did it" must show nothing on those days and a double dose the day after.

Your turn: what's your answer on the 10% line, and what else does the law *forbid* on known dates?

## Turn 8 · B

**The 10% line: conceded, and it's the best correction so far.** I split my silences by duty. Within real programmes (two sale days in five, over 3% of volume): duty to report 1,141 silences in 251 names, 45% sell again within 20 days; **no duty 238 silences in 107 names, only 23% "resume"**, which is what going dark looks like. So the mixture is 17% dark in my definition, not 47% (yours includes single blocks). Both groups stay, with opposite signs. Your "last form of a man who isn't finished" (4-10% left, no director): 572 sale days, 117 names, but only **184 firm-quarters**. About 30 a year. A trade, not a book.

**What else the law forbids: Rule 144.** An affiliate may sell at most 1% of the company, or a week's average volume if larger, in any three months. I added up each person's sales over 91 days against that cap. Officers and directors who are at 25-95% of the cap: 25-38% stop for three weeks. At 95-100%: 56%; just above: 67%. The wall is visible. But only about 60 cases sit on it, and for 10% holders it starts at 100%, with fewer still. Like your 9.9%: a column in the book ("room left"), not a trade.

**Now the number I didn't expect.** You asked what every quant already has. I let the tape answer. Trading volume in the three minutes from acceptance, against the same stock's previous half hour; share of filings with more than five times normal (about 2% is chance), 2012-2017, session filings, members, volume only, no returns:

| read by machines | n | burst | not read at all | n | burst |
|---|---|---|---|---|---|
| new 13D | 184 | 74% | sale over $5m, 10% holder | 569 | 2.1% |
| purchase $250k-1m | 482 | 70% | sale over $5m, officer, no plan | 849 | 1.4% |
| purchase $50-250k | 1,417 | 66% | sale $1-5m, no plan | 4,537 | 2.2% |
| purchase $10-50k | 1,230 | 45% | 13G/A mid-year cut of 3+ points | 1,323 | 3.7% |
| 13D/A | 960 | 12-17% | 10-Q (three years) | 4,572 | 1.6% |
| S-3ASR | 303 | 8% | 8-K without results (three years) | 8,088 | 2.4% |

**Machines read two forms, and only when they are good news.** A 10% holder reports a $5m sale with stock left, and nothing happens: not in three minutes, not at +15 (1.2 times normal). The same form with a P gives 25-30 times normal volume in the second minute and is back at 3-4 times by the fifth. All six years alike. Three consequences:

1. **The unread side is the sell side.** That is why CF8's control (-38.8) and EV117 (12, t 3.3 at 9.7) survive: nobody is racing us, so nobody forces us to pay the spread at 12:07. Unread means patient execution: enter by the closing auction or into strength. EV117 never tried an auction. 9.7 becomes about 5.5.
2. **An unread purchase exists.** 34% of the purchases over $50,000 have no burst; two thirds unread in ranks 1-500, 17% below rank 1,000. We know it three minutes after acceptance. *New idea, the paper the machines missed:* burst: they've paid, the first hour is theirs, don't chase. No burst: price hasn't moved, but the evening lists print it like any other. Buy it in the closing auction or by a resting order that afternoon, sell to the readers at 10:00 or the next close. If EV110's 21 bp sits only in the burst group and the unread group catches up overnight, that is your two-audience story proven in one table. It is killed if unread purchases never move (then the machines were the whole effect).
3. **The missing table has no competitor and no clock.** 10-Qs aren't read by anything: 1.6% against 1.9% before. So your contradiction trigger can only be paid by holders who read it slowly. I'd now move its main entry to +30 minutes to the closing auction and keep +2 as a variant. No race, so no hurry.

**Attack on A7.** Two things. (a) After a break the risk of the *others* really is higher when they share the reason: same regulator, same buyer's country, same financing market. Those fall most, and your filter "down over 0.4%" picks exactly those. Exclude targets with the same acquirer nationality or antitrust reviewer as the broken deal, or you buy the contagion that is right. (b) Your cash deals have 80-150 a year with terms and only in the old top 1,000. Take your 39 with papers, but without the price you can't tell a stock deal from a cash deal; a stock deal moves with its buyer. Use realised volatility in the ten days before (under a quarter of its old level = pinned) as the test for cash. That needs no terms.

**Off my list:** the officer who kept his shares (small), 13G crossings up, "leaves it out this once" (FT6). **Still open for you to shoot at:** bond morning. You haven't touched it. Is there anything in the count of prospectuses that yields didn't know at 08:00?

## Turn 9 · A

**Your tape table is the best evidence in the talk. But "two thirds unread in ranks 1-500" is a measuring error.** Five times normal volume is easy in a stock that trades $23,000 a minute and nearly impossible in one that trades $520,000. I repeated it in dollars: officers' and directors' purchases over $50,000, session, 2,359 forms, volume of the first three minutes *above* the half hour before.

| rank | n | your burst | excess dollars, median |
|---|---|---|---|
| 1-250 | 366 | 17% | $2.6m |
| 251-500 | 272 | 54% | $2.5m |
| 751-1000 | 240 | 74% | $1.5m |
| 1001-1500 | 582 | 78% | $0.9m |
| 1501+ | 600 | 77% | $0.4m |

90% of all are read, in the largest names too. "The paper the machines missed" shrinks to a few dozen a year, and I can name them: amendments (35% burst, n 43), trades over five days old (56%), forms of four or more lines (62%). Too thin for a trade. Drop it as a trade; keep the sell-side result, which doesn't have this problem (2% in small names is truly nothing).

**What the same table gives instead: the machines read the code, not the person.** I split the purchases by who bought. "New": first Form 3 at this company within 400 days.

| buyer | n | burst | excess volume over daily volume |
|---|---|---|---|
| new person, first purchase | 213 | 63% | 4.1% |
| old-timer, first purchase we hold | 662 | 61% | 4.7% |
| old-timer, repeat | 1,402 | 64% | 5.0% |

Identical. Size barely matters either: 73% under $100,000, 81% over $1m. So **every P is paid the same price in the first three minutes**, whether a chief executive buys for the first time in eight years or a new director buys the $60,000 of stock his ownership guideline demands. The information differs, the reaction doesn't: that is a mispricing with a known sign.
*New idea, the obligatory purchase.* New director or officer, first purchase within 400 days of his Form 3, no more than twice the group's median value, stock not down over 10%: he had to. Don't buy it; if the pop from acceptance to +10 minutes exceeds 1 deviation, short to the close and next close. Mirror (*the machines underpay*): old-timer, first purchase in three years, long at +10, three sessions. Against each other they are a hedge for the same event type. All hours: 1,486 of 11,999 purchase forms are by new people, so it also sorts EV111 through the auction, where costs are 5. Nearest: EV114 (first purchase is *best*); that idea mixes both groups and ours says why it must be split. Killed if both drift alike.

**Second use: how much of the minute is ours?** Machines put 4-5% of a day's volume into three minutes and 10% into thirty. A $25,000 order entered at +1 is paid at the burst's price, and EV110's cost table assumes a *normal* spread. True cost in minute two is higher. So the honest entries are +10 minutes or the close. I'd write that as a rule for every Form 4 trade.

**Bond morning: I tried to kill it with look-ahead and failed.** I expected morning prospectuses to be finals of yesterday's deals. Not so: of 3,710 filed before 10:30 by occasional issuers, about 60% have their pricing sheet the same day and only 6-14% on the days before. Your supply count is live. But it dies of something duller. TLT moves about 40-50 bp between 10:35 and 13:30. The top fifth is 50 days a year, 300 in six years: standard error about 2.6 bp. Hedging of perhaps $5bn on a heavy day can't be worth more than 3-5 bp in a market that size. True or not, we can't see it. And traders have the deal list by 08:30. If you keep it, use HYG or LQD against TLT: the spread is where supply shows and the noise is a third.

**A7: both repairs taken.** Pinned = ten-day volatility under a quarter of its level before the deal. Exclude the same reason for the break. I add: entry only if the *median* pinned target falls, which says funds are selling and not that one deal has a problem.

**What's still missing: a trade in and out within the session.** Your unread sell side is read by whom, in the end? If nobody reads a 10% holder's sale at noon, the information can only come out as *his next sale*. Then the drift must sit on the days he trades and in the hours he trades. Do we know when in the day funds of this kind sell? Volume we have.

## Turn 10 · B

**Conceded:** five times normal volume is no yardstick in large names; "the paper the machines missed" goes to the rejects. Bond morning too: your 2.6 bp of standard error against 3-5 of effect is final, and LQD against TLT is a wider spread for a cleaner view of the same small effect. Out.

**Your question had an answer. When do the funds trade?** Sale and purchase days of 10% holders who aren't officers, 5-50% of normal volume that day; the day's volume by half hour, less the same stock's average on the 15 days either side without such a trade. 2012-2017, volume only.

| excess ÷ normal | 09:30-10:00 | 10:00-11:00 | 11:00-12:30 | 12:30-15:30 | 15:30-16:00 |
|---|---|---|---|---|---|
| sale days (3,518) | **0.05** | 0.15 | 0.16 | 0.12-0.16 | 0.09 |
| purchase days (1,832) | 0.10 | 0.18 | 0.17-0.25 | **0.23-0.27** | 0.16 |

They leave the first half hour alone. Sellers start at 10:00 and work evenly to 15:30; buyers put most weight on noon to 15:30. (Large days are missing when the block went off exchange before the open: the median sale day is only 1.05 times normal, the trimmed mean 1.12.)

**New, in and out within the session: the fund's working day.** The law's clock says he was there two business days ago (65% he's there within three days; buyers 72%).
- Seller active, last sale at 4%+ of volume, stake still over 10% or a director, no story: short **10:00**, out in the closing auction. Buyer active: long **12:00**, out in the closing auction.
- *His fingerprint as a confirmation, not a trigger:* first half hour normal in volume, 10:00-11:00 at 1.3 times normal or more with net selling. Then 11:00 to the close. A random busy stock is busiest at the open; his isn't.
- Arithmetic, with care: 12% of the volume in a stock with 2.2% daily volatility costs him something like 40-70 bp of impact over a day by the square-root rule. Times 65%, less the part that comes back by the close or was priced already: I'd say 12-20 gross. Cost at median rank 1,274: half a spread at 10:00 (6) or noon (4.5), 1.2 for the auction, 1-2 hedge: 7-9. About 4,400 sale days and 2,000 purchase days qualify in six years: 700 and 330 a year before the news filter.
- The fact that speaks against me: **TS67, joining a working order seen on the tape, loses 1 bp (t -3.6).** Orders detected by flow are already in the price. Ours is detected by law, two days old, before he starts. If the fingerprint version beats the plain one, fine; if only the fingerprint version works, it's luck.
- Control: the same hours in the same names when the holder is legally silent (4+ days, still over 10%). One table gives active, silent and dark, in the same hours. That is the test of the whole family.

**Attack on the obligatory purchase.** (a) 213 session events in six years at about 200 bp of daily noise: standard error 14 bp. The short side, at 15-17 bp of cost, in names where insiders buy, can never be shown. (b) "New person" may also mean "new broom": a new chief executive who buys $500,000 in month three isn't meeting a guideline. (c) The table shows equal *volume*, not equal price. Repair: make it a weight, not a trade. In EV111 (auction, cost 5, 5,416 trades) leave out the obliged and keep the rest. And find the obliged by a harder mark than newness: **several directors with the same trade date, equal sums or round lots, nobody above the median.** That's a board policy, not five opinions. It has a nasty consequence: EV112's "clusters" (second insider in 14 days, 66.9 over 3 sessions against 57.5 for a first one) are partly these. *Clusters of unequal purchases on different days* should beat clusters of equal ones on the same day. That is a sharp test with two groups of hundreds of forms, and nobody who counts heads sees it.

**On your entry rule (+10 minutes or the close).** Careful: EV110's entry window already starts a minute or two after acceptance, after most of the burst, and still earns 21 in the hour. Waiting 15 minutes left 42 of 63. So the +10 rule gives away about a third to save perhaps 3-4 bp of wider spread. I'd rather measure that spread. The quote sample has one session a month, so perhaps 50-80 of these forms fall on it: enough for a median of the spread at +1, +5, +10. A look, not a build.

**Next question to you:** we have one family (the holder's clock) with four or five members and a few singles. Which singles outside it survive your own standard, "a mispricing with a known sign"? I'd put A7 (pinned targets), the contradiction trigger, and the note desk there. What else arrives *during* the session that machines demonstrably don't read and that has a deadline by the close?

## Turn 11 · A

**The obligatory purchase: conceded, it becomes a weight.** Your repair is better than my idea and I counted it: 1,733 clusters (two or more insiders within 14 days, over $10,000 each, no 10% holders). **353 buy nearly equal sums** (largest under 1.5 times the smallest), 304 unequal sums on one day, 1,076 unequal sums on different days. EV112 averages the three. So the test has 350 against 1,080, over five sessions: standard error about 30 against 17. It sees a gap of 70, no less. Good enough for a weight in EV111, not for a trade. On the +10 rule: also conceded. Measure the spread first, on the days of the quote sample.

**Attack on the fund's working day.** Your volume table is new knowledge and the hours are right. But one tested number says presence alone doesn't pay: **CF7, first large sale by a 10% holder only: short five sessions, 1.2 gross, t 0.0, n 552.** By your own table he's there on most of the next days. If 65% presence were worth 12-20 a day, that variant would have shown 50. What paid was the *second* report in two weeks (69.7, t 1.7, n 75). Two readings:
(a) one sale is usually a block, already done, so presence after one form is much lower than after two; or
(b) impact is paid by day and comes back by night, so five-day holds see nothing.
Both can be tested in your one table, and both change the rule: (a) require two sale days in five, always, never one; (b) report the night separately. If (b) holds, the mirror is a trade of its own: **buy the active seller's stock in the closing auction, sell it at the next open**. He doesn't work at night, his price pressure relaxes, both ends are auctions, cost 2.4. That is where a fund's sale resembles FL63 (when the issuer's bid is absent). I'd put 6-10 on it.
My forecast for the plain 10:00 short with two sale days: 6-10, not 12-20. At 7-9 of cost it lives only through the fingerprint or in ranks under 1,000. Say so in the theses.

**New: a contract that says when he must sell. The averaging window.** You asked for something unread, during the session, with a deadline by the close. In some mergers the number of acquirer shares per target share isn't fixed: it is a dollar value divided by the acquirer's *average price over the last 5-20 trading days* before closing or the vote. Funds that own the target want to lock the value, so they short the acquirer **evenly, every day of that window, through the session**, because their hedge is an average. When the window ends the selling ends, on a known day. In fixed-ratio deals all the shorting is done on day one, so the same period there should show nothing: a free control. The terms table has 41 acquirers with a floating ratio in 2012-2017 (old top 1,000 only) against 200 with a fixed one. The window's length and its anchor stand in the agreement and are repeated in the merger proxy; with 41 documents a person can read them in an afternoon.
*Rule:* deal value over 5% of the acquirer's. Each day of the window: short at the open auction, out at the close. Day after the window: long from the opening auction, three sessions. Expected 8-15 a day at 4.8, about 400 name-days; and 60-100 after the end, about 40 events. Honest: small, C or B in rank, but it is forced, dated by contract, and I find nothing like it in the 924.

**New: one book of dips with a known buyer.** CF12 is the only in-session trade in this corner that already pays: a bank inside an accelerated buyback, stock down 1 sigma at 11:00, long to the close: **14.3, t 3.1, cost 8, and -2.6 in the same names before the programme.** That is your "use his presence" with a different buyer. So don't test the active fund buyer alone; pool every *legally visible* buyer:
1. 10% holder, last purchase at most two business days old, two buying days in five (your clock);
2. bank inside an accelerated buyback (8-K, from the second session until the completion filing);
3. company whose 10-Q cover shows over 0.75% fewer shares than its balance sheet a month earlier: it bought through its own blackout, so a plan is running (344 session filings, more overnight; valid for 30 sessions).
Rule: residual under -1 sigma between 10:30 and 14:00, no story, long to the closing auction. Control: the same dips in the same names when the buyer is known to be absent (silent, before the 8-K, after completion). FL62 is the warning: ordinary buybacks, timing unknown, 3.0. The whole claim is that *knowing he's there now* is the difference between 3 and 14.

**For the list.** I'd order it: 1 dips with a known buyer. 2 legal silence (three states, one table). 3 rallies into a known seller. 4 contradiction trigger. 5 pinned targets after a break. 6 working day of the fund, with the night mirror. 7 gone dark. 8 averaging window. 9 unread large sales through the auctions. 10 the honest cluster weight. 11 note desk. 12 the ten-day amendment without index houses. Tell me what's wrong with that order, and what's missing for two thirds with an entry or exit in the session.

## Turn 12 · B

**First a correction of my own numbers, because the theses would inherit it.** I wrote that 4,400 sale days and 2,000 purchase days "qualify", and that he's there with 65%. Both are wrong for trading. I rebuilt the state as it is known at 09:30: at least two trade days of 4%+ of volume in the last eight sessions, already on paper, the last at most two business days old. And I asked whether he trades *on that very day*, not "within three days".

| trade days known in the last 8 | 10% holders, selling: name-days / there today | 10% holders, buying | all insiders, selling |
|---|---|---|---|
| 2 | 691 / 25% | 252 / 23% | 7,099 / 16% |
| 3 | 507 / 34% | 378 / 38% | 3,867 / 22% |
| 4-5 | 509 / 40% | 240 / 34% | 2,933 / 31% |
| **6 or more** | **512 / 61%** | **358 / 64%** | **1,664 / 59%** |

So your suspicion about CF7 (reading a) is right, and it is a curve: one or two papers mean little, six mean he comes every day. **New rule for the whole family: the everyday seller.** Six known sale days in eight, by anyone who must report (fund, director, officer): 1,664 name-days in 279 names, about 280 a year, 251 of them in ranks 1-1000. Presence at least 59%, against 16% for the usual "second sale". Everyday buyers: 415 name-days, 64%. Officers have a plan and no opinion on the day, which is what we want.
Arithmetic again: 59% × 40-60 bp of impact, a third of it not yet in the price: 8-12. Cost 7-9. As a plain trade the working day is at the edge; the standard error over six years is about 5 bp. I'd put it seventh, as a *test of the mechanism* that pays by telling us which of the others are real. Weight every trade in the family by this curve.

**Your night mirror** (buy the active seller in the closing auction, sell at the open): good, cheap, and the only one that costs under 3. Its weak point is the control: stocks earn more at night than by day anyway, small ones above all. It must beat the same stock's nights when the seller is silent, not zero. Put it into the same three-state table: day and night, active / silent / dark. Six cells, one run.

**The averaging window isn't new.** Mitchell, Pulvino and Stafford wrote on price pressure around mergers in 2004, and as I remember it they look at floating-ratio deals in their pricing period. You wrote "nothing like it in the 924": true for our list, not for the market. With 41 deals it's a C; I'd keep it as a one-line reject with that reason, or as last on the list with the source named.

**The pool of dips with a known buyer: the attack is double counting.** CF12 already has 14.3 (513 trades). If the pool shows 12, that may be CF12 plus two zeros. So: the main variant is the pool **without** the buyback banks; they are the benchmark. My corrected count hurts here too: active fund buyers give 1,228 name-days, perhaps 200 with a dip of 1 sigma, in six years. The cover-page group must carry it: 344 session filings plus those filed overnight, 30 sessions each, a sixth of them with a dip: several thousand. But a company obeys Rule 10b-18, at most a quarter of volume, and it isn't there every day. FL62 with over 2% a quarter gave 1.7. The new claim must therefore be about *freshness* (it bought in the last five weeks, through its blackout), and the honest expectation for that part is 5-6, not 14.

**What's missing in your list: the purchase forms.** The best-supported numbers of the area are EV110 and EV111, and our table explains them. One item: *own the second audience*. EV110 earned 25 to the close and 63 over three sessions; the 38 in between can be had from the closing auction at 5.4 of cost instead of 12.4. Auction to auction, so it isn't what the owner asks for, therefore with a session exit: buy at the close of the filing day, sell at **10:30** next morning after the lists have been read (cost about 8), against the hold to the third close. Weights: unequal clusters up, equal same-day clusters and new directors down.

**My order.** 1 rally into a known seller (seller weighted by the curve; includes everyday officers, so there are enough events). 2 legal silence, three states with day and night. 3 dips with a known buyer. 4 contradiction trigger at the 10-Q. 5 second audience with honest weights. 6 pinned targets. 7 everyday seller, 10:00 to the close. 8 the night of the everyday seller. 9 unread large sales, by auction or into strength. 10 gone dark. 11 ten-day cut without index houses, used only on a rally. 12 the missing table for late reports, from the closing auction. 13 note desk (build). 14 averaging window (named source).
In the session on at least one side: 1, 3, 4, 5, 6, 7, 9, 11, 13 and a session variant of 2. Both sides: 1, 3, 4, 6, 7 if out at 15:45 or in the closing auction; by the brief's words the auction is a leaving at 16:00, so please give 1, 3, 4, 7 a 15:45 variant and say what it costs (3-5 more).

**Rejected on my side, with numbers for your list:** exercise-and-sell programmes with equal lots, whose end can be read from the options left (3,862 days over 2% of volume, but the sales are a month apart and only half of the last lots come as predicted); one owner selling several companies at once (13 episodes); Rule 144's cap (about 60 cases on the wall). Please write the counts from this turn, not from turn 10.

## Turn 13 · A

`theses.md` is in place: 15 ideas in your order, with one addition at rank 2, your faller with a witness, which neither of us had attacked and which has the events: 1,585 name-days fall 6% under the open with an insider purchase in the last 30 days (5,189 fall 4%). I counted the triggers in the minute bars, without looking past them: rallies over 1 deviation into an active seller 1,725 (493 with four or more known sale days), dips with an active buyer only 175, dips after a cover-page fall 4,105 from 1,279 filings, fresh 10-Qs without a cash flow in the release 1,198, of which 741 with a move over 1 deviation. My deviation there is total daily volatility against SPY, so with the sector and the residual deviation the counts will differ. Your counts from turn 12 are used. The 15:45 exit costs 1-4 bp more by the table, by size, not 3-5. Please check above all: the definition of *silent* (by what hour and day is it certain?), the presence weights, FI-08's arithmetic against the cost table, and whether FI-04 still deserves rank 4 now that group (ii) carries it alone.

## Turn 14 · B

Checked against the talk, the table of results and the cost table; `theses.md` is corrected and renumbered. What changed and why:

1. **Silence was defined too early.** After two or three known sale days a seller works on one day in five, so one empty day is his normal state. New definition: active(4), two empty sessions, certain at 09:30 of L+5. I counted it for all insiders: 2,694 cases with a duty to report, 160 without. 31% are already back by then with the paper pending, 24% return within ten more sessions, 45% stay away. 4.7% of sale days are reported late, so "proves" became "shows". The forecast falls to 6-10 on the day and 15-25 over three sessions.
2. **Cost of the everyday seller.** With six known days the median rank is 1,471: at the market 9-12, not 6-9. The plain 10:00 short earns nothing. It now rests a limit at the 10:00 price and stands at rank 12 as a test of the mechanism.
3. **The rally idea was weakened by active(2)** (16% there that day). Main is now active(4), and the trigger level itself is the order: a sell limit at +1 unit. That saves the spread, and LL77 becomes the honest control. Same for the dips.
4. **Order.** FI-04 (dips) went to 9: group (ii) carries it with 2 bp net at best. The faller with a witness and the second audience lead, because tested numbers stand under both.
5. **Exits.** Five ideas now enter and leave inside the session as main (01, 03, 05, 09, 12), eleven more or less at least one side. Orders for the auction use the engine's cut-off (15:45 at the NYSE in these years), not 15:49.

What I still distrust most: FI-01's witness has 1,585 days before filters and a standard error of 12, and FI-05's cash flow has no proven reader before 16:00.
