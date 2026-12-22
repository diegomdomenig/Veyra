# Round 4 ideas: information events (NE)

*2026-12-22. Ideas only, nothing was run on returns. Learned from 2012-2021. I counted coverage, timing and trigger frequency on 2012-2021 where a number is given. Benzinga text is described, never quoted.*

*Disclosure: my session carried project notes and commit titles saying how many trades of earlier rounds held on 2022-2023, and a figure for a combined book. They did not say which trades. I opened no such file and used none of it.*

## What the tests taught, and what follows

1. **The evening has two halves, and only the second is news to the next day.** The move during the call goes on (+30 bp to the close, 9 of 10 years); the first reaction does not (-2). Yet any evening move that still stands at 09:25 goes on to 10:00 (+36). So thin evening prices are not wrong because they are thin. What lasts until morning has been tested, and what was said last has been heard by few. We guessed the call's time in round 3. **It is printed in the release**: about 77% of the releases we hold name an hour, and about 2,100 calls a year start between 09:30 and 16:00, when we can trade.
2. **Silence is the best news filter.** 8-Ks nobody wrote about +43 to the next close, the same with a story +1. Results found only in the 10-Q +88. Filings after 17:30 +25, before +4. The edge is not in reading faster but in reading what is left lying.
3. **The type of paper can matter more than the reaction.** An auditor change was worth +89 short whatever the price did; planned exits after a fall did as well as abrupt ones; buybacks "with results", the control, beat buybacks alone. Where few people read, the first reaction is a poor judge.
4. **Our estimates were not from the day, but the headlines are.** I had treated point-in-time estimates as missing. They are in about 11,000-15,000 headlines a year ("reported against estimate"), and 91% parse with one simple rule. From 2013, 2,400-4,700 a year do the same for the outlook. This repairs every results trade.
5. **Supply has kinds.** Shares already sold overnight keep falling (-40 from 10:00, never positive in ten years, the opposite of the thesis). Firms short of cash that find a lender rise. What counts is whether holders must sell from here on, and to know that one needs forms nobody screens: distributions to partners, resale registrations, vesting days.
6. **The first minutes after news have a one-sided tail.** Resting limits lost 10 to 27 bp with a median near zero. A median of zero and a mean of -27 says: be the stop order, and keep the winner.
7. **One event earns 12, two that agree earn 25.** Each alone is below its cost. This argues for one score per name, traded once a day in an auction, rather than a hundred small trades.
8. **Two dead ends I checked before writing.** Article revision times: from 2017 on under 2% of stories change more than five minutes after publication, 0.03% in 2018; there is nothing to use. Registry dates of trial stops are today's record, not that day's. Neither appears below.

## Conventions for every thesis

Unless a rule says otherwise: top 2,000 names, $25,000 a trade, hedged with the sector ETF (SPY where none fits), costs from the v2 model. A story is known one minute after publication, a filing one minute after acceptance; orders for the opening auction are fixed at 09:25 and for the closing auction at 15:40. "Unit" is the name's normal move for that length and time of day, from earlier days only. "Next auction" means the closing auction for events until 15:30 and the opening auction for later ones. Every cut-off is as written; where a choice remains it is made on 2012-2017 and judged on 2018-2021. **Expected figures are my guesses**, taken from the parents and cut down, not results. The checked trades of round 3 (LL25, LL21, EV110, EV111, EV122, TS27, FL26, EV21, EV12, LL58, EV39, LL77, FL95, EV34, EV129, EV130, EV60) appear only as parents. All of this would add about 400 variants, so a t of 3 will again be weak evidence.

## Part A. New theses

### A1. The conference call: the event with a published starting time

#### NE1 · The call starts at ten
- **Story:** The release gives the numbers, the call gives the reasons, and the call's starting minute is printed in the release. About 2,100 calls a year start between 09:30 and 16:00, when the stock is open and liquid. Readers of the release think the event is over; analysts who heard the answers trade during and after the call.
- **From:** F121 EV59: after evening results the move during the call carried on (+30 bp, t 3.3), the first reaction did not (-2). F123 EV62: results that land in the session drift (+50 to the next close). Paper: Matsumoto, Pronk and Roelofsen 2011 (calls add information to the release).
- **Rule:** Reporters whose release (known before the call starts) names a call at `c` between 09:30 and 14:00. Move from `c` to `c`+45 minutes against the sector ETF, in units of the name's normal move for that time on a results day. Over 1 unit: follow at `c`+46. Out in the closing auction. Skip if the parsed time is not confirmed by a jump in trades within 15 minutes of `c`, a check that uses only the past.
- **Variants and control:** main; next close; entry at `c`+75 (after most prepared remarks); ranks 1001-2000. Control: the same reporters and the same clock window on reporters whose call was already over.
- **Expected:** 15-35 bp gross, 2-3 trades a day in season; cost about 9 (one taker side, one auction). Strongest where few analysts cover the name and where the move came with high volume. Refuted if reporters whose call is over drift as much.
- **Data:** have, to build: call clock (F1), one pass over the release text we hold.
- **Priority:** A. The largest untouched set of timed information events in our data.

#### NE2 · The call takes back the gap
- **Story:** When management explains a beat away, or calms a miss, the price turns during the call. Overnight holders of the gap trade are slow to leave, because the headline number still reads well.
- **From:** F121 EV59 "call against first reaction" +20 (t 1.8), measured with a crude evening split; here the call minute is known and the market is open.
- **Rule:** Same events as NE1, gap over 1.5 normal nights. In the first 45 minutes of the call the stock gives back at least a third of the gap (sector-relative). Trade with the call, against the gap, at `c`+46; out at the close.
- **Variants and control:** main; next close; half of the gap; results out the evening before only. Control: a third of the gap given back in the 45 minutes before the call.
- **Expected:** 20-40 bp gross, under 1 a day; cost 9. Refuted if giving back a gap before the call predicts as well (then it is plain reversal).
- **Data:** have, to build: F1.
- **Priority:** A. Cheap once F1 exists; it separates news from reversal cleanly.

#### NE3 · The evening call by its own clock
- **Story:** After 16:00 results the call starts at 16:30 or 17:00 and its move is made in a thin market by the few who listen. The next opening auction is the first time everybody else can act, and it does not go all the way.
- **From:** F121 EV59 "the call's move alone": +30 open to close, 9 of 10 years, with the call guessed as "from half an hour after the release". The reaction before it earned nothing.
- **Rule:** Evening reporters with a parsed call time. Price just before `c` against the last price between `c`+50 and 20:00. If over 1.5% and still held at 09:25 (at least half), go with it in the opening auction; out at the close, hedged with the sector ETF.
- **Variants and control:** main; to 10:30; no "held" condition; call starting 17:00 or later (thinner). Control: the same clock window for reporters whose call is the next morning, whose evening move has no call in it.
- **Expected:** 30-45 bp gross, 2 a day over the year (15 a day at the peak), cost about 4 with two auctions. The control is what makes this a real test of the call. Refuted if the control moves carry on equally.
- **Data:** have, to build: F1.
- **Priority:** A. A better-defined version of a clear result, with a placebo EV59 lacked.

#### NE4 · Evening results, breakfast call
- **Story:** About 750 firms a year publish in the evening and talk between 08:00 and 09:30 the next day. The evening price is set without the call; the call's own move happens minutes before the auction, when many opening orders are already in.
- **From:** Extension of NE3. New split.
- **Rule:** Move from `c` to 09:24, in units of the evening move's size; over 0.3 and over 0.7%: with it in the opening auction, out at 10:30.
- **Variants and control:** main; to the close; only where the call opposes the evening move; ranks 1001-2000. Control: the same firms' pre-market move before `c`.
- **Expected:** 15-30 bp gross, about 2 a day in season, cost 4-9. Refuted if pre-call moves predict the same.
- **Data:** have, to build: F1. Pre-market prints are thin before 2020 outside large names: count first.
- **Priority:** B. Same tool, noisier window.

#### NE5 · What the competitor says at eleven
- **Story:** Answers about demand, pricing or inventories concern the whole industry, but peers' holders do not listen to a competitor's call. Peers follow after the reporter has moved.
- **From:** F67 LL23 (peers behind a morning reporter follow to the close, +7.5, t 8.8; +16 in ranks 1001-2000); F70 EV150 text peers +17 in the small half. Those time the reporter's numbers, not the call.
- **Rule:** A reporter's in-session call move (as in NE1) over 1 unit. The three closest text peers (tnic3) and the names the same brokers cover that moved less than a third of what their usual link implies: follow at `c`+46, out at the close.
- **Variants and control:** main; next close; peers that have not reported yet this quarter; peers in ranks 1001-2000 only. Control: matched names of the same sector without a link.
- **Expected:** 8-20 bp gross, 5-10 a day in season, cost about 10: only the small, unreported peers may clear it. Refuted if unlinked names of the sector move as much.
- **Data:** have, to build: F1; links are there.
- **Priority:** A. Joins the two strongest findings of round 3 (peers are slow; the call matters).

#### NE6 · Waiting for the call
- **Story:** Between the open and the call nothing new is said. Moves in that window are made by people guessing or getting out, and the call resets them.
- **From:** New. Round 3 found that moves without news come back.
- **Rule:** Morning reporters with a call at 10:30 or later. The sector-relative move from 09:45 to `c`-5 over 1.5 units: against it at `c`-5, out at `c`+60.
- **Variants and control:** main; only moves against the gap; only on volume below the reporter's own morning pace; out at the close. Control: reporters whose call was before the open, same clock times.
- **Expected:** 8-15 bp gross, 1 a day, cost 8. Refuted if the control reverses as much, or if the call pushes the lull's move further (then it was a leak, which is a trade in the other direction).
- **Data:** have, to build: F1.
- **Priority:** B. Either sign teaches something, but the size is probably small.

#### NE7 · Results without a call
- **Story:** Nearly a quarter of releases mention no call. Where a firm of the lower half has never held one, nobody explains the quarter to anybody, and the price takes days to find it.
- **From:** F129 EV75: results that came without any release went on by +88 bp over 3 sessions (t 2.4).
- **Rule:** Ranks 501-2000, release text names no call and the firm named none in the last four quarters. Surprise from two accounting lines in the release against the year before (or the headline's estimate, F2) in the outer third, reaction under 1 unit. In at the first auction after the release, 3 sessions.
- **Variants and control:** main; 5 sessions; reaction ignored; firms that dropped a call they used to hold (short, whatever the numbers). Control: same surprise and reaction with a call.
- **Expected:** 30-60 bp gross, 1-2 a day in season, cost 6-15. Refuted if firms with calls drift the same.
- **Data:** have, to build: F1, F2.
- **Priority:** B. Fits the silence finding; the group is small and illiquid.

#### NE8 · A call nobody planned
- **Story:** When a firm sets up a call outside results season, it has something to explain. The invitation comes minutes to hours before the content is understood.
- **From:** New. F130 EV81: 8-Ks without a story carried on (+43 to the next close, t 2.1).
- **Rule:** 8-Ks without item 2.02 whose text invites to a call or webcast the same or next day. After the call has run 30 minutes, go with the move since the filing if over 1 unit; out at the next close.
- **Variants and control:** main; from the filing minute; call in the session only; deals (1.01) excluded. Control: 8-Ks with the same items and no call.
- **Expected:** 20-50 bp gross; I expect 150-300 a year, cost 12. Refuted if same-item 8-Ks without a call match it.
- **Data:** have for about 1,900 firms of the old top 1,000 (8-K text 2012-2021 on disk); to parse.
- **Priority:** B. Good story, number of events unknown until parsed.

### A2. What the headline said at that minute

#### NE9 · Three numbers that agree, and a small gap
- **Story:** Profit, sales and outlook each come with the estimate of the day in the headline. When all three beat and the price hardly moves, someone large is selling into it, and stops within days; when all three disagree the gap is a guess.
- **From:** F120 EV55: gaps that agree with the surprise carried on (+26 to the next close, t 3.7) although our stored estimate may have been edited later. Headlines are the clean version.
- **Rule:** From headlines before 09:25: sign and size of EPS, sales and outlook against the estimate quoted there. All available numbers (at least two) agree and beat by over 2% of the estimate in EPS terms or 1% in sales; gap in that direction but below half of the name's usual response to such a surprise (last 8 quarters). In at the opening auction, out at the next close.
- **Variants and control:** main; close; ranks 1001-2000; all three present. Control: same gap size, numbers that disagree.
- **Expected:** 20-35 bp gross, 2-4 a day in season, cost about 5. Refuted if numbers do not matter given the gap.
- **Data:** have, to build: F2 (91% of about 126,000 EPS headlines of 2012-2021 parse with a simple rule).
- **Priority:** A. The first test here of an estimate that is truly from that minute.

#### NE10 · The outlook came a minute later
- **Story:** The first headline carries last quarter, the outlook follows a median of one minute later. Fast traders and readers act on the first; the price that matters belongs to the second. When they conflict, the evening price is a mixture.
- **From:** New timing. Guidance itself was strong in round 3 (F124 EV39, on the checked list; here it is only the tie-breaker inside results).
- **Rule:** About 7,500 firm-days with separate EPS and outlook headlines. They point in opposite directions. Side of the outlook, in the next auction, out at the close, if the price at 09:25 has moved less than 1.5 usual results reactions that way.
- **Variants and control:** main; next close; only gaps still on the side of the EPS headline; outlook for the full year only. Control: the side of the EPS headline on the same days.
- **Expected:** 20-40 bp gross, about 300 a year with conflict, cost 4. Refuted if the control does as well or the gap already contains all of it.
- **Data:** have, to build: F2.
- **Priority:** A. Few trades but a sharp and cheap test.

#### NE11 · Numbers nobody traded before the open
- **Story:** In the lower half many results and outlooks come out while nobody trades: about half of the 2,000 names trade at all between 16:01 and 17:00 (May 2013 and 2017; 70% in 2021) and about a quarter in the last hour before the open. The auction is then the first price, set without a reference.
- **From:** F103 EV12 (on the checked list: thin pre-open news, any news, followed from the open's first move). This takes the sign from the numbers, not from the price, and the entry from the auction.
- **Rule:** Ranks 501-2000, results or outlook headline between 16:00 and 09:20, agreeing surprises (as in NE9), extended-hours volume under 0.1% of a normal day. With the surprise in the opening auction; out at the close.
- **Variants and control:** main; 3 sessions; no print at all; quiet mid-quarter outlook changes only. Control: same surprises with extended volume over 1% of a normal day.
- **Expected:** 30-50 bp gross, 2-3 a day in season, cost 5-9. Strongest in ranks 1001-2000. Refuted if traded and untraded ones drift alike.
- **Data:** have, to build: F2.
- **Priority:** A. No price signal needed, so it can use the auction, which most news trades cannot.

#### NE12 · A beat of a lowered bar
- **Story:** The estimate quoted with this quarter's outlook three months ago can be compared with the one quoted today. Firms talk analysts down and then beat. The headline says beat, holders of the older number know it is a miss, and the pop is sold during the day.
- **From:** New here. Paper: Richardson, Teoh and Wysocki 2004 (walk-down to beatable targets).
- **Rule:** EPS headline beats today's estimate but lies below the estimate quoted with last quarter's outlook, or below the midpoint of the firm's own range then. Gap up over 1 unit: short in the opening auction, out at the close.
- **Variants and control:** main; 3 sessions; own range only; mirror (miss of a raised bar with a gap down, bought). Control: beats of both bars with the same gap.
- **Expected:** 10-25 bp gross, about 200-400 a year, cost 5. Refuted if both kinds of beat trade alike.
- **Data:** have, to build: F2, F3.
- **Priority:** B. Well founded, but a professional market may do this sum at once.

#### NE13 · "May not compare"
- **Story:** The newsroom marks 300-1,000 results a year as not comparable with the estimate because of one-off items. Programs trade the raw difference anyway; people who read the tables correct it in the first hour.
- **From:** New.
- **Rule:** Results flagged so, gap over 1.5 units in the direction of the raw difference: against it at 09:45 if the first 15 minutes have not extended it; out at 11:30.
- **Variants and control:** main; opening auction; to the close; raw difference over 20%. Control: unflagged results with the same gap and the same raw difference.
- **Expected:** 15-30 bp gross, 1 a day in season, cost 9. Refuted if unflagged ones reverse as much.
- **Data:** have.
- **Priority:** B. Simple, fresh, quick to test.

#### NE14 · The outlook on page three
- **Story:** Small firms put the new range in a paragraph near the end. If no headline carries it, only people who read the release know.
- **From:** Guidance (F124 EV39) and silence (F130 EV81) were both strong; nobody has joined them.
- **Rule:** Range parsed from the release, matched to the same item in the previous release (F3); midpoint changed by over 2%. No outlook headline within 60 minutes. With the change in the next auction, 3 sessions.
- **Variants and control:** main; close; only where the EPS headline points the other way; ranks 1001-2000. Control: the same change with a headline.
- **Expected:** 25-50 bp gross, 200-500 a year, cost 6-12. Refuted if it is only the results drift.
- **Data:** have, to build: F3 (about a third of releases give a numeric outlook).
- **Priority:** B. Parsing ranges well is the work; the language model could do it later.

#### NE15 · The headline was wrong
- **Story:** A corrected headline means some orders were sent on a false number. Those positions are closed when the correction appears.
- **From:** New.
- **Rule:** A story marked as a correction or clarification within 4 hours of an earlier one-ticker story on the same firm and topic. The move between the two over 1 unit: against it at the correction +1 minute, out after 60 minutes.
- **Variants and control:** main; to the close; numbers only. Control: same delay after an ordinary follow-up story.
- **Expected:** 20-40 bp gross, perhaps 30-80 a year, cost 15. Refuted by the control.
- **Data:** have. The mark must be told apart from routine updates (thousands a year in early years).
- **Priority:** C. Few events.

### A3. The release itself, read without a language model

#### NE16 · The number they stopped giving
- **Story:** Firms drop a figure (orders, same-store sales, users, a segment margin) when it turns bad. Readers see what is there, not what is missing.
- **From:** F129 EV74 (text changes +31 but weak, t 1.7). Papers: Cohen, Malloy and Nguyen 2020; Chen, Matsumoto and Rajgopal 2011 (stopping guidance).
- **Rule:** Row labels and bold metrics that appeared in at least three of the last four releases and are absent now, not explained by a new segment layout (at most 30% of labels changed). Reaction better than -1 unit: short from the next auction, 3 sessions.
- **Variants and control:** main; close; an outlook paragraph that disappears; ranks 1001-2000. Control: labels newly added.
- **Expected:** 20-45 bp gross, 300-600 a year, cost 6. Refuted if added labels do the same.
- **Data:** have (2,600-2,700 firms a year), to build: F4.
- **Priority:** B. Attractive, and a language model could grade the missing line later (NE53).

#### NE17 · The balance sheet was in the release
- **Story:** Receivables and stock growing much faster than sales mark a borrowed quarter. The tables are in the release, but screens and data vendors have them only after the 10-Q, about five weeks later.
- **From:** New timing of an old idea (Sloan 1996).
- **Rule:** From the release tables: growth of receivables plus inventories less growth of sales, year on year, in the top tenth of the last 250 reporters. Gap up over 1 unit: short in the opening auction or at 09:45, out at the close.
- **Variants and control:** main; 5 sessions; cash flow far below profit instead; mirror for gaps down with shrinking stock. Control: the same signal from the previous quarter's 10-Q.
- **Expected:** 10-25 bp gross on the day, more over 5 sessions, 1 a day in season, cost 6. Refuted if last quarter's figures do as well.
- **Data:** have, to build: F4.
- **Priority:** B. Also gives a clean accounting surprise at the minute of release, useful in half of A2.

#### NE18 · Results with something attached
- **Story:** A board that adds a buyback, a dividend raise or a departure to the results release wants it to be read together. Good extras are discounted as decoration; bad ones are meant to be missed.
- **From:** F113 EV33 "buyback with results", written as a control, was the clearest variant: +41, t 4.1.
- **Rule:** 8-Ks with item 2.02 plus a payout story or 8.01 in the same filing: long in the next auction if the gap is above -1 unit. Item 2.02 plus 5.02, 2.05, 2.06, 4.01 or 4.02: short if the gap is below +1 unit. Out at the next close.
- **Variants and control:** main; 3 sessions; good extras only; bad extras only. Control: results alone with the same gap.
- **Expected:** 25-45 bp gross, about 700 a year, cost 6. Honest note: the good side comes from a control seen in the table; only the bad side was written blind.
- **Data:** have.
- **Priority:** B. Quick; the bad side is the new part.

### A4. Silence, rarity and the hour of filing

#### NE19 · The filing this firm never makes
- **Story:** A thousand kinds of routine paper teach readers to ignore EDGAR. The useful measure is how unlikely this form or item is for this firm, at this time of its year. Automatic readers score words; few score surprise in the paper itself.
- **From:** F130 EV81: silent 8-Ks +43 (t 2.1), those with a story +1. F131 EV84: an auditor change moved the price by the filing alone (+89 short, t 2.6), F131 EV102: a firm's first late notice +148 (t 2.3). All three are cases of "never seen here before". Against it: an unusual hour or a late date alone gave nothing (F133 EV70, EV91), so the score counts the type of paper, not its timing.
- **Rule:** For every filing, minus the log of the chance of that form and item given the firm's last 5 years, its industry and the day of its fiscal year, from filings before it. Top 2% of scores among in-session filings, no story within 30 minutes: go with the first 30 minutes' residual if over 1 unit; out at the next close.
- **Variants and control:** main; overnight filings, from the auction, with the pre-market move; bad types (4.x, 3.01, NT, 5.02 of finance staff) short whatever the reaction; score only, no move needed, sign by the item's own 2012-2017 mean. Control: same reaction after the most ordinary filings.
- **Expected:** 25-45 bp gross, 2-3 a day, cost 11 in the session and 5 from the auction. Refuted if the drift does not rise with the score.
- **Data:** have (filing index from 2004, minute stamps), to build: F5.
- **Priority:** A. One measure replaces a dozen item-by-item rules, and gives them all a sample size.

#### NE20 · Filed when no market is open
- **Story:** From 20:00 to 22:00 EDGAR still accepts filings but nothing trades until 04:00. About 540 8-Ks a year without results arrive then (all our companies, members or not). Whoever files at that hour is late, rushed or hoping, and the opening auction is the first real price.
- **From:** F133 EV93: filings after 17:30 went on by +25 (t 2.4), those from 16:00 to 17:30 by +4. The hour carries information.
- **Rule:** 8-Ks, NT forms and 13Ds accepted 20:00-22:00. Sign from the item type (fixed in 2012-2017) or, if any, the pre-market move by 09:25. In at the opening auction, out at the close.
- **Variants and control:** main; sign by pre-market move only; Fridays and eves of holidays; next close. Control: the same items accepted 16:00-17:00.
- **Expected:** 25-50 bp gross, 2-3 a day, cost 5. Refuted if the control matches it.
- **Data:** have.
- **Priority:** A. Ready to run today.

#### NE21 · Paper filed in the crush
- **Story:** Between 16:00 and 17:15 on the deadline days of a quarter hundreds of filings arrive within minutes. A silent 8-K on such an evening has fewer readers than on a quiet one.
- **From:** F130 EV81 (silence), paper: deHaan, Shevlin and Thornock 2015 (busy times hide bad news).
- **Rule:** Silent non-results 8-Ks accepted 16:00-17:30 in the top fifth of filings per 10 minutes. Pre-market move by 09:25 over 0.5 unit: with it in the auction, next close.
- **Variants and control:** main; bad item types short whatever the move; ranks 1001-2000; 3 sessions. Control: quietest fifth of evenings.
- **Expected:** 15-35 bp gross, 1-2 a day, cost 6. Refuted if quiet evenings drift as much.
- **Data:** have.
- **Priority:** B. A mask on silence with a reason written beforehand.

#### NE22 · Quiet filing, loud for the neighbour
- **Story:** If the market is slow on the filer itself, it is slower on firms tied to it. Nobody sends an alert to the peers' holders.
- **From:** F63 LL57: news on one of a pair, the other follows (+7.7, t 3.5; +21 in the small half). F130 EV81.
- **Rule:** Silent 8-K with a residual over 2 units in 30 minutes. Its two closest text peers, its listed customers or suppliers and its pair partner that moved less than a third of the usual link: follow, next close.
- **Variants and control:** main; ranks 1001-2000; only customers and suppliers; overnight filings from the auction. Control: the same after an 8-K with a story.
- **Expected:** 10-20 bp gross, 2-4 a day, cost 10 (5 from the auction). Refuted if stories spread as slowly.
- **Data:** have.
- **Priority:** B. Natural product of two results; each leg thin.

#### NE23 · Housekeeping before a share sale
- **Story:** To sell shares from a shelf the accounts in it must be current. Firms file recast or pro forma accounts, consents and legal opinions in an 8-K that says it is incorporated by reference in the registration statement. That paper has no other purpose. The sale follows in days or weeks.
- **From:** F135 EV96: shelf plus cash burn plus a run-up, short 15 sessions +507 (75 trades, t 2.3).
- **Rule:** 8-Ks with items 8.01 or 9.01 only (about 200 a year carry 9.01 alone) whose text refers to a registration statement and carries accounts, a consent or an opinion, with no offering priced within 3 sessions. Firm burns cash by its last filed accounts. Short at the next auction, 10 sessions or until a deal is priced.
- **Variants and control:** main; any cash flow; after a 20% run in 60 sessions; exit after 5 sessions. Control: same form at firms with rising cash.
- **Expected:** 60-150 bp gross over 10 sessions, 100-200 a year, cost 15 with borrow. Refuted if deals follow no more often than at matched firms (testable without returns).
- **Data:** have for about 1,900 firms (8-K text on disk), to parse.
- **Priority:** B. Step one, does a sale follow, costs nothing to check.

#### NE24 · The registry has it, the press release never came
- **Story:** Sponsors announce good trials and quietly post poor ones when the law forces them, about a year later. The registry posting is public and dated.
- **From:** New here. About 1,600 result postings a year map to our names, dates exact to the day.
- **Rule:** Phase 2 or 3 results posted, sponsor in ranks 501-2000, no story naming the trial's drug in the 400 days before. Short at the next session's auction, 5 sessions.
- **Variants and control:** main; 10 sessions; Phase 3 only; sponsors with fewer than 5 active trials. Control: postings after a press release.
- **Expected:** 40-100 bp gross, 40-80 a year after the filters, cost 20. Refuted by the control.
- **Data:** have (registration tables; the drug's name must be matched to stories; use only first posting dates).
- **Priority:** B. Uses an odd source for exactly what it is good at.

#### NE25 · Cleared, and nobody said so
- **Story:** Device clearances appear in a weekly public list. For a small maker a first clearance in a new product class is a new business, and small makers sometimes do not announce it for days.
- **From:** New.
- **Rule:** 510(k) or original PMA for a firm of ranks 751-2000 in a product code it never had, no story by the next session. Long in the auction, 5 sessions.
- **Variants and control:** main; 10 sessions; PMA only. Control: clearances in a code the firm already holds.
- **Expected:** 20-40 bp gross, about 50 a year, cost 20. Refuted by the control.
- **Data:** have. The posting day must be verified: the decision date is earlier than the public list.
- **Priority:** C. Small sample and a date that needs care.

#### NE26 · The new ten-percent owner's first form
- **Story:** Someone who passes 10% must file a Form 3 within ten days. It arrives in the insiders' pile, where screens look for purchases, and may come before or without a 13D story.
- **From:** F136 EV99: new 13Ds +43 to the same close, 10 of 10 years.
- **Rule:** Form 3 by a 10% owner that is a fund or company, not from an offering, spin-off or merger (no 424B, Form 10 or S-4 in 60 days), no stake story in 10 days. Long at acceptance +1 if in session, else in the auction; 5 sessions.
- **Variants and control:** main; same close; owner with earlier 13Ds elsewhere; ranks 1001-2000. Control: Form 3s by new directors.
- **Expected:** 40-90 bp gross, 100-200 a year after filters (about 780 Form 3s a year name a 10% owner), cost 15. Refuted by the control.
- **Data:** have.
- **Priority:** B. A neglected form next to a proven one.

#### NE27 · One new sentence in a 13D amendment
- **Story:** Item 4 states what the holder intends. Amendments repeat a page and change a line: "discussions with the board", "may nominate", "sale of the company". The cover page looks like any other amendment.
- **From:** F136 EV99 and EV100. We hold the text of Item 4 for 97% of 13D/As, about 1,270 a year.
- **Rule:** Item 4 compared with the same holder's previous one. Sentences added that contain engagement, nomination, sale or offer words, none of them present before. Long at acceptance +1 or in the auction, 5 sessions.
- **Variants and control:** main; same or next close; words removed (short); filers with a record. Control: amendments that only change the percentage.
- **Expected:** 30-70 bp gross, 150-250 a year, cost 15. Refuted if any amendment does the same.
- **Data:** have.
- **Priority:** B. NE54 is the graded version.

### A5. Supply that can be seen coming

#### NE28 · The fund hands out its shares
- **Story:** Venture and buyout funds do not always sell: they distribute shares to their partners, who sell within days, each for his own reasons. The Form 4 calls it "other" (code J), at price zero, so every insider-sales screen drops it.
- **From:** New here. Paper: Gompers and Lerner 1998 (prices fall around and after distributions).
- **Rule:** Form 4 code J whose footnote says pro rata or in-kind distribution to partners: 720-1,170 filings a year, 270-600 of them over 500,000 shares. Shares over half a normal day's volume. Short at acceptance +1 in session, else in the next auction; 5 sessions.
- **Variants and control:** main; next close; over two days' volume; after a 30% rise in 6 months. Control: code J transfers between related accounts with no distribution.
- **Expected:** 40-90 bp gross, about 200 a year after grouping joint filers, cost 8 plus borrow. Strongest in ranks 501-2000. Refuted if volume does not rise in the days after (testable without returns).
- **Data:** have (raw footnote files 2006-2025), to build: F6.
- **Priority:** A. Real, dated, forced supply in a form everyone filters out.

#### NE29 · Payday for employees
- **Story:** On vesting days thousands of employees receive shares and the plan's broker sells a third or more of them at once for tax. Insiders on the same schedule reveal the dates, which repeat each quarter or year.
- **From:** New. "Sell to cover" footnotes on sales rose from 1,400 filings in 2012 to 4,850 in 2021.
- **Rule:** Predicted vesting day: the same day a year and a quarter earlier had at least three insiders with code F or a sell-to-cover sale. Stock-based pay over 3% of market value a year. Short from the opening auction of the day (or the next session, when sales settle) to the close.
- **Variants and control:** main; the day after; hold two sessions; sell-to-cover firms only (firms that withhold shares do not sell). Control: withholding firms on their vesting days. This control isolates the selling.
- **Expected:** 10-25 bp gross, 3-8 a day, cost 4. Refuted if the volume is no higher on predicted days (check first, no returns needed).
- **Data:** have, to build: F6 and pay data from the accounts.
- **Priority:** B. A predictable daily flow with an ideal control; the size of the push is the doubt.

#### NE30 · The morning the private buyers may sell
- **Story:** Buyers of a private placement cannot sell until the SEC declares the resale registration effective. The notice is posted before the open with a fixed form type. Hedged buyers bought below the market and leave on the first possible day.
- **From:** F135 EV96: "notice of effectiveness only" +430 over 15 sessions, but 44 trades, and it mixed all shelves. The private-placement link is new.
- **Rule:** EFFECT notice, S-3 or S-1 filed after an 8-K item 3.02 of the last 180 days (about 1,380 such notices in ten years over all our companies). Shares registered over 5 normal days' volume where parsed. Short in the opening auction of the notice day, 5 sessions.
- **Variants and control:** main; to the close; stock above the placement price; 15 sessions. Control: EFFECT of a plain shelf without a placement.
- **Expected:** 80-200 bp gross over 5 sessions, 40-80 a year in our universe, cost 15 with borrow. Refuted if the control falls as much.
- **Data:** have. To verify first: the notice is stamped shortly before the open, but the SEC may have told the firm the afternoon before, so part of the selling could precede the public notice.
- **Priority:** A. Known hour, known sellers, known shares.

#### NE31 · A selling plan signed last month
- **Story:** A plan to sell protects an insider who signed it before knowing. When the first large sale comes within weeks of signing, the protection looks bought. The date is in a footnote.
- **From:** F139 EV117: sales outside plans short +14 (t 3.6), under plans nothing. Paper: Larcker, Lynch, Quinn, Tayan and Taylor 2021 (short gaps foretell falls).
- **Rule:** Sale whose footnote gives an adoption date under 45 days before the first sale of that plan, value over $500,000. Short in the next auction, 5 sessions.
- **Variants and control:** main; next close; 10 sessions; top two officers only. Control: first sales of plans older than 180 days.
- **Expected:** 20-50 bp gross, 100-200 a year, cost 8. Refuted if old plans do the same.
- **Data:** have (about 8,000-15,000 sale filings a year give a plan date), to build: F6; the date parser exists.
- **Priority:** B. Puts an existing parser to intraday use.

#### NE32 · The insider's hidden limit order
- **Story:** Many plans sell only above a price. After a few filings the floor shows: sales every week above it, none below. When the stock climbs back over it, a seller waits there.
- **From:** New.
- **Rule:** Floor: lowest price of a plan's sales in the last 12 months, with at least 10 sessions traded below it and no sale. First crossing in 20 sessions, plan size over 2% of daily volume: short after 15 minutes above, to the close.
- **Variants and control:** main; next close; two insiders with nearby floors. Control: the same distance above a random level.
- **Expected:** 5-15 bp gross, 1 a day, cost 6. Refuted by the control.
- **Data:** have, to build.
- **Priority:** C. Elegant, but insiders are a small share of volume.

#### NE33 · Generous at the top
- **Story:** A gift of shares gives a tax deduction at that day's price, and until 2023 gifts could be reported long after. Large gifts tend to be dated near peaks. The form lands months later or within days, and screens drop code G.
- **From:** New. Paper: Avci, Schipani, Seyhun and Verstein 2021.
- **Rule:** Gifts by officers, directors or 10% owners worth over $1m, reported within 10 days of their date, no family trust named in the footnote. Short in the next auction, 10 sessions.
- **Variants and control:** main; 5 sessions; top two officers; after a 20% rise. Control: transfers to the giver's own trusts.
- **Expected:** 20-50 bp gross, about 200-300 a year of some 3,300 filings, cost 7. Refuted by the control.
- **Data:** have, to build: F6 for the recipient.
- **Priority:** B. Slow signal; the auction entry makes it cheap.

#### NE34 · The last block of the old owner
- **Story:** While a sponsor holds 20% every rise is capped by the next secondary. The deal that takes it to zero removes the seller for good. News treats both deals alike.
- **From:** F134: holder sales did about nothing overall (-5): I expect that number to be a mix of falls (more to come) and rises (finished).
- **Rule:** Secondary by holders (424B7 or named in the cover), or a Form 4 or 13D/A, after which the holder that once had over 10% is under 2% or files its exit. Long in the first auction after the deal is priced, 10 sessions.
- **Variants and control:** main; 5 sessions; stake over 15% within the last 12 months. Control: secondaries that leave over 10% (short).
- **Expected:** 40-100 bp gross, 40-80 a year each side, cost 7. Refuted if finished and unfinished sellers look the same.
- **Data:** have (holdings after each trade, 13D/A percentages), to join.
- **Priority:** B. Splits a dead average with a reason stated first.

#### NE35 · The company takes part of the block
- **Story:** In some secondaries the company buys shares from the selling holder at the deal price. It shrinks the supply and shows a view, but the headline says "offering".
- **From:** New.
- **Rule:** Offering or 8-K text with both a selling holder and a concurrent repurchase. Long in the first auction, 5 sessions, against NE57's basket.
- **Variants and control:** main; next close; repurchase over a fifth of the deal. Control: secondaries without one.
- **Expected:** 30-70 bp gross, 20-40 a year, cost 7.
- **Data:** have for part (deal covers and 8-K text), to parse.
- **Priority:** C. Mostly useful as an exclusion for the short.

#### NE36 · The offering that was withdrawn
- **Story:** If a sale of shares depresses the price before and after, calling it off should lift it. The first reaction is mixed because withdrawal also sounds like weakness.
- **From:** Mirror of F134 EV31 (deals fall further, 0 of 10 years up).
- **Rule:** Story or RW form saying an offering is withdrawn or postponed. Long at +1 minute or in the auction, 3 sessions.
- **Variants and control:** main; next close; stock still below its price before the deal. Control: withdrawals of old unused registrations.
- **Expected:** 50-150 bp gross, about 15-25 a year, cost 15.
- **Data:** have.
- **Priority:** C. Too few to prove alone; keep it as a term in NE37.

### A6. Several events on one name

#### NE37 · One score for everything that happened
- **Story:** Each public event moves a name a little for days, too little to pay for its own spread. Together they overlap on the same names, partly cancel, and can be held in one book traded once a day in the auctions. Most users of these data look at one kind of event at a time.
- **From:** F184 EV157: one event alone +12 over 5 sessions, two that agree +25 (t 3.3), +33 over 10. Ninety such edges from round 3 are clear and below cost.
- **Rule:** About 40 event kinds with sign and strength fixed as the shrunken mean residual of 2012-2017 (kinds with |t| under 1 get zero). Score: sum over the last 10 sessions with a half-life of 3, less the industry's mean. At 15:40 long the top 2%, short the bottom 2%, in the closing auction; each name held until the score leaves the top 10%.
- **Variants and control:** main; opening auction with events to 09:20; only names with two or more live events; equal weights (no strengths). Control: event dates shuffled within a name and year.
- **Expected:** 15-25 bp gross per name and trade over about 4 sessions, 40-80 names a day, cost 3-4 plus borrow. Refuted if two live events do no better than one, or if one kind carries it all.
- **Data:** have (events tables with minutes), to build: the ledger, a few hours.
- **Priority:** A. The most scalable idea here: breadth, auctions only, and it collects what is otherwise thrown away. The checked trades of round 3 must be left out of the weights or shown separately.

#### NE38 · Buying after the bad news
- **Story:** After an offering, a lawsuit, a departure, a late filing or a short report, outsiders guess and insiders know. A purchase by a person in the days after is an answer to that particular event, not a view on value.
- **From:** F138: every in-session purchase +23 in 60 minutes (checked list, so not re-used as such). F184: company against news +14.
- **Rule:** Open-market purchase over $25,000 filed 1-14 days after a bad event on the same firm (counts over all our companies in ten years: offering 1,779, lawsuit 509, missing release 677, departure 215, late notice 135, short report 65). Long at acceptance +1 or in the auction, 5 sessions.
- **Variants and control:** main; next close; offering cases excluded; buyers other than the finance chief excluded. Control: purchases with no event in 60 days, same size and rank.
- **Expected:** 50-120 bp gross, 150-250 a year in the universe, cost 15. Refuted if the control earns as much, in which case it is the old insider trade.
- **Data:** have.
- **Priority:** A. The control tells at once whether combination adds anything.

#### NE39 · The second red flag
- **Story:** One odd filing has an innocent reading. The second within six months rarely has, and each belongs to a different reader: auditors, lawyers, creditors, HR.
- **From:** F131: auditor change +89 (t 2.6), first late notice +148 (t 2.3), both short; restatements nothing, probably because they are read.
- **Rule:** Flags: 4.01, 4.02, NT, 10-K/A or 10-Q/A with accounts, finance chief or audit committee member leaving, 3.01, 2.04, material weakness in a release. The second different flag within 180 days: short in the next auction, 10 sessions.
- **Variants and control:** main; first flag only; 5 sessions; ranks 1001-2000. Control: two harmless rare items (5.03, 5.05).
- **Expected:** 80-200 bp gross over 10 sessions, 60-120 a year, cost 20 with borrow. Refuted if the second flag adds nothing to the first.
- **Data:** have.
- **Priority:** B. Pooling fixes the samples of 150-450 that made each alone weak.

#### NE40 · They buy with one hand and sell with the other
- **Story:** A buyback lifts the price on the day; if officers sell in the following weeks they are the counterparty of their own firm's announcement.
- **From:** F184 "insider sales after a buyback" short +21 (t 1.4, 521 trades). Paper: Edmans, Fang and Huang 2022 (sales around buybacks).
- **Rule:** Buyback story, then a discretionary sale over $250,000 by an officer within 14 days (about 900 such sales over ten years). Short in the next auction, 10 sessions.
- **Variants and control:** main; 5 sessions; two sellers; buyback without a set size. Control: sales with no buyback in 90 days.
- **Expected:** 15-35 bp gross, 60-90 a year, cost 7.
- **Data:** have.
- **Priority:** B. A term of NE37; alone it is small.

#### NE41 · Good news with an open shelf
- **Story:** A cash-burning firm with an effective shelf that publishes good news has every reason to sell shares that week, and does so in the evening. Holders of the pop provide the exit.
- **From:** F135 EV96 (+507 with a run-up); F134 EV31 (deals then keep falling). Fading good drug news as such failed (F112 EV30, -100), so the condition must do the work.
- **Rule:** Up over 10% with a story; effective shelf not used in 90 days; under 4 quarters of cash at the current burn, no deal in 6 months. Decided at 15:40: short in the closing auction, cover after the deal is priced or after 5 sessions.
- **Variants and control:** main; second day's close as entry; drug firms only; ranks 1001-2000. Control: same pop without a shelf or with 8 quarters of cash.
- **Expected:** 60-150 bp gross on average with large losers, 80-150 a year, cost 20 with borrow. First check without returns: do these firms raise money within 5 sessions more often than the control?
- **Data:** have.
- **Priority:** B. The risk is a real breakthrough; size small.

### A7. Evenings, pre-markets and the open

#### NE42 · It held all night
- **Story:** Evening prices are thin, so everyone expects them to snap back. Those that come back do so by morning. What still stands at 09:25 was tested by every trader who thought it wrong, and the opening crowd still discounts it.
- **From:** F118 EV60: following evening moves that kept half their size to 09:25 made +36 to 10:00 (t 5.9), while F121 EV59's first reaction, with no such condition and held to the close, made -2. The difference suggests persistence is the signal, not the evening. EV60 is on the checked list and covers results only.
- **Rule:** Evening events that are not results: 8-Ks, drug news, outlook changes, ratings, deals, contracts, with a move over 2 units within 30 minutes. At 09:25 at least half remains: with it in the opening auction, out at 10:00.
- **Variants and control:** main; to the close; at least 90% remains; volume by 09:25 over 3 times normal. Control: events whose move has shrunk below half, same trade direction.
- **Expected:** 25-45 bp gross, 2-4 a day, cost 10 (one leg in the first half hour; 5 to the close). Refuted if moves that faded overnight continue equally.
- **Data:** have.
- **Priority:** A. The cleanest reading of the largest surprise of round 3.

#### NE43 · Evening says up, morning says down
- **Story:** The evening is traded by people reading the news, 07:00-09:00 mostly by people reading the evening's price. When the second undoes part of the first on small volume, it is profit taking by early buyers.
- **From:** Extension of NE42; TS36 (evening against pre-market part) was never tested. F18's no-news evening moves gave nothing either way, so the event is required.
- **Rule:** Evening event move over 2 units by 20:00; between 07:00 and 09:25 the price gives back 25-75% on under half of the evening's dollar volume. In the evening's direction in the auction, out at the close.
- **Variants and control:** main; to 10:30; pre-market volume above the evening's, traded with the morning instead; falls only. Control: same retrace with no event.
- **Expected:** 15-30 bp gross, 1-2 a day, cost 5. Refuted if volume does not separate the two cases.
- **Data:** have. Pre-market volume is thin before 2020; count by year.
- **Priority:** B.

#### NE44 · The auction prints away from the morning
- **Story:** On event days a well traded pre-market price exists. The opening auction adds orders placed the night before by people who have not seen it. When the print lands far from the last 15 minutes' average, the next minutes bring it back.
- **From:** F2 LL58 (+54, no-news gaps judged against the sector) and F5 TS27, both checked. New reference: the name's own informed price, on event names, which those trades avoid.
- **Rule:** Event since the last close, pre-market volume from 09:10 to 09:29 over 0.5% of a normal day. Auction print more than 0.5 normal opening moves from that window's average: towards the average at 09:31, out at 09:50.
- **Variants and control:** main; out at 10:15; limit-on-open orders at that distance instead; ranks 1-500 only. Control: the same distance with pre-market volume below 0.05%.
- **Expected:** 15-30 bp gross, 3-6 a day, cost 13 taking, 5 with limit-on-open. Refuted if thin and busy mornings revert alike.
- **Data:** have.
- **Priority:** B. The limit-on-open variant is the one that could pay.

#### NE45 · News under the closing bell
- **Story:** A story between 15:45 and 16:00 meets the largest order flow of the day, whose size has nothing to do with it. Its effect is hidden in the close and appears in the evening or the next morning.
- **From:** F104 EV156: a news day's move carries on overnight (+2.3, t 3.9). F15 LL59 news residual +4.7 to the next open.
- **Rule:** First story or in-session filing at 15:40-15:58. The move from the auction price to 16:30, or to 09:25, is under 0.5 unit while the last 15 minutes' volume was over 1.5 times normal. Direction: sign of numbers or item type. Opening auction to close.
- **Variants and control:** main; direction from the first 3 minutes after the story; index and expiry days only (more noise). Control: the same stories at 14:00-14:15.
- **Expected:** 15-30 bp gross, 1 a day, cost 5. Refuted by the control.
- **Data:** have. About 2% of stories fall in this window.
- **Priority:** B.

#### NE46 · Someone else's evening, without results
- **Story:** Peers of evening reporters were round 3's largest effect. Results season is when peers are watched; on an ordinary evening a deal, a drug decision or a warning reaches them even more slowly.
- **From:** F67 LL21 and LL25 (checked, results only). The mechanism is carried to other events.
- **Rule:** Evening or pre-open non-results event with a move over 3 units and 2%. Three closest text peers and shared-broker peers whose pre-market move is under a quarter of the implied one: with it in the opening auction, out at 10:30.
- **Variants and control:** main; to the close; warnings only; sign from the pair's own history (rival or partner). Control: LL25's trade on firms sharing only the sector.
- **Expected:** 15-30 bp gross, 3-5 a day, cost 9 (5 to the close). Refuted if it works only for warnings, which are results in disguise.
- **Data:** have.
- **Priority:** B, near A. A strong parent; rivals and partners may cancel.

### A8. Dates, subjects and sizes

#### NE47 · Own the wait, not the verdict
- **Story:** Small drug firms rise into a known decision date as holders of hope arrive and shorts step aside. The verdict itself is a coin toss with a fat left tail. Leave the evening before.
- **From:** New here. F112: nothing could be earned after decisions made in the session.
- **Rule:** Decision date stated in a story (about 60-200 such stories a year), firm in ranks 751-2000. Long at the close 10 sessions before, out at the close the session before.
- **Variants and control:** main; 5 sessions before; no advisory committee pending; hedged with the biotech ETF. Control: random dates of the same firms.
- **Expected:** 30-80 bp gross, 30-60 a year, cost 15. Known in the literature, may be smaller now. Refuted by the control.
- **Data:** have (bodies), to parse. Never use a date learned after entry.
- **Priority:** B. A calendar trade that spreads into NE37.

#### NE48 · Who the story is about
- **Story:** Our story lists name all tickers in alphabetical order, so round 3 treated subject and bystander alike. The firm named in the headline is the subject. Bystanders dragged along by tag-reading programs come back; true partners mentioned in the text that have not moved catch up.
- **From:** F70 and news links in round 3 were diluted by this.
- **Rule:** Stories with 2-4 tickers. Subject: its name or ticker is in the headline; others are bystanders. Bystander moves over 1 unit within 10 minutes and is not a peer, customer or supplier: against it for 60 minutes. Bystander is a link, moved under a third of its usual share: with the subject to the close.
- **Variants and control:** the two trades; ranks 1001-2000 for each. Control: roles swapped.
- **Expected:** 10-20 bp gross, 3-6 a day, cost 10. Refuted if swapped roles do as well.
- **Data:** have, to build: F8 (company names against headlines, an hour's work).
- **Priority:** B. The flag also repairs other news trades.

#### NE49 · Dollars in the story, over the firm's size
- **Story:** "Wins a $40 million order" means little until divided by sales. Small investors react to the word, programs to the tone; the ratio needs a second source.
- **From:** F117 EV40 is a warning: large contracts did nothing, small ones +17. My reading: large ones are priced at once. So the trade is ratio without reaction.
- **Rule:** Stories (at most three tickers) on contracts, settlements, asset sales, buybacks and outlooks with a dollar amount (10,000-38,000 stories a year have one). Ratio to the last year's sales over 5%, 15-minute residual under 0.5 unit in the story's plain direction. With the direction, next close.
- **Variants and control:** main; ratio to market value; ranks 1001-2000; ratio under 0.5% with a pop over 1.5 units, faded. Control: ratio over 5% with a reaction over 1.5 units.
- **Expected:** 15-35 bp gross, 1-3 a day, cost 11. Refuted if reaction and ratio do not interact.
- **Data:** have, to build: F9.
- **Priority:** B.

### A9. What a language model would add (to run when reading is bought)

Every one of these names the plain rule it must beat. The model sees one text with names and dates removed, never prices, and answers fixed questions once.

#### NE50 · Does this story explain that move?
- **Story:** "Moves with news go on, moves without news come back" is round 3's main rule, but a story is not a reason. Half the stories next to a move are lists, recaps and previews. A reader can say how large a move this text deserves.
- **From:** F34, F2, F15: news and no-news splits, each a few bp because the split is dirty.
- **Rule:** For moves over 2 units with a story within 30 minutes: the model gives the direction and the size it would expect (0-4). Unexplained part = move in units less expected size. Bottom fifth (too large): against at the next 5-minute mark, close. Top fifth (too small): with it, next close.
- **Variants and control:** main; residual at 15:40 traded in the closing auction to the next open; gaps at the open. Plain rival: channel and length of the story, own-story flag. Control: the model's answer for another story of the same firm.
- **Expected:** 15-30 bp gross at the ends, 5-10 a day, cost 8 (3 for the overnight version). Refuted if the plain rival splits as well.
- **Data:** to buy: reading 60,000 stories of about 600 words, some 50-60 million tokens.
- **Priority:** A among the reading ideas: it sharpens four families at once.

#### NE51 · Why are they selling shares?
- **Story:** Money to pay a lender and money to buy a competitor carry the same form. The use of proceeds is one paragraph.
- **From:** F134 EV31: priced deals keep falling (-40 from 10:00, -82 over 5 sessions). F117 EV85: firms short of cash that took financing rose (short lost 42, t -2.0). The average hides two groups.
- **Rule:** Model grades need (0-4), stated use, and whether insiders or existing holders buy. NE57 only at need of 3-4 with no insider buying; long at 0-1.
- **Variants and control:** main; 5 sessions; long side only. Plain rival: cash over yearly burn, deal size over market value. Control: grade shuffled within size groups.
- **Expected:** 40-90 bp gross per side, 150-250 a year, cost 7.
- **Data:** covers and 8-Ks on disk; about 10 million tokens.
- **Priority:** B. Cheap reading on a real effect.

#### NE52 · Why did she really leave?
- **Story:** Item 5.02 is written by lawyers. No successor, effective at once, no thanks, no "other opportunities", a finance chief two weeks before the accounts: each is small, together they speak.
- **From:** F111 EV42 abrupt exits +73, planned exits +93 as control, EV83 all exits +5. The split by headline words does not sort them.
- **Rule:** Model answers eight yes/no questions. Score of 5 or more: short at acceptance +1 or in the auction, 3 sessions.
- **Variants and control:** main; same close; finance chief only. Plain rival: count of fixed phrases. Control: score of 0-1.
- **Expected:** 40-80 bp gross, 100-200 a year, cost 14.
- **Data:** 8-K text held for about 1,900 firms; 15 million tokens.
- **Priority:** B.

#### NE53 · What the release avoids
- **Story:** Given last quarter's release and this one, a careful reader lists what moved from the first paragraph to the last, which target is no longer named, which number got a new definition.
- **From:** Graded version of NE16.
- **Rule:** Model compares the pair and returns the number and weight of unfavourable changes. Top tenth with a gap over -0.5 unit: short in the opening auction, next close; bottom tenth long.
- **Variants and control:** main; 3 sessions; ranks 501-2000. Plain rival: NE16. Control: pairs from two different quarters in the past.
- **Expected:** 25-50 bp gross, 2-4 a day in season, cost 6.
- **Data:** text held; the largest job, some 300 million tokens; begin with 2015-2017.
- **Priority:** B. Best use of a strong reader, worst price.

#### NE54 · How angry is the letter?
- **Story:** Demands with numbers, a date and names of directors are fights that end in something. "May discuss with management" is a lawyer's sentence.
- **From:** NE27; F136 EV99 +43.
- **Rule:** Model grades the demand (0-4) and says if it is new. 3-4 and new: long at +1 or in the auction, 5 sessions.
- **Variants and control:** main; same close; letters attached. Plain rival: NE27. Control: grade 0 with the same filer.
- **Expected:** 40-90 bp gross, 60-120 a year, cost 15.
- **Data:** text held; 25 million tokens.
- **Priority:** B.

#### NE55 · Who else is in the filing?
- **Story:** Contracts, terminations and settlements name a second firm, often a listed one, in the body only. It may learn from the counterparty's filing that it lost a customer.
- **From:** Round 3 left EV154 and LL116 open for lack of reading. New: only silent filings and only events that cost the other side something.
- **Rule:** Model lists other firms and whether each gains or loses. Second firm listed, text names it, not tagged by any story in 60 minutes, moved under 0.5 unit: with the model's sign, next close.
- **Variants and control:** main; losses only; second firm in ranks 1001-2000. Plain rival: name matching with the sign of the item type. Control: firms named as competitors only in general terms.
- **Expected:** 20-40 bp gross, 100-300 a year, cost 8.
- **Data:** 8-K text held for about 1,900 filers; 40 million tokens.
- **Priority:** B.

#### NE56 · The odd footnote
- **Story:** Lender-forced sales, divorces, estates and shares sold to fund a company's own rescue are all "S" on the form.
- **From:** NE28, NE31: footnotes sort trades.
- **Rule:** Model sorts the reason of sales over $1m into forced, tax, planned, chosen, other. Chosen: short 5 sessions. Forced and finished: long 5 sessions.
- **Variants and control:** the two sides. Plain rival: key words. Control: tax.
- **Expected:** 20-60 bp gross, 200-400 a year, cost 8.
- **Data:** footnotes held; 5 million tokens, the cheapest of all.
- **Priority:** C. Key words may do most of it.

## Part B. Better trades from edges that are real but too small

#### NE57 · Share sales priced overnight: sell the opening, not buy it
- **Story:** Buyers of the deal got a discount and want out; the old belief that the stock rebounds supplies them with counterparties all day and all week.
- **From:** F134 EV31, written as a rebound: every variant lost. From 10:00 -40 (t -3.7, 0 of 10 years), 5 sessions -82, gap under -6% -75, under -10% -163. It is not on the checked list, so 2022-2023 can still judge it.
- **Rule:** Lever: the auction instead of the spread, and the deep gaps. Follow-on by the company priced after 16:00, gap under -3%: short in the opening auction, out at the close.
- **Variants and control:** main; 5 sessions; gap under -6%; from 10:00 to the closing auction (where t was highest). Control: secondaries by holders (-5 in round 3).
- **Expected:** 35-80 bp gross, 100-130 a year, cost 5-7 with borrow. Plain statement: the sign is taken from the table; only later years confirm it. Refuted if 2018-2021 alone is weak. Check borrow and the short-sale rule after -10%.
- **Data:** have.
- **Priority:** A. Large, one-sided in every year, auctions on both ends.

#### NE58 · Be the order that sweeps, not the one that is swept
- **Story:** Limits resting around the price in the first minutes after news were filled just before the price ran away. What they lost, a stop entry at the same place gains, less the spread.
- **From:** F118 EV160: resting limits lost 10 bp at 1.5 units (t -7.7), 26 at 3 units, 27 when the first minute was thin; 0 of 10 years positive. The median trade was near zero: the loss is in the tail, so winners must be left to run.
- **Rule:** Lever: fewer and stronger, with a long exit. First story or 8-K, 09:40-15:30. Within 10 minutes the price trades 3 units away from where it stood at +1 minute: enter that way in the next minute, out at the close. Thin first minute required.
- **Variants and control:** main; out after 30 minutes; ranks 501-1000 (limits lost 18 there); next close. Control: the same break with no event in the last 2 hours.
- **Expected:** 15-35 bp gross, 3-5 a day, cost 10-14 since spreads are wide after news. Refuted if the gain is smaller than the entry slippage; that needs NE78 or F7 to say.
- **Data:** have; the cost must come from real quotes on these minutes.
- **Priority:** A. The clearest anti-result of the news families, turned round.

#### NE59 · The news residual, sold to the morning
- **Story:** Stocks that moved on news in the session move a little further overnight as evening readers arrive.
- **From:** F15 LL59 +4.7 (t 5.6, 128,234 trades), EV8 +4.3, F104 EV156 +2.3; cost 2.8 with two auctions. Clear and just above cost.
- **Rule:** Lever: fewer and stronger, second signal. At 15:40 the day's residual over 1.5 units and a real event behind it: first story, silent filing, rating, purchase, outlook. Lists, recaps and repeats do not count. Closing auction to opening auction.
- **Variants and control:** main; event after 13:00 only (less time to digest); ranks 1001-2000; two events. Control: same residual with only lists or recaps.
- **Expected:** 8-14 bp gross, 20-40 a day, cost 3. Refuted if recaps carry as much.
- **Data:** have.
- **Priority:** A. Broad, cheap, all in auctions. A reason existed beforehand: only new facts have readers left.

#### NE60 · One peer score a morning
- **Story:** Each family looked at one link at a time. A name with three linked firms reporting well has more reason to rise than one with a single peer.
- **From:** F67 LL23 +7.5 (t 8.8) at 13 cost; F70 EV150 +6.4 (t 5.6) at 14; F146 LL33 +8.2 (t 4.4); F63 LL57 +7.7: all clear, all below cost because they enter at 09:45 through the spread.
- **Rule:** Lever: netting and the auction. For each name without its own event: sum over linked firms with events since the last close of link strength times standardised pre-market move by 09:25, less what the name itself has moved. Text, customer, supplier, broker, co-mention links; weights fixed on 2012-2017. Top and bottom 1.5% in the opening auction, out at the close.
- **Variants and control:** main; to 10:30; names with three or more signals; second entry in the closing auction for afternoon events. Control: links redrawn at random within the sector.
- **Expected:** 12-22 bp gross, 15-40 a day in season, cost 5. Refuted if random sector links do as well.
- **Data:** have.
- **Priority:** A. LL21 and LL25 are inside this family and already checked, so report the score also without evening results.

#### NE61 · Quiet 8-Ks, bought in the closing auction
- **Story:** A filing nobody wrote about is still unread in the evening. There is no hurry to pay the spread at the minute.
- **From:** F130 EV81: +17 to the close, +43 to the next close at 10.9 cost: most of the gain comes after the first close.
- **Rule:** Lever: the auction. In-session 8-K, no story by 15:40, residual since the filing over 1.5 units: with it in the closing auction, next close.
- **Variants and control:** main; 3 sessions; all day's residual instead of since the filing; NE19's score over the median. Control: 8-Ks with a story.
- **Expected:** 25-40 bp gross, 200-300 a year, cost 3-6. Refuted if the gain was made between the filing and the first close.
- **Data:** have.
- **Priority:** B. Simple; the sample is small (244 in round 3), the wider threshold doubles it.

#### NE62 · Results found only in the 10-Q
- **Story:** See NE7: no release, no call, no story.
- **From:** F129 EV75: +88 over 3 sessions (t 2.4, 9 of 10 years) at 20 cost.
- **Rule:** Lever: the auction and one more signal. Same trigger; enter in the next auction instead of the minute; require that the filing is silent and the first reaction is under 1 unit.
- **Variants and control:** main; 10 sessions; ranks 1001-2000; surprise measured by operating cash instead of profit. Control: same surprise, reaction over 2 units.
- **Expected:** 60-100 bp gross, 30-50 a year, cost 8. Refuted if waiting for the auction loses the move.
- **Data:** have.
- **Priority:** B.

#### NE63 · 13D: the day, not the week
- **Story:** Arbitrageurs buy a new activist stake for the day; what comes after depends on the holder.
- **From:** F136 EV99: same close +43 (t 3.7, 10 of 10 years), 5 sessions only +20; experienced filers +49 over 5; ranks 1001-2000 +78 on the day, top 500 -18.
- **Rule:** Lever: subset. New 13D in ranks 501-2000 by a fund with at least two earlier 13Ds, percentage bought in the last 60 days over 3. At acceptance +1, out at the close.
- **Variants and control:** main; next close; overnight filings from the auction; a story absent at entry. Control: first-time filers and company insiders.
- **Expected:** 45-90 bp gross, 60-100 a year, cost 12. Honest note: the size cut was seen in the table; the filer's record is the condition with a reason.
- **Data:** have.
- **Priority:** B.

#### NE64 · Every rumour spike, not only the unsourced
- **Story:** Most takeover talk ends without a deal, whoever printed it. Buyers of the spike hold an option that expires in days.
- **From:** F109 EV36: chatter up 3% short +126 over 3 sessions (87 trades), outlets written as longs lost 185 (59 trades). Both say short.
- **Rule:** Lever: pooling and the auction. Any takeover story without a named deal; up over 2% by 15:40 since it: short in the closing auction, 3 sessions, stop on a deal announcement at the next print.
- **Variants and control:** main; from +30 minutes; second rumour within a year; call it off if the firm confirms. Control: spikes of the same size on contract news.
- **Expected:** 80-150 bp gross, 25-40 a year, cost 9 with borrow; real deals are the fat tail. Outlet side taken from the table.
- **Data:** have. Rumour stories fell after 2019: expect fewer.
- **Priority:** B.

#### NE65 · The day's broker signals in one book
- **Story:** Who said it, how rarely he says it, how far the target moved and whether others agree are separate small truths.
- **From:** F144: sells from brokers that rarely say it +55 over 5 sessions (t 2.1), any sell +16 the same day (t 3.5); F145 target change less own return +16 over 3 sessions (t 2.4); brokers whose calls stick +27 in the session (t 2.4). EV122, EV129 and EV130 are checked: leave them out or show both.
- **Rule:** Lever: netting, once a day, auction. Score per name from actions up to 09:20: broker's past impact times surprise in rating or target, rarity of the call, agreement. Weights from 2012-2017. Opening auction, next close.
- **Variants and control:** main; close; ranks 1001-2000; reiterations with a target change over 15% only. Control: broker identities shuffled.
- **Expected:** 10-20 bp gross, 10-20 a day, cost 5. Refuted if broker identity does not matter.
- **Data:** have.
- **Priority:** B.

#### NE66 · Results in the middle of the day
- **Story:** Few firms report while the market is open, so few desks are ready.
- **From:** F123 EV62: next close +50 (t 3.0) at 14 cost; +33 in ranks 1-1000 at 9.
- **Rule:** Lever: longer hold, exit in an auction, second signal. Enter only if the headline's EPS and sales point the same way as the 2-unit burst; hold to the next close.
- **Variants and control:** main; enter in the closing auction instead; before the call starts; 3 sessions. Control: burst against the numbers.
- **Expected:** 35-60 bp gross, 60-90 a year, cost 6-10.
- **Data:** have, to build: F2.
- **Priority:** B.

#### NE67 · The no-news mover is not finished at the close
- **Story:** Inside the day a move without news comes back. Held at the close it goes on until the next morning: orders too large for one day are resumed at the next open, and some of the news arrives in the evening.
- **From:** F15 TS90: fading a 2.5-unit no-news mover for the night lost 3.1 to the open, 8.9 to 10:00 (t -4.4, 0 of 10 years), 7.1 to the next close. F99 FL63's control: weak names without a buyback, bought at the close, lost 9.7 to 10:30 (t -3.6, 0 of 10). Two families, one direction.
- **Rule:** Lever: two auctions and fewer, stronger trades. Residual since the open over 3 units at 15:40, no story, no filing, not an ex-date, volume over 1.5 times normal (a large order leaves volume): with the move in the closing auction, out in the next closing auction.
- **Variants and control:** main; out at 10:00; second half of the move after 14:00; ranks 1001-2000. Control: same move on volume below normal.
- **Expected:** 10-18 bp gross, 10-25 a day, cost 3-4 plus borrow. Plain statement: the sign comes from the tables; the volume condition does not. Refuted if thin moves carry on as well.
- **Data:** have.
- **Priority:** B. Overlaps with the reversal lens; my part is the event and volume filter.

#### NE68 · Fell today, or opened there
- **Story:** A stock that slides 8% during the day on nothing meets frightened sellers and comes back. One that opened below that level was repriced on information, and holders who missed the open sell all day.
- **From:** F44 TS60: placebo without news, down 8% but not 10%, +47 to the close (t 3.5, 10 of 10 years); names that opened below the level -56 (t -3.6, 1 of 10).
- **Rule:** Lever: the auction for the second branch. (1) Opens above -4%, first touch of -8% by 14:30, no event of any kind since the last close: long at +1 minute, out at the close. (2) Event since the last close and 09:25 price under -8%: short in the opening auction before the short-sale limit can bind, out at the close.
- **Variants and control:** the two branches; next open for (1); market down over 1.5% for (1). Control: (1) with an event.
- **Expected:** 45-80 bp gross, 5-10 a day in bunches, cost 17 for (1), 5 for (2). Judge by day: most falls share dates. Both signs were seen in the tables; the combination with the event was not.
- **Data:** have.
- **Priority:** B. Branch (2) is new and cheap; it overlaps with NE57, so exclude deals.

#### NE69 · Do not trade against a fresh event
- **Story:** The daily models trade many names anyway. Selling a stock an hour after a silent good filing gives away the edges found here at no saving.
- **From:** About 35 theses are clear at t of 4 and below cost. As timing they cost nothing.
- **Rule:** For each order the daily strategies already want: if NE37's score agrees, trade in the next auction; if it opposes strongly, wait up to 2 sessions or halve. Measure the gain against trading at once.
- **Variants and control:** main; delay only; speed-up only; opening auction for agreeing orders. Control: shuffled scores.
- **Expected:** 2-6 bp saved per dollar traded, on every name with a live event; no extra cost.
- **Data:** have.
- **Priority:** B. Small, but it is earned on turnover we already pay for.

## Part C. Features and data

### Features to build from data we hold

- **F1 · Call clock.** Starting minute and time zone of the results call from the release text (EX-99 of item 2.02), known at the filing's acceptance. In 2013, 2016, 2019 and 2021 a simple pattern gave a time in 75-77% of 10,500-11,000 releases, 97% of those with a time zone. For the rest, the firm's habit. Morning reporters call mostly at 08:00-10:59, evening reporters at 16:30 and 17:00, but about 900 a year of the evening ones talk the next day during the session. Check: trades and volume should jump at the minute. Serves NE1 to NE8, NE66, NE77. *Half a day.*
- **F2 · Estimates as the headline had them.** Reported and expected EPS, sales and outlook with the minute, 2012-2021: about 104,000 firm-days with EPS, 7,500 with a separate outlook headline (median one minute later), 3,900 with an outlook only. 2012 is thin for outlooks. Next quarter's estimate is a by-product, so a dated history of estimates grows by itself. Serves NE9 to NE14, NE66, and the re-check of EV55, EV56 and EV71. *A day.*
- **F3 · Guidance record.** Item, period, low, high per release, matched to the release before. About 30% of releases have a numeric outlook. Serves NE12, NE14. *Two days by rules; a language model would do it better.*
- **F4 · Release tables.** Row labels and values of the income statement, balance sheet and cash flow from the release, about five weeks before the 10-Q's data. Serves NE16, NE17, NE7. *Two to three days.*
- **F5 · Rarity score.** Chance of each form and 8-K item for this firm at this time, from its own past and its industry. The filing index has everything. Serves NE19, NE39, NE61. *Half a day.*
- **F6 · Footnote table of Form 4.** From the raw quarterly files, 2006 on: partner distributions, sell-to-cover, plan dates, gifts and recipients, sales in an offering, repurchases by the issuer. Serves NE28, NE29, NE31, NE33. *A day.*
- **F7 · Quotes around events, and in the evening.** We have quotes for one session a month. Costs right after news and after 16:00 are therefore guesses, and they decide NE58, NE77 and every trade at a news minute. Take from the quote files we already have access to only the windows from -2 to +15 minutes around about 30,000 events, and 16:00-18:00 on results evenings, reduced to one row per 5 seconds: my rough estimate is 2-5 GB kept, but every daily file must be streamed. *Needs the owner's yes: it is a download.*
- **F8 · Subject of a story.** Company name or ticker in the headline, against the alphabetical ticker list. Serves NE48 and repairs all news families. *Hours.*
- **F9 · Dollar amounts in bodies**, over sales and market value. 10,000-38,000 stories a year have one. Serves NE49. *Hours.*
- **F10 · Event ledger.** All of this in one table: firm, minute, kind, sign, strength, silent or not. Serves NE37, NE38, NE39, NE60, NE69, and later the models. *A day; most of it exists.*

### Data worth getting

| | What | Who, from when | Smallest extract | For | My view |
|---|---|---|---|---|---|
| D1 | Report dates as announced and changed, calls, conferences, investor days | Wall Street Horizon; its date-change file is sold through Cboe DataShop with history from January 2006 | date changes 2011-2023, all US names; small text files, well under 1 GB | NE70, NE71, and a true schedule for EV76, FL and pre-results trades | First to buy. Price not published; ask for a sample year |
| D2 | Option prices and volumes by minute | OPRA files of Massive (our vendor); its daily option bars are documented from June 2014, so confirm the minute bars' start. No 2012-2013 | only names with an event: two expiries, five strikes, 15:30-16:00 before and 09:30-10:30 after, plus 5-minute call and put volume of the day; my estimate 5-15 GB kept instead of hundreds | NE73, NE74, a better unit for all results trades | Second. Stream each day, keep the extract, delete the rest |
| D3 | Every trading halt with code and minute | Nasdaq Trader; its feed can be queried by date. Depth of the history to be checked | a few MB | NE72, no false fills in halts anywhere | Free; do it |
| D4 | Call transcripts with times | Quartr (word and sentence times), S&P, FactSet, others; our vendor lists Benzinga transcripts. Times before about 2015 are doubtful | two years, 1,000 firms, about 1 GB of text | NE75 | Only if NE1 works on prices alone |
| D5 | Press-release wires with minute stamps | LSEG lists a wire dataset; Dow Jones and RavenPack also sell archives. Quote needed; likely the dearest | headlines and minutes only, two years | NE76, timing of NE9 | Later. First measure with 8-K times how often the newsroom is late |
| D6 | Reading by a language model | the owner's credits | start with NE51 (10m tokens) and NE50 (55m); NE53 last (300m) | A9 | Start with offerings: cheapest and a real parent |

### Theses that need these

#### NE70 · The report date moved
- **Story:** Firms that set the date later than usual have worse news, earlier ones better. The date is public weeks ahead and mostly ignored.
- **From:** Papers: Johnson and So 2018; deHaan, Shevlin and Thornock 2015. We could test only the guessed date (F127-F128).
- **Rule:** On the first notice of a date 3 or more days later than the firm's habit: short in the next auction, 5 sessions, and again from two sessions before the date to the day after; earlier: long.
- **Variants and control:** main; around the date only; change of a confirmed date. Control: moves caused by the calendar (holidays, weekday).
- **Expected:** 20-50 bp gross, 5-10 a day in season, cost 5.
- **Data:** buy (D1).
- **Priority:** B. Published, but the data are cheap to use and serve every results trade.

#### NE71 · On stage at 10:40
- **Story:** A firm speaking at a broker's conference has a time slot known days ahead and a webcast few hear. Slides are filed that morning.
- **From:** Paper: Bushee, Jung and Miller 2011 (abnormal returns and volume at presentations). Our headlines name only 26-466 a year.
- **Rule:** As NE1, with the slot instead of the call: residual in the first 40 minutes over 1 unit, follow, close.
- **Variants and control:** main; next close; slides filed the same day (7.01); first conference in 6 months. Control: same slot the day before.
- **Expected:** 10-25 bp gross, 5-10 a day in busy weeks, cost 9.
- **Data:** buy (D1).
- **Priority:** B.

#### NE72 · The halt code
- **Story:** A news halt is the one event whose release minute is announced: trading stops, the text appears, trading resumes at a printed time. Round 3 had to guess it from reopening prints.
- **From:** F45 EV28: jumps of 3% out of a news halt faded +100 in 30 minutes (92 trades, t 2.2); followed, TS61 lost 201 (54 trades). Our tape shows reopening prints on only 80-150 name-days in most years (2013 and 2020 are market-wide stops). Stories about halts number 700-2,600 a year.
- **Rule:** Halts coded "news pending". Reopening cross 5% or more from the last price: against it at +3 minutes if the first minute's volume is below a third of the cross, else with it; out after 60 minutes.
- **Variants and control:** the two branches; to the close; volatility halts instead. Control: volatility halts of the same size.
- **Expected:** 40-100 bp gross, 50-100 a year in the universe, cost 25.
- **Data:** fetch (D3), free.
- **Priority:** B. Small, but it also lets every other news trade avoid halted fills.

#### NE73 · The move the options paid for
- **Story:** Before results the straddle states how far the stock should go. A small move on a big surprise, or a large one that options had half expected, is judged better in that unit than in past volatility.
- **From:** Every results trade of round 3 used past volatility as its unit.
- **Rule:** Straddle nearest the money, first expiry after the results, at 15:45 before them. Gap over 1.3 times the implied move with agreeing numbers: with it in the opening auction, next close. Gap under 0.3 with agreeing numbers: with the numbers.
- **Variants and control:** main; against gaps over 1.3 without agreement; close. Control: the same cuts with past volatility.
- **Expected:** 20-40 bp gross, 3-5 a day in season, cost 5.
- **Data:** buy (D2), event extract only.
- **Priority:** A of the data ideas: better unit for a dozen trades at a tiny size.

#### NE74 · Options moved before the filing
- **Story:** Those who know choose leverage. Signed call or put volume far above normal in the hours before an unscheduled 8-K gives the direction of a filing whose text is dull.
- **From:** Papers: Augustin, Brenner and Subrahmanyam 2019 (before deals). F108 (stories on unusual options) had only the newsroom's late and partial picture.
- **Rule:** In-session 8-K without results. Call less put volume of the last 2 hours and the day before over 3 times normal: with it at acceptance +1, next close.
- **Variants and control:** main; silent 8-Ks only; short-dated far strikes only. Control: the same option volume with no filing.
- **Expected:** 25-50 bp gross, 100-200 a year, cost 11.
- **Data:** buy (D2).
- **Priority:** B.

#### NE75 · Questions they did not answer
- **Story:** Prepared remarks are polished; the questions are not. Evasion is heard live, written down in an hour and scored by vendors by evening.
- **From:** Extension of A1. Paper: Hollander, Pronk and Roelofsen 2010 (silence on calls is read as bad news).
- **Rule:** Model scores each answer (answered, deflected, refused) with minute stamps. Share of deflections above the firm's habit by 2 deviations at the end of the call: short in the next auction, next close.
- **Variants and control:** main; at the minute; finance chief's answers. Plain rival: NE1's price rule, words like "as we said". Control: prepared remarks only.
- **Expected:** 25-50 bp gross, 3-6 a day in season, cost 5-9.
- **Data:** buy (D4) and read.
- **Priority:** B. Only after the price-only versions of A1 have shown the call matters.

#### NE76 · The wire, not the newsroom
- **Story:** Our first story on a firm comes from one newsroom, which skips small firms. The release itself sits on the wire minutes or hours earlier, or was never picked up at all.
- **From:** Silence was round 3's best news filter, and it is measured with one newsroom's silence. Release headlines against 8-K acceptance show the newsroom first in only about half to three quarters of results.
- **Rule:** Wire release with no newsroom story within 15 minutes, ranks 501-2000, residual over 1 unit: with it, next close.
- **Variants and control:** main; release not followed by an 8-K; NE9 timed by the wire. Control: releases picked up within a minute.
- **Expected:** 20-40 bp gross, 5-10 a day, cost 11.
- **Data:** buy (D5).
- **Priority:** B. The most expensive item; test on two years first.

#### NE77 · Trade it in the evening
- **Story:** The second leg is over by the opening auction in part. Someone willing to trade at 17:45 after the call gets all of it, and pays a spread nobody here has measured.
- **From:** F121 and F118: open to 10:00 +36, call leg to the close +30, both on top of what happened before the auction.
- **Rule:** NE3's signal at `c`+50, bought at the average of the next 15 minutes if at least $50,000 trades there; out at the next close.
- **Variants and control:** main; exit in the opening auction; ranks 1-500. Control: reporters without an evening call.
- **Expected:** 40-70 bp gross, 2-4 a day in season, cost 20-30, to be measured.
- **Data:** to build: F7 on evening quotes. 1-minute bars exist: 15,800-23,800 name-days a month trade over $25,000 between 16:01 and 17:00.
- **Priority:** B. It decides whether a new session is open to us.

#### NE78 · The side that comes back first
- **Story:** After news market makers pull back. The side where size returns first shows where they do not fear to be hit, that is, which direction they think is over.
- **From:** F118: adverse selection right after news is the strongest intraday number found in the news families.
- **Rule:** From +1 to +5 minutes after a first story: depth at the bid over depth at the ask against normal, and spread back under twice normal. Imbalance in the top fifth: with it for 30 minutes.
- **Variants and control:** main; out at the close; as a filter for NE58. Control: same imbalance at a random minute of the day.
- **Expected:** 10-20 bp gross, 5-10 a day, cost 8.
- **Data:** to build: F7.
- **Priority:** B. Its first use is honest costs for every trade at a news minute.

## Things in round 3 that look wrong or need a second look

1. **EV55, EV56 and EV71 use estimates that may have been edited after the event.** The rules take the stored estimate, of which only the latest version is kept. F2 gives the estimate of that minute; repeat them before trusting either sign.
2. **EV59 and EV60 seem to disagree** (first reaction -2, any evening move +36). They differ in three ways: 30 against 10 minutes, exit at the close against 10:00, and EV60 asks that half the move still stands at 09:25. The third is my explanation; NE42 tests it.
3. **EV29 and EV30: no drug-news result inside the session is usable** (2 to 30 trades; -490 on 30). The main variant of EV30 never fired. They should count as untested, not as failed.
4. **EV97 (cash-burning firms, 33 trades, -169) and EV31 point in opposite directions.** Announcing and pricing are different events; do not pool them.
5. **EV160's numbers rest on simulated limit fills in the minute right after news**, where our quotes are missing. The sign is safe, the size is not; F7 settles it.
6. **Story lists do not say who the story is about** (alphabetical tickers). Every news family of round 3 mixes subjects and bystanders in multi-ticker stories.
7. **News halts are under-counted**: reopening prints appear on 80-150 name-days a year, while stories about halts number 700 and more.
8. Possible trap for new code: `dt.hour() * 60` overflows in polars unless cast. I searched the intraday code; every use there is cast.

## Table

| id | title | part | priority | data | expected bp / cost | parent |
|---|---|---|---|---|---|---|
| NE1 | The call starts at ten | A | A | build: call clock | 15-35 / 9 | EV59, EV62 |
| NE2 | The call takes back the gap | A | A | build: call clock | 20-40 / 9 | EV59 |
| NE3 | The evening call by its own clock | A | A | build: call clock, evening prices | 30-45 / 4 | EV59 |
| NE4 | Evening results, breakfast call | A | B | build: call clock, pre-market prices | 15-30 / 4 | EV59, LL25 |
| NE5 | What the competitor says at eleven | A | A | build: call clock | 8-20 / 10 | LL23, LL24, EV150 |
| NE6 | Waiting for the call | A | B | build: call clock | 8-15 / 8 | EV54, EV158 |
| NE7 | Results without a call | A | B | build: call clock | 30-60 / 6 | EV75 |
| NE8 | A call nobody planned | A | B | build: call clock on 8-K text | 20-50 / 12 | EV81, EV90 |
| NE9 | Three numbers that agree, and a small gap | A | A | build: headline estimates | 20-35 / 5 | EV55, EV56 |
| NE10 | The outlook came a minute later | A | A | build: headline estimates | 20-40 / 4 | EV39, EV55 |
| NE11 | Numbers nobody traded before the open | A | A | build: headline estimates, extended prints | 30-50 / 5-9 | EV12 |
| NE12 | A beat of a lowered bar | A | B | build: headline estimates, guidance record | 10-25 / 5 | EV71 |
| NE13 | "May not compare" | A | B | build: headline flag | 15-30 / 9 | EV57 |
| NE14 | The outlook on page three | A | B | build: guidance record | 25-50 / 6 | EV39, EV81 |
| NE15 | The headline was wrong | A | C | build: pairs of stories | 20-40 / 15 | new |
| NE16 | The number they stopped giving | A | B | build: release tables | 20-45 / 6 | EV74 |
| NE17 | The balance sheet was in the release | A | B | build: release tables | 10-25 / 6 | EV74, EV55 |
| NE18 | Results with something attached | A | B | have | 25-45 / 6 | EV33 |
| NE19 | The filing this firm never makes | A | A | build: rarity score | 25-45 / 11 | EV81, EV91 |
| NE20 | Filed when no market is open | A | A | have | 25-50 / 5 | EV93 |
| NE21 | Paper filed in the crush | A | B | have | 15-35 / 6 | EV81, EV68 |
| NE22 | Quiet filing, loud for the neighbour | A | B | have | 10-20 / 10 | EV81, LL57, EV150 |
| NE23 | Housekeeping before a share sale | A | B | build: 8-K phrases | 60-150 / 15 | EV96, EV97 |
| NE24 | The registry has it, the press release never came | A | B | have | 40-100 / 20 | EV29 |
| NE25 | Cleared, and nobody said so | A | C | have | 20-40 / 20 | EV29 |
| NE26 | The new ten-percent owner's first form | A | B | have | 40-90 / 15 | EV99, EV116 |
| NE27 | One new sentence in a 13D amendment | A | B | build: text comparison | 30-70 / 15 | EV100 |
| NE28 | The fund hands out its shares | A | A | build: footnote table | 40-90 / 8 | new |
| NE29 | Payday for employees | A | B | build: vesting calendar | 10-25 / 4 | EV117 |
| NE30 | The morning the private buyers may sell | A | A | have | 80-200 / 15 | EV96 |
| NE31 | A selling plan signed last month | A | B | build: footnote table | 20-50 / 8 | EV117 |
| NE32 | The insider's hidden limit order | A | C | build: plan price floors | 5-15 / 6 | EV117, FL80 |
| NE33 | Generous at the top | A | B | have | 20-50 / 7 | EV117 |
| NE34 | The last block of the old owner | A | B | build: owner's remaining stake | 40-100 / 7 | EV98, EV101 |
| NE35 | The company takes part of the block | A | C | build: deal terms | 30-70 / 7 | EV98, EV33 |
| NE36 | The offering that was withdrawn | A | C | have | 50-150 / 15 | EV31 |
| NE37 | One score for everything that happened | A | A | build: event ledger | 15-25 / 3-4 | EV157, EV156 |
| NE38 | Buying after the bad news | A | A | have | 50-120 / 15 | EV112-114, EV157 |
| NE39 | The second red flag | A | B | have | 80-200 / 20 | EV84, EV102, EV103 |
| NE40 | They buy with one hand and sell with the other | A | B | have | 15-35 / 7 | EV33, EV157 |
| NE41 | Good news with an open shelf | A | B | have | 60-150 / 20 | EV96, EV30 |
| NE42 | It held all night | A | A | have | 25-45 / 10 | EV60, EV93 |
| NE43 | Evening says up, morning says down | A | B | have | 15-30 / 5 | TS36, EV59 |
| NE44 | The auction prints away from the morning | A | B | have | 15-30 / 13 | LL58, TS27 |
| NE45 | News under the closing bell | A | B | have | 15-30 / 3-5 | EV10, F104 |
| NE46 | Someone else's evening, without results | A | B | have | 15-30 / 5-9 | LL21, LL25, EV150 |
| NE47 | Own the wait, not the verdict | A | B | build: decision dates from stories | 30-80 / 15 | EV29, EV158 |
| NE48 | Who the story is about | A | B | build: subject flag | 10-20 / 10 | EV151, LL37 |
| NE49 | Dollars in the story, over the firm's size | A | B | build: amounts | 15-35 / 11 | EV40 |
| NE50 | Does this story explain that move? | A | A | reading: about 60,000 stories | 15-30 / 8 | EV13, EV8, TS46 |
| NE51 | Why are they selling shares? | A | B | reading: about 5,000 deals | 40-90 / 7 | EV31, EV97 |
| NE52 | Why did she really leave? | A | B | reading: about 12,000 filings | 40-80 / 14 | EV42, EV83 |
| NE53 | What the release avoids | A | B | reading: about 40,000 pairs | 25-50 / 6 | EV73, EV74 |
| NE54 | How angry is the letter? | A | B | reading: about 15,000 texts | 40-90 / 15 | EV99, EV100 |
| NE55 | Who else is in the filing? | A | B | reading: about 30,000 filings | 20-40 / 8 | EV154, LL116 |
| NE56 | The odd footnote | A | C | reading: about 20,000 notes | 20-60 / 8 | EV117, new |
| NE57 | Share sales priced overnight: sell the opening, not buy it | B | A | have | 35-80 / 5-7 | EV31 |
| NE58 | Be the order that sweeps, not the one that is swept | B | A | have, better with quotes | 15-35 / 10-14 | EV160 |
| NE59 | The news residual, sold to the morning | B | A | have | 8-14 / 3 | LL59, EV8, EV156 |
| NE60 | One peer score a morning | B | A | have | 12-22 / 5 | LL23, EV150, EV64, LL33, LL57, EV155 |
| NE61 | Quiet 8-Ks, bought in the closing auction | B | B | have | 25-40 / 3-6 | EV81 |
| NE62 | Results found only in the 10-Q | B | B | build: release-minute accounts | 60-100 / 8 | EV75 |
| NE63 | 13D: the day, not the week | B | B | have | 45-90 / 12 | EV99 |
| NE64 | Every rumour spike, not only the unsourced | B | B | have | 80-150 / 9 | EV36, EV28 |
| NE65 | The day's broker signals in one book | B | B | have | 10-20 / 5 | EV126, EV127, EV133 |
| NE66 | Results in the middle of the day | B | B | build: call clock, headline numbers | 35-60 / 6 | EV62 |
| NE67 | The no-news mover is not finished at the close | B | B | have | 10-18 / 3-4 | TS90, FL63 |
| NE68 | Fell today, or opened there | B | B | have | 45-80 / 5-17 | TS60 |
| NE69 | Do not trade against a fresh event | B | B | have | 2-6 saved / 0 | all of F1-F185 events |
| NE70 | The report date moved | C | B | buy: dated calendar | 20-50 / 5 | EV70, EV77 |
| NE71 | On stage at 10:40 | C | B | buy: dated calendar | 10-25 / 9 | EV90 |
| NE72 | The halt code | C | B | fetch: halt list | 40-100 / 25 | EV28, TS61 |
| NE73 | The move the options paid for | C | A | buy: option bars at events | 20-40 / 5 | EV56, EV55 |
| NE74 | Options moved before the filing | C | B | buy: option bars at events | 25-50 / 11 | EV94, EV48 |
| NE75 | Questions they did not answer | C | B | buy: transcripts with times; reading | 25-50 / 9 | EV59, NE1 |
| NE76 | The wire, not the newsroom | C | B | buy: press-release wires | 20-40 / 11 | EV1, EV81 |
| NE77 | Trade it in the evening | C | B | build: extended-hours costs | 40-70 / 20-30 | EV59, EV60 |
| NE78 | The side that comes back first | C | B | build: quotes around events | 10-20 / 8 | EV159, TS82 |

## The ten to test first, in order

1. **NE37** One score for everything that happened: breadth, two auctions, collects some 35 clear but unpaid theses.
2. **NE3** The evening call by its own clock: a clear parent (+30, 9 of 10 years) that can now be defined properly and given a real placebo.
3. **NE1** The call starts at ten: some 2,100 dated events a year nobody here has looked at.
4. **NE11** Numbers nobody traded before the open: sign from the numbers, entry in the auction, the least followed names.
5. **NE60** One peer score a morning: the strongest family of round 3, netted and entered in the auction.
6. **NE42** It held all night: tests whether persistence to 09:25 is the real signal, on events not used so far.
7. **NE57** Share sales priced overnight: sell the opening, not buy it: large, negative in every year, no data to build, still unseen on 2022-2023.
8. **NE59** The news residual, sold to the morning: t over 5 in the parent; needs only a cleaner list of events.
9. **NE28** The fund hands out its shares: forced selling in a form that screens drop; volume check needs no returns.
10. **NE9** Three numbers that agree, and a small gap: first honest use of an estimate, and the base of half of A2.

Next in line: NE20 (Filed when no market is open), NE30 (The morning the private buyers may sell), NE38 (Buying after the bad news), NE19 (The filing this firm never makes), NE58 (Be the order that sweeps, not the one that is swept), NE10 (The outlook came a minute later), NE2 (The call takes back the gap), NE5 (What the competitor says at eleven).
