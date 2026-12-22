# Intraday round 4 ideas: unused features and one model (FT)

*2026-12-22. Lens: the whole warehouse. Learned from 2012-2021 only; no statistic on returns was computed. Counts below were measured on 2012-2021 (or the years named) unless marked "about". `FT` here is not the `FT` of the daily file `alpha_research/ideas/filings_text.md`.*

*Disclosure: the session context showed me two sentences on 2022-2023, how many of the 13 and of the 5 trades held. They named none and are not used here.*

## Lessons: what surprised me

1. **The numbers are priced at once, the explanation is not.** After evening results the first reaction predicts nothing the next day (EV59 control: -2 bp), the move during the call does (+30 bp, t 3.3). A gap that agrees with the surprise goes on (EV55 control: +26 bp, t 3.7), one that disagrees does nothing. So look at what takes time to read: calls, wording, outlook.
2. **We hold the text of nearly everything and have used almost none of it.** The release text covers about 7,350-7,900 member results a year, and 97% of members' other 8-Ks are on disk with their press releases. No data purchase and no language model is needed for most of what follows.
3. **Controls beat ideas in a telling way.** Small contracts beat large ones (EV40: +16.8 against -1.4). Stocks down 8% but not 10% bounce about as well as those at the 10% trigger (TS60: +37 bp against +42). Buybacks with results beat those alone. The story was wrong, the effect was not; each deserves its own thesis.
4. **More volume, flow and clock detail is not the missing piece.** Sweeps, odd lots, blocks, the seconds of the minute and working-order detectors all came out near zero. I propose no new use of them as signals, only for estimating the spread.
5. **Many effects are lumpy.** The average per dollar is often two or three times the average per day (LL58 43.5 against 22.7; TS34 27.2 against 5.1). They pay on stress days. A combination must be sized and judged by day.
6. **Our expected-results number is not point in time.** The company's own earlier outlook and last year's figures, both printed in the releases, are.
7. **"No pre-market trade" changed meaning.** 33-44% of member days had one in 2012-2016 and in 2018, 92% in 2021. Rules on pre-market activity need each stock's own recent norm.

## 1. Stock-take

Coverage is for 2012-2021. "Used" means read by a round-3 rule.

### Unused or barely used, and promising

| Data | What is there | Known | Used in round 3 |
|---|---|---|---|
| Results release text (`sec/text/sections`, EX-99) | 10,500-11,100 a year, 7,350-7,900 on members, half of them ranks 1001-2000. Two or more EPS figures near "diluted" in 89-93%, EPS and revenue both in 71-83%. An EPS outlook range in 15-26%, a call time in about 80% | acceptance + 1 min | no |
| Other 8-K text (`raw/sec/eightk*`) | 15,400-17,200 a year on members, 96-98% on disk; 47% with an EX-99 (2016) | acceptance + 1 min | items only |
| 10-K, 10-Q text | 2,700-2,800 and 7,900-8,200 a year | acceptance + 1 min | total change only (F129) |
| Article bodies | 43-80% of articles; 10% of those with one or two tickers name another company of ours untagged (June 2016) | publication + 1 min | staleness only |
| Order of Benzinga ids | Drafting time and the load of the wire; clean 2013-2019, broken by mixed number ranges in 2020-2021 | publication | no |
| Initial 13G | 20,993 on members, 11,842 in the session | acceptance + 1 min | no (13D only) |
| Form 4 footnotes and holdings | 56-68% of purchase filings have a note. Clean table has none; raw zips do | acceptance + 1 min | no |
| 13F with manager type (`adv/filer_class_13f`) | 4,800-7,800 filers a year; exact time only to mid-2013 | filing date, next open | co-ownership only |
| Off-exchange short volume | every member day | next session | crowding only (F43) |
| Fails to deliver | 90-100% of member months | 2-6 weeks late | no |
| Defence contracts | 11,228 company-days; 92% without a contracts article that day | 17:00 | no |
| Wikipedia views | 60-65% of member days (old top 1,000); 14,600-23,100 days a year at 3 times normal | before the open | no |
| Whole-market daily bars (`raw/grouped_daily`) | 7,833 symbols on a day in 2015: leveraged and country ETFs, ADRs, preferreds | next session | no |
| NBBO sample | 144 sessions, every member | n/a | costs only |

### Unused, with a weaker case

| Data | Why weaker |
|---|---|
| N-PORT holdings and flows | first public late 2019: two years, none for choosing |
| Short interest | from 2018 only |
| Dark-pool weekly volume | from December 2021 |
| Patents, device clearances, trials | daily timing, slow or small effects |
| Recalls | about 44 Class I events a year |
| Civil contracts, lobbying | published late |
| Congress trades | from 2014, median 27 days late |
| Trade corrections (`n_corrected`) | 7-20% of member days, no story |
| Merger terms | 7 and 9 rows in 2020 and 2021 |
| Reopening prints | about 90-240 a year outside market-wide halts: not a halt list |

### Already well used

Minute and 5-minute bars, session and bucket trade features, article titles and channels, 8-K item numbers, rating changes, most link tables, release calendar.

## 2. Features to build

| Feature | Definition | Size and work | Serves |
|---|---|---|---|
| **Release parser** | EPS, revenue (this quarter, a year ago), outlook ranges, call time, statements present, sentences new against the same quarter last year | about 110,000 texts, rules only, one table | FT1, FT3-FT7 |
| **8-K reader** | phrase flags, first use by the company, other companies named, similarity to its earlier 8-Ks | about 160,000 filings; one year of phrases took 95 seconds | FT8-FT10 |
| **Name matcher** | our 13,672 dated names in bodies and 8-Ks, generic names removed by hand | one pass a year | FT10, FT11 |
| **Word bursts and exposures** | today's title words against their 20-day norm; share of each word in the last 10-K | word counts by filing, about 1 GB | FT12 |
| **Digest speed** | share of past event moves that came after the first hour, per stock | from events and bars | FT15 |
| **Holder type** | stock picker, index house or bank, from 13G history and Form ADV | small | FT16, FT17 |
| **Borrow tightness** | average rank of fails over shares, threshold days, short share of off-exchange volume, low institutional ownership; short interest from 2018 | daily table | FT22 |
| **Unexplained shorting** | off-exchange short share less its norm at the day's retail buying | daily table | FT21 |
| **Spread estimate** | today's half-spread per bucket from range, trades, volume and price against the name's norm | table by formula, or a fit on 144 sessions | FT25, FT33 |
| **Reason share** | share of today's big residual movers with an event | from bars and events | FT26 |
| **Edge weather** | trailing payoff of our own small reversal rules | from the engine | FT34 |

Everything above is computed as of its own minute, and the look-ahead test must scramble it like any other input.

## 3. Part A: new theses

Shorthand: *cross* = in and out at the market; *auctions* = opening or closing auction at both ends, which the ledger charges about 2.4 bp, 4.8 with the hedge. Hedge is the sector ETF unless stated. "Agreement" of a price move means the residual move has the same sign. "Expected" figures are my guesses from the named parents, not estimates.

### Reading what companies write

#### FT1 · What should the open have been?
- **Story:** Overnight news is priced by few people before the open. If we know how such news is normally priced, a gap that falls short tells us who has not yet read it.
- **From:** new; EV55 (gap agreeing with the surprise +26 bp), LL25, FL29.
- **Rule:** All members with a company event from the previous 16:00 to 09:20. Expected gap from event type and direction, text figures (FT3, FT5, FT8), size, volatility, sector and peers' moves. At 09:35 trade towards it if the actual opening gap has the same sign and covers under half. Exit at the close. The target learned is the **gap**, never the later return.
- **Variants and control:** expected gap from (a) a table of 2012-2017 average gaps by event, direction and size, no fitted model; (b) a ridge model; (c) entry 10:00; (d) gaps beyond twice the expected one, faded. Control: the same rule with the expected gap of another event drawn from the same day.
- **Expected:** 15-30 bp, about 5-10 trades a day, cost 13-20 crossing at 09:35; lever: entry at 10:00 and an exit in the auction. Refuted if the shortfall does not matter once the event's direction is known.
- **Data:** have; release parser and 8-K reader to build.
- **Priority:** A. A gap is far easier to learn than a later return, and it uses every text feature at once.

#### FT2 · A reader trained on reactions
- **Story:** Words that moved prices before will again, and a price that has not yet moved as the words suggest is late.
- **From:** EV82 and EV22, never tested because they needed a paid model; text-based drift in Meursault et al. (2021).
- **Rule:** Word weights learned from past 8-K and release texts on their first 30-minute or overnight reaction, refitted yearly on earlier years. Score a new filing at acceptance + 1 minute; trade its sign after 5 minutes if the stock moved under a third of the predicted size; out at the next close.
- **Variants and control:** 8-Ks in the session; overnight, from the open; results only; fixed dictionary instead of learned weights. Control: scores shuffled among the day's filings.
- **Expected:** 10-25 bp, 3-6 a day, cost 10-18. Refuted if the dictionary does as well.
- **Data:** have. **Fits a model to vendor prices** (section 5.3).
- **Priority:** A as an input to FT1, B alone.

#### FT3 · Reported against the company's own outlook
- **Story:** The fairest yardstick for a quarter is the range the company itself gave. Commentators compare with analysts' averages; few check the old range.
- **From:** EV55, whose yardstick was the vendor's latest estimate and so not point in time.
- **Rule:** Results with an EPS or revenue range for that quarter in the previous release. Surprise = (actual - middle) over the half-width. Pre-open and evening releases, surprise over 1, gap of the same sign: in at the opening auction (decision 09:25, sign from the pre-market price), out at the close.
- **Variants and control:** EPS; revenue; both beyond the range; to the next close. Control: actual inside the range.
- **Expected:** 20-35 bp, about 500-1,000 a year before the size cut, auctions 4.8 with the hedge. Strongest in ranks 501-2000. Refuted if inside-range results drift as much.
- **Data:** release parser. In 2013 and 2016 about 700 companies gave at least two EPS ranges, in 2020 413.
- **Priority:** A.

#### FT4 · The call clock
- **Story:** The release gives numbers, the call explains them. Many calls take place while the market is open, and their content reaches the price as people listen.
- **From:** EV59: the call's move alone +29.6 bp (t 3.3), the first reaction -2.
- **Rule:** Call time read from the release. Calls starting 09:30-12:00 after results of that morning or the evening before. Residual move from the call's start to 45 minutes later, over 1 volatility: follow it from then to the close.
- **Variants and control:** 30 minutes; only when the call contradicts the move since the previous close; to the next open. Control: the same clock time on results days without a call then.
- **Expected:** 10-20 bp, about 2,100-2,500 such calls a year among all our companies, maybe 500 trades a year; cost 6-10 crossing late morning, one auction. Refuted if the control hour works as well.
- **Data:** have the text (a call time found in about 80%; the parser's accuracy must be checked by hand).
- **Priority:** A. A parent mechanism with t above 3 moved to cheaper hours and new events.

#### FT5 · Next year, not last quarter
- **Story:** Headlines carry the quarter; value lies in the outlook, given in paragraph six.
- **From:** EV39 (outlook changes outside results), EV59.
- **Rule:** New full-year range against the previous one for the same year, both from releases. Trade when outlook and quarter disagree in sign: side with the outlook from the opening auction to the close.
- **Variants and control:** to the next close; revenue outlook; agreeing cases. Control: outlook repeated unchanged.
- **Expected:** 15-30 bp, 300-600 a year, auctions. Refuted if the gap already sides with the outlook.
- **Data:** release parser.
- **Priority:** B: depends on FT3's parser proving accurate.

#### FT6 · What the release leaves out
- **Story:** A company that normally prints its cash flow statement and this time says it will follow in the 10-Q has a reason.
- **From:** new; EV75 (results only in the 10-Q or 10-K: +88 bp over 3 sessions, n 446).
- **Rule:** Statement present in at least three of the last four same-type releases, absent now. Short from the next opening auction, 3 sessions; again when the 10-Q arrives, following its first hour.
- **Variants and control:** cash flow; balance sheet; both; only after a rise. Control: a statement newly added.
- **Expected:** 20-40 bp, maybe 100-250 a year (380-480 companies a year have a mixed habit), cost 5-13.
- **Data:** release parser.
- **Priority:** B: good story, modest count.

#### FT7 · New sentences in the release
- **Story:** Releases are copied from last year's. What is new was written on purpose.
- **From:** EV74 (10-K and 10-Q change, +31 bp, t 1.7); Cohen, Malloy and Nguyen (2020).
- **Rule:** Sentences without a close match in the same quarter's release last year; tone of the new less tone of the dropped. Top and bottom tenth against a trailing year, when the opening gap agrees: opening auction to the close.
- **Variants and control:** outlook sentences only; executive's quote only; 3 sessions. Control: the same score from repeated sentences.
- **Expected:** 10-20 bp, 4-6 a day in season, auctions.
- **Data:** have. **Priority:** B.

#### FT8 · The first time a company says it
- **Story:** "Strategic alternatives", "substantial doubt", "subpoena", "unsolicited proposal", "material weakness", "waiver" and a cut dividend are written once and matter for months. They often sit inside an ordinary item 8.01 without a headline.
- **From:** EV81 (8-Ks without a story, 3 volatilities: +45 bp, n 107), F107.
- **Rule:** Fixed list of 12 phrases with a fixed sign. First use in 24 months in any 8-K or release. In the session: 5 minutes after acceptance, to the next close. Otherwise the opening auction to the close.
- **Variants and control:** no Benzinga story yet; 3 sessions; good and bad lists apart. Control: the same phrase in a later filing.
- **Expected:** 25-60 bp, about 300 non-results 8-Ks a year contain one (some repeats), cost 5-15.
- **Data:** 8-K reader. In 2016: "strategic alternatives" 92 filings, "material weakness" 71, waivers 59, "unsolicited" 58, subpoenas 37.
- **Priority:** A. Hard events, exact minute, everything on disk.

#### FT9 · Outlook statements buried in other filings
- **Story:** Before investor conferences companies confirm their outlook in an 8-K nobody reports. Bad news is now less likely.
- **From:** EV39, through a source its trigger (a news channel) does not see.
- **Rule:** Non-results 8-K with "reaffirm", "maintain" or "raise" near "guidance" or "outlook", no guidance article. Long 5 minutes after acceptance, or at the open, to the next close.
- **Variants and control:** raised; reaffirmed; in the last month of the quarter; 3 sessions. Control: the same words in results releases.
- **Expected:** 10-25 bp, up to 170 reaffirmed and 50 raised a year (2016, overlaps possible), auctions or 8-15.
- **Data:** 8-K reader. **Priority:** B.

#### FT10 · Named in somebody else's filing
- **Story:** A small company is named as partner, buyer or supplier in a large one's 8-K. Its own holders get no alert.
- **From:** EV154, never tested; result 1 of the brief (slow travel along links).
- **Rule:** 8-K with item 1.01, 2.01, 7.01 or 8.01 naming another member that is smaller and not co-tagged within the hour. Sign from the filer's reaction if both would gain, from a short keyword list otherwise (terminate, breach, award). Trade the named company 5 minutes after acceptance or at the open, to the next close.
- **Variants and control:** agreement items only; named less than 3 times in a year; ranks 1001-2000. Control: names mentioned as banks, trustees or exchanges.
- **Expected:** 15-40 bp. In three months of 2016, 1,068 of 2,720 such filings named another of our companies; a few generic or bank names make up most, and 827 mentions were of names seen five times or less. Perhaps 1,000 usable a year; cost 6-20.
- **Data:** 8-K reader, name matcher.
- **Priority:** A.

#### FT11 · In the text, not in the tags
- **Story:** Readers get alerts by ticker. A company described in the body but not tagged is news nobody received.
- **From:** EV26, never tested (planned with a language model).
- **Rule:** Fresh story on one or two tickers whose lead moved over 2 volatilities; a smaller untagged member in the body. Trade it in the lead's direction for non-competitors, 5 minutes later to the close.
- **Variants and control:** co-movement sign from F68's pair memory; overnight stories from the open; to the next close. Control: tagged second names of the same stories.
- **Expected:** 5-15 bp, 2-5 a day after cleaning, cost 8-15.
- **Data:** name matcher. **Priority:** B: cost is close to the edge.

#### FT12 · Bursting words
- **Story:** A subject erupts (tariffs, a storm, a virus, a chip shortage). The obvious names move in minutes. Those that describe the exposure in their annual report follow over hours.
- **From:** new; LL12 and F67 (slow travel), F77.
- **Rule:** Each hour, title words with 5 or more articles today and 4 times the 20-day norm. Exposure: frequency of the word in the last 10-K, top tenth of members that use it. Sign: average residual move of the tagged names. Buy or sell exposed, untagged names that moved under a third of it; to the close.
- **Variants and control:** entry next open; first burst in 60 days; ranks 1001-2000. Control: names of the same industry without the word.
- **Expected:** 10-30 bp in clusters. Eighteen words I chose burst on 111 word-days in ten years; an automatic list gives perhaps one a week. Cost 6-15, one order per basket.
- **Data:** word counts from 10-K text (2,700 a year). The automatic vocabulary avoids hindsight; my eighteen words must not be used in the test.
- **Priority:** A. The most original use of the filings, and a link graph that appears when it is needed.

#### FT13 · Breaking or prepared
- **Story:** An article numbered hours before it was published was prepared; one numbered now is breaking. The first kind brings attention, the second information.
- **From:** EV3 and EV47, which could not separate the two.
- **Rule:** Draft age = how far the id lies behind the median of the last 51 published. Prepared stories (one hour or more) after a rise: fade from 15 minutes later to the close.
- **Variants and control:** breaking stories followed; retail names; evening pieces from the open. Control: same channel, no draft age.
- **Expected:** 5-15 bp; 6-11% of articles a year are over 30 minutes old. Cost 6-12.
- **Data:** have for 2013-2019; number ranges must be split for 2020-2021.
- **Priority:** C: the judging years are half broken.

### Attention and speed

#### FT14 · The crowded minute
- **Story:** At 16:05 in season hundreds of filings arrive. The hundredth is read tomorrow.
- **From:** Hirshleifer, Lim and Teoh (2009); EV68, never tested.
- **Rule:** Load = 8-Ks accepted for our companies within 10 minutes, against the same slot's norm. Non-results events in the top fifth of load whose gap agrees: opening auction to the close.
- **Variants and control:** results too; small companies; evening only. Control: the bottom fifth of load.
- **Expected:** adds 5-15 bp to an event's drift, 2-4 a day, auctions.
- **Data:** have, all years. **Priority:** B.

#### FT15 · Slow digesters
- **Story:** Some stocks price news in minutes, others need the day, and that lasts, because the holders do.
- **From:** result 1 of the brief; LL4 (slowest third: 1.9 bp against 0.5 in the fastest).
- **Rule:** For each stock, share of its last 20 event moves (back to 2011, at least 8) that came after the first hour, shrunk to the average of its size group. On a new event with a first-hour move over 1 volatility: follow it in the slowest third to the close.
- **Variants and control:** ratio by type of event; overnight events from 10:30; to the next close. Controls: the fastest third; and the slowest third by a size and spread match, to show it is not just illiquidity.
- **Expected:** 10-25 bp, 3-6 a day, cost 7-15.
- **Data:** have. An average, not a fitted model.
- **Priority:** A: conditions every event we trade, and rests on the best-supported lesson.

#### FT16 · A stock picker crosses 5%
- **Story:** A concentrated manager files its first 13G. It chose this stock, may still be buying, and is copied. Index houses' 13Gs mean nothing.
- **From:** EV99 (13D, same close +43 bp, t 3.7).
- **Rule:** Initial 13G from a filer with at most 60 initial 13Gs in our data to that date, excluding 1-16 February. In the session: 2 minutes after acceptance to the close. Evening: opening auction to the close.
- **Variants and control:** hedge fund adviser by Form ADV; 3 sessions; ranks 1001-2000. Control: filers with many 13Gs, same days.
- **Expected:** 15-35 bp, about 130 a year in the session and 190 outside, cost 10-18 or auctions.
- **Data:** have. The filer count must be taken point in time (I counted over ten years).
- **Priority:** A.

#### FT17 · The evening the 13Fs arrive
- **Story:** On about four evenings a year hundreds of managers show their books. New top positions of concentrated managers are copied the next morning.
- **From:** new; F74 and LL40 for the owner graph.
- **Rule:** Managers with 5-40 positions and a hedge fund adviser. A new holding over 5% of the book, in a stock where that stake is over 1% of the company. Opening auction after the filing date, to the close.
- **Variants and control:** two such managers; 3 sessions; ranks 1001-2000. Control: positions merely kept.
- **Expected:** 15-30 bp, a few hundred a year on few days, auctions.
- **Data:** have; no exact time after mid-2013, so only the next open.
- **Priority:** B: few independent days.

#### FT18 · Exercise and keep
- **Story:** An officer pays cash to exercise options and sells nothing. He could have waited.
- **From:** EV110, EV111 (purchases).
- **Rule:** Form 4 with code M, no S, F or D line, over $100,000 paid, more than a year to expiry. Two minutes after acceptance to the close, or opening auction to the close.
- **Variants and control:** officers; over $500,000; 3 sessions. Control: exercise within 60 days of expiry.
- **Expected:** 8-20 bp; 7,191 such filings in ten years before the expiry filter. Cost 5-15.
- **Data:** have. **Priority:** B.

#### FT19 · Insiders took part in the offering
- **Story:** Insiders who bought in the follow-on vouch for the price.
- **From:** EV31 (offerings keep falling, -40 bp from 10:00) and a fault found here: such purchases sit among round 3's open-market purchases.
- **Rule:** Form 4 purchase whose footnote names an offering, within 5 days of a 424B. Long from the next opening auction, 3 sessions.
- **Variants and control:** below the offer price; two insiders; to the close. Control: offerings without one.
- **Expected:** 20-50 bp, about 80-220 a year, auctions.
- **Data:** footnotes from the raw zips. **Priority:** C: few events, late by two days.

#### FT20 · Fresh plans
- **Story:** A sale under a plan adopted three weeks ago is a decision, not a routine.
- **From:** EV117 (large sales outside a plan +13.7 bp short, under one -9.3).
- **Rule:** Footnote gives the adoption date; first sale within 60 days, over $1m. Short from the next opening auction, 5 sessions.
- **Variants and control:** one sale only; within 30 days before results; to the close. Control: plans over 180 days old.
- **Expected:** 10-25 bp, maybe 200-400 a year, cost 5-11.
- **Data:** a date parser exists for the daily library. **Priority:** B.

#### FT21 · Shorting that retail buying does not explain
- **Story:** Wholesalers sell short to fill retail purchases. Take that away and what is left off exchange is someone's opinion.
- **From:** new; F89, F43. Boehmer, Jones and Zhang (2008) on informed shorting.
- **Rule:** Short share of off-exchange volume, less its 60-day norm at that day's retail buying share (own history, in fifths). Top against bottom 5%: opening auction to the close of the next session.
- **Variants and control:** without news; ranks 501-2000; night leg. Control: the raw short share.
- **Expected:** 3-7 bp, about 100 a side a day, auctions 4.8 with the hedge.
- **Data:** have. In 2016 the rank correlation of the short share with retail buying was only 0.15.
- **Priority:** B: many trades, small edge; mainly an input for section 5.

#### FT22 · Rented by the day
- **Story:** Where borrowing is dear, shorts are opened in the morning and covered by the close to avoid the fee. Such stocks fall by day and recover at night.
- **From:** new; TS87 points the other way for crowded names that fell that day (they fell overnight, +7 bp short), so the two must be told apart.
- **Rule:** Borrow tightness in the top 5%, stock above its price 5 sessions ago. Short from the opening auction to the close. Only names not on the threshold list, and never under Rule 201.
- **Variants and control:** night leg, long; names that fell that week; tightness without fails. Control: same volatility and size, low tightness.
- **Expected:** 8-20 bp, 30-60 a day, auctions; borrow is not charged inside the day, but availability is a real limit.
- **Data:** build the composite; 2018-2021 short interest validates it.
- **Priority:** A: daily, cheap to trade, long history.

#### FT23 · The 17:00 contract list
- **Story:** Defence awards appear on a government page after the close. For most, no article is written.
- **From:** EV40: small contracts +16.8 bp (t 2.5), large ones -1.4. The large ones are reported; perhaps the small ones are the unread ones.
- **Rule:** New award or modification of 1% or more of market value, no Benzinga contracts story by 09:20. Long from the opening auction to the close.
- **Variants and control:** under 1%; companies under $5bn; next close. Control: awards with a story.
- **Expected:** 10-20 bp; 1,657 awards over 1% in ten years, 605 over 3%. Auctions.
- **Data:** have to 2021; 2022-2023 must be downloaded for the check.
- **Priority:** B.

#### FT24 · The preferred speaks first
- **Story:** Credit trouble hits a company's preferred shares, held by income investors, before its common.
- **From:** new; EV130-style travel between securities, here of one company.
- **Rule:** Preferred down 2 volatilities against a basket of preferreds, common flat (under half a volatility). Short the common from the next opening auction, 1-3 sessions.
- **Variants and control:** banks apart; rises; two series agreeing. Control: preferreds of other companies in the industry.
- **Expected:** 10-25 bp, maybe 100-200 a year. Preferreds trade thinly, so stale closes must be excluded.
- **Data:** in `raw/grouped_daily`; 167 of 418 preferreds in June 2016 carry a CIK of ours.
- **Priority:** B.

#### FT25 · Wider than usual, and nobody says why
- **Story:** Market makers widen when they fear someone knows more, or when they are full. Holding what they avoid should pay overnight.
- **From:** TS64 and TS83, never tested; result 3 of the brief.
- **Rule:** Spread estimate from 14:30 to 15:30 in the top 5% against the name's own norm, no event, move under 1 volatility. Buy at the close, sell at the next open.
- **Variants and control:** after a fall; ranks 1001-2000; to the next close. Control: high volatility with a normal spread.
- **Expected:** 4-10 bp, 40-80 a day, auctions 2.4-4.8.
- **Data:** spread estimate. **Priority:** B.

#### FT26 · How many of today's moves have a reason?
- **Story:** On days when most big movers have news, moves are information. When few do, they are flow.
- **From:** LL78 (dispersion alone did not separate), LL51 and TS46 (1.0-2.8 bp against cost of 10-11).
- **Rule:** At 10:30, share of names beyond 2 residual volatilities that have an event, against its 60-day norm. Bottom fifth: fade movers without an event to the close. Top fifth: follow movers with one.
- **Variants and control:** at 12:00; within sector; top 500 only. Control: the same trades on the other days.
- **Expected:** raises the fade from 3 to maybe 6-9 bp on 50 days a year, cost 5-8 in ranks 1-500.
- **Data:** have. **Priority:** B: a gate for reversals, not a trade by itself.

#### FT27 · The broker's evening inventory
- **Story:** After the close, brokers take over blocks at the closing price and work them off the next day.
- **From:** new; no round-3 rule used after-hours prints this way.
- **Rule:** After-hours volume 10 times its norm, at under 0.1% from the close, no event. Next day at 10:00 follow the sign of the first half hour's signed flow to the close.
- **Variants and control:** over 5% of daily volume; month ends out; ranks 501-1000. Control: other days, same flow.
- **Expected:** 3-8 bp, cost 5-8. **Data:** have. **Priority:** C: the direction is a guess.

#### FT28 · Readers before buyers
- **Story:** People look a company up before they buy it. The buying shows up at the open.
- **From:** FL26 and EV21 (attention opens rich), with a measure not taken from trading.
- **Rule:** Wikipedia views over 3 times the 28-day median on the last full day (two-day lag for safety), opening gap up, no event. Short from the opening auction to the close.
- **Variants and control:** no move the day before; high retail share; gap down, long. Control: the same gap without readers.
- **Expected:** 6-15 bp, 10-25 a day, auctions; ranks 1-1000 only.
- **Data:** have for 60-65% of member days. **Priority:** B.

#### FT29 · Patent Tuesday
- **Story:** Grants are public at 00:01 on Tuesday; small companies' investors learn from a release later in the week.
- **From:** new; Kogan et al. (2017).
- **Rule:** Weekly claims granted over the company's yearly average by 5 times, ranks 1001-2000. Opening auction Tuesday to Wednesday's close. Control: applications by companies with weekly grants.
- **Expected:** 3-8 bp, 5-15 a week, auctions. **Data:** have. **Priority:** C: slow, faint news.

#### FT30 · The weekly recall report
- **Story:** The regulator's class arrives weeks after the recall itself; a first Class I is the news. Rivals gain.
- **From:** new; EV152, never tested.
- **Rule:** First Class I in a year: short the maker from the next open, long up to five rivals with the same device code, 2 sessions. Control: Class II.
- **Expected:** 10-30 bp, about 44 a year. **Data:** have. **Priority:** C: too few.

#### FT31 · Bears and bulls in leveraged funds
- **Story:** Holders of inverse and leveraged ETFs are retail; an extreme in one against the other marks a turn.
- **From:** new; TS22, never tested; FL20 (index ETFs held every night: +5.3 bp).
- **Rule:** Dollar volume of SQQQ, SPXU, TZA against TQQQ, SPXL, TNA over its 60-day norm. Top tenth: long SPY, close to next open. Control: VIX in its top tenth.
- **Expected:** 5-12 bp, 25 nights a year, cost 2.4. **Data:** `raw/grouped_daily`. **Priority:** C: few trades.

## 4. Part B: better trades from what we have

#### FT32 · Big fallers without a reason
- **Story:** The bounce at the 10% trigger is not about the rule: stocks down 8% do it too. It is forced selling that nobody explains.
- **From:** TS60 placebo without news: +47 bp to the close (t 3.5, 28,663 trades), cost 17. For all 8% fallers in ranks 1-500: 46 bp against a cost of 10.
- **Lever:** a subset (no event) and cheaper names. The mask comes from the ledger, not from a reason written before; it must earn its place on 2018-2021.
- **Rule:** First time down 8% on the previous close, sector ETF down under 3%, no event with a 15-minute buffer, ranks 1-1000, before 15:00. Wait until the spread estimate is under 1.5 times its norm, at most 60 minutes. Buy; out at the close.
- **Variants and control:** no wait; ETF down over 3%; next open. Control: fallers with an event.
- **Expected:** 25-45 bp, 3-6 a day in calm times and hundreds on crash days, so cap 10 a day. Refuted if crash days hold all of it.
- **Data:** have. **Priority:** A.

#### FT33 · Enter when the spread is back to normal
- **Story:** The spread after the open or after news falls quickly, the drift more slowly.
- **From:** EV12 (19 bp to the close at 14 cost), EV110, LL23, F6: good gross, high cost. As a rule for new events, not a retest of those.
- **Lever:** cost. **Rule:** Spread estimate every 5 minutes from range, trades, volume and price. After a trigger, enter at the first bucket within 1.25 times the name's midday norm, at most 60 minutes later.
- **Variants and control:** formula or fit; 30 minutes; limit at the middle when wide. Control: a random wait of the same length.
- **Expected:** cost of 13-20 down to 7-10 for ranks 1001-2000, giving up maybe a fifth of the edge. Refuted if the drift is earned while waiting.
- **Data:** calibrate on 2012-2017 sample days, check on 2018-2021 ones.
- **Priority:** A: applies to every continuous entry. The formula version fits no model.

#### FT34 · Edge weather
- **Story:** Reversal pays when those who usually supply liquidity are short of capital, and that lasts for days.
- **From:** LL71 (against an unwind after its first good day: +154 bp over 5 sessions, but only in 6 of the 10 years, so few episodes), LL55, FL82 (1.5-2.3 bp).
- **Lever:** time: trade small reversals only in good weather.
- **Rule:** Average gross of three fixed reversal rules (LL55, FL82, LL59) over the last 5 sessions. If in the top fifth of the last 250: trade the day's residual at the close, 5% tails, out at the next open or close.
- **Variants and control:** 10 sessions; VIX over 20 instead; size in proportion. Control: bottom fifth.
- **Expected:** 4-5 bp up to 8-12, 100 trades a day on 50 days, auctions about 3.
- **Data:** the engine. **Priority:** A: cheap to test, a clear reason.

#### FT35 · Events the stock's traders have not noticed
- **Story:** News normally brings volume. Where it does not, it was not seen.
- **From:** EV12; the news-shy names of result 1.
- **Rule:** Volume in the 30 minutes after an event against the median for that type, size and hour. Bottom third, and move of the event's sign under half a volatility: with the sign to the next close.
- **Variants and control:** hard events only; overnight events at 10:00; ranks 1001-2000. Control: top third of volume.
- **Expected:** 10-20 bp, 2-4 a day, cost 7-12. **Data:** have. **Priority:** B.

#### FT36 · Peers that did not trade before the bell
- **Story:** Of ten peers, those whose holders were awake have moved; the others open stale.
- **From:** LL33 (peers of downgraded firms +8 bp at cost 11). For rating, outlook and dividend news, not results.
- **Rule:** Peers with pre-market volume under half their own 20-day norm at 09:25. Opening auction in the leader's direction, to the close.
- **Variants and control:** leader larger; ranks 1001-2000; to 11:00. Control: peers that did trade.
- **Expected:** 10-20 bp, 3-8 a day, auctions. The norm must be the stock's own: coverage trebled over the decade.
- **Data:** have. **Priority:** B.

#### FT37 · Industry laggards, night leg only
- **Story:** The industry's move reaches its laggards overnight, when their holders catch up.
- **From:** LL12: 1.9 bp from noon to the close, 3.4 to the next open, at cost 7.7.
- **Lever:** auctions at both ends, about 3-5 bp of cost. The choice of leg comes from the table.
- **Rule:** At 15:40, industries in the top and bottom tenth on the day; their members in the bottom half against it. Close to the next open.
- **Variants and control:** ranks 501-2000; industries with news; to 10:30. Control: leaders of the same industries.
- **Expected:** 2-5 bp: alone it hardly pays; as a part of the night score it is free. **Data:** have. **Priority:** B.

#### FT38 · One classifier for shocks
- **Story:** Every sharp residual move is either information or flow. Twenty weak clues together can tell.
- **From:** LL51, TS46, LL83, EV8: 1-5 bp each with one clue at a time.
- **Rule:** Residual moves over 3 volatilities in 15 minutes. Clues: event and type, peers' moves, volume, trades, retail share, spread, time, reason share, digest speed. Follow or fade only the outer 10% of the score, to the close.
- **Variants and control:** a points score with fixed signs, no fit; logistic; small trees. Control: signs shuffled within the day.
- **Expected:** tails of 8-15 bp against cost 6-9, 10-20 a day.
- **Data:** have. The first variant fits nothing. **Priority:** B: FT39 may already hold it.

#### FT39 · Two decisions a day, all effects in one score
- **Story, rule, tests:** section 5.
- **From:** the 323 theses together: most real, few above their own cost.
- **Lever:** netting: one auction order for many small effects.
- **Variants and control:** trained model; written-down weights; equal weights. Control: signals shuffled among names within the day.
- **Expected:** 4-8 bp per dollar traded against 2.4-4.8. **Data:** have. **Priority:** A.

#### FT40 · A ledger of evidence per stock
- **Story:** Two independent facts that agree are worth more than twice one.
- **From:** EV157: two that agree +24.6 bp over 5 sessions (t 3.3); one alone +12.4.
- **Lever:** fewer, stronger trades. **Rule:** Each event adds its sign, halved every 3 sessions; a source counts once (results, analysts, insiders, holders, filings, peers). Enter at the next opening auction when the sum first reaches 2; leave below 1, at most 10 sessions.
- **Variants and control:** three sources; ranks 501-2000; new sources only (FT8, FT10, FT16). Control: two events from one source.
- **Expected:** 25-40 bp over about 5 sessions, 3-6 a day, auctions. **Data:** have. **Priority:** B: needs new sources so as not to repeat EV157.

## 5. Part 3: from many small effects to one book

**Constraint.** Our price vendor's terms may not allow training machine-learning models on its data. This is unresolved, and I have not read the terms. So there are two designs. They share everything except how the weights are set; the second fits nothing.

### 5.1 What both designs share

**Two decisions a day, both filled in auctions.**

| Book | Decision | In | Out | Cost, with hedge |
|---|---|---|---|---|
| Day | 09:25 | opening auction | closing auction, same day | about 4.8 bp |
| Night | 15:40 | closing auction | next opening auction | about 3-5 bp |

- If the night score agrees with an open day position, it stays open and saves two auctions. The same holds in the morning.
- A third decision at 10:30 for events only (FT4, FT15), out at the close, is added later if the first two work.

**Return to predict.** The stock's return over the leg, less beta times its sector ETF, divided by the stock's own volatility for that leg (`sig_id`, `sig_on`), cut at plus or minus 3.

**Inputs: every effect, not the good ones.** We have already seen 2018-2021 for every round-3 thesis, so picking winners would spoil the judging years.
- Take the **main variant of all 323 theses** (bold in the results file). These were fixed before results. Drop only what cannot be known at 09:25 or 15:40.
- Express each as a signal per stock and day: sign times strength between -1 and 1, zero when silent. Events fade: halved every session, gone after 5.
- Add the new features of this file as signals with their stated sign.
- Group signals into about 12 clusters by mechanism: results, other company news, analysts, insiders and holders, linked firms, gap, day reversal, night/day habit, attention and retail, shorting, calendar, market state.

**Trading.** $1M gross at most, 40-80 names, $12,500-25,000 each, under 5% of the auction's volume. Sector and beta neutral. Trade a name only if its expected edge exceeds 1.5 times its own cost. At most 20% of the day's risk from one cluster. On stress days the count of names stays the same, so crash days cannot dominate.

**Periods.** 2011: look-backs. 2012-2017: every choice. 2018-2021: judged once, after the design is frozen in a file. 2022-2023: one final check, reported with and without the 17 trades already checked there. 2024-2026 stays sealed.

**Guards against fooling ourselves.**
1. The look-ahead test on every signal, then on the final score.
2. Signals shuffled among names within the day: must earn nothing. Signals delayed by one session: should earn clearly less.
3. Twenty random signals added: their weight or influence shows the noise level.
4. A diary of every configuration tried on 2012-2017, 30 at most; the Sharpe ratio is reported with a correction for that count.
5. The choice must sit in a flat region: neighbouring settings within 20%.
6. Report by day, not only by dollar; without the best 10 days; by year, size group and side; with costs 50% higher.
7. Benchmark: the best single thesis and the equal-weight score. The complex design has to beat the simple one.

**Pass mark, set now.** On 2018-2021: gross at least 1.5 times modelled cost, positive net in at least 3 of 4 years, net Sharpe over 1 after leaving out the best 10 days.

**Size of the prize.** Day-leg residual volatility is roughly 1.5-1.8%. A correlation of 0.015 between score and return, and trading the outer 10%, gives about 0.015 x 1.75 x 170 bp = 4.5 bp. That only covers the cost. Profit must come from events, where the expected move is several times larger, and from netting. A correlation of 0.025 gives about 7.5 bp. These are assumptions, not findings.

### 5.2 Design 1: one trained model

- **Stage 1, prior.** For each signal, the average scaled return on the training years, shrunk to its cluster's average: with n sessions of data and k = 250, weight n / (n + k). This turns signals into 12 cluster forecasts.
- **Stage 2, model.** Inputs: the 12 cluster forecasts plus about 25 states (size, spread estimate, volatility, retail share, tightness, digest speed, VIX, reason share, edge weather, days since results). Two candidates: ridge on forecasts and their products with five states; and small boosted trees (depth 3, at least 2,000 rows per leaf, forecasts only allowed to push up).
- **Weights of rows.** Each session counts the same; within it, rows weigh by what we could trade.
- **Retraining.** Once a year on all earlier years, with a gap of 10 sessions. Choosing: train to 2014, 2015, 2016 and predict the year after. Judging: train to 2017, 2018, 2019, 2020 and predict the year after, settings frozen.
- **Forecast to trade.** Rescale so that predicted and realised averages match on the training years, then apply the common trading rule.
- **Work.** About 2,000 names x 2,500 sessions x 100 columns, 2 GB as 32-bit numbers, read a year at a time. Training takes minutes; most work is turning 323 rules into signals.

### 5.3 Design 2: no fitted model

- **Score.** Within each cluster take the average of the active signals, so four versions of one idea count once. Then add the clusters.
- **Version 2a, equal weight.** Each signal is scaled by the stock's volatility, each cluster counts the same. Direction comes from the story, never from the data. Nothing is estimated from returns.
- **Version 2b, weights written down.** Each cluster gets an expected edge in bp and a holding time, written in a file with a reason before 2018-2021 is run. My proposal, on purpose rounded and about half of what round 3 showed:

| Cluster | Edge, bp | Fades by half after |
|---|---|---|
| Insiders and holders | 15 | 3 sessions |
| Results, outlook, dividends | 12 | 1 session |
| Linked firms' news | 10 | 1 day leg |
| Analysts, small companies | 10 | 1 day leg |
| Analysts, large companies | 2 | 1 day leg |
| Other company news, text | 8 | 1 session |
| Opening gap without news, faded | 6 | 1 day leg |
| Attention and retail | 5 | 1 day leg |
| Borrow and shorting | 4 | 1 day leg |
| Day's residual without news, reversed | 3 | 1 night |
| Night and day habit | 2 | 1 leg |
| Calendar | 5 on its dates | 1 leg |

- These figures were written with 2012-2021 in view, so 2018-2021 judges 2b less strictly than 2a. The clean test of 2b is 2022-2023.
- **Conditions are hand-made splits, at most five:** news or not, three size groups, spread over 1.5 times normal (no trade), edge weather for reversals only, scheduled results within two sessions (reversals off).
- **Trade when** the summed edge exceeds 1.5 times the name's cost. Size by edge over volatility, capped.
- **Yearly review, no refit.** A cluster is halved after two losing years by a rule fixed now.

### 5.4 What Design 2 loses

- **Better weights: roughly 10-25% of the Sharpe ratio before errors.** If clusters are independent and their strengths vary by a factor c around the mean, equal weights keep 1 / sqrt(1 + c^2) of the best possible: 89% for c = 0.5, 78% for c = 0.8. Much of that is theory, as fitted weights are noisy with so few independent years. 2b should recover part of it.
- **Interactions** we did not think of, such as "reversal fails when peers moved and retail is absent". This is the real loss, and it is largest for FT38.
- **Double counting:** averaging within clusters is a blunt fix.
- **Learned text (FT2) and the fitted gap (FT1b).** Dictionaries and the table of averages remain.
- **Gained:** no licence question, no retraining, an explanation for each trade, fewer ways to fool ourselves.

**Order of work:** build the signals, run 2a, then 2b, then Design 1 only if the terms allow it. Design 1 must beat 2b by 0.3 of net Sharpe on 2018-2021 to be worth it.

**The licence question reaches further.** FT1b, FT2, the fitted version of FT33 and the last two variants of FT38 fit models to vendor prices, and so does the existing daily Strategy 1. Averages, volatilities and betas (FT1a, FT15, 2b) are plain statistics, but whether the terms see it so is for the owner to ask.

## 6. Part C: data worth getting, options apart

| Order | Data | Why, and for which theses | Source and history | Smallest useful extract |
|---|---|---|---|---|
| 1 | **Quotes around events** (we already have access) | true cost and timing for FT33, FT8, FT4; checks FT25 | vendor's quote files | events only, 30 minutes before to 120 after, per minute; a few GB kept, long streaming |
| 2 | **Point-in-time estimates** | clean surprise for FT1, FT3, all results trades; today's number is the latest version | institutional vendors; ask for snapshots, not history as restated | mean, count and date before each release, 2,000 names |
| 3 | **Closing and opening imbalance messages** | auction theses of the other files; night book at 15:50; fill risk in Design 1 and 2 | [NYSE from mid-2008](https://www.nyse.com/publicdocs/nyse/data/TAQ_NYSE_Order_Imbalance_QRC.pdf); [Databento](https://databento.com/datasets/XNYS.PILLAR) NYSE from May 2018, [Nasdaq from 2018](https://databento.com/docs/datasets/xnas-itch) | one row per name at 09:25, 15:50, 15:55, 15:59 |
| 4 | **Borrow fee and availability** | FT22 directly; which shorts are possible at all | [S&P Global](https://cdn.ihsmarkit.com/www/pdf/0222/123858273_0122_VL_FS_SecuritiesFinanceforthebuyside_Factsheet_U3.pdf) from 2006, [FIS](https://www.library.hbs.edu/databases-cases-and-more/datasets/fis-global-securities-short-side-market-data) from 2005; [broker-based archive](https://quantrocket.com/blog/borrow-fees-alpha) from 2018 | daily fee and shares, 2,000 names: under 1 GB |
| 5 | **Index, rate, oil and gold futures, minute bars** | fair value at 09:25, hedging at night, FT1 | [Databento from June 2010](https://databento.com/blog/CME-history-extended-to-2010) | five contracts, minute bars: well under 1 GB |
| 6 | **Call transcripts with start times** | FT4 (who said what), FT5 | [API Ninjas](https://api-ninjas.com/apis/earningscalltranscript) states 2005 on for many companies; others vary | 2,000 names, 2012 on: about 80,000 texts |
| 7 | **Members of S&P 400, 600, Nasdaq-100, Russell** | index theses; today only the S&P 500 is known | [Siblis](https://siblisresearch.com/data/historical-component-changes/), S&P, FTSE Russell | changes with announcement dates |
| 8 | **ETF shares outstanding** | creations as flow; FT31 | [our price vendor's partner feed](https://massive.com/docs/rest/partners/etf-global/fundflows) from April 2017; earlier elsewhere | daily, 300 equity ETFs |
| 9 | **Halts and pauses** | F45 could only guess them; safety for every fill | exchanges' archives; I could not confirm their depth | start, end, reason |

- Before buying anything, check three points with the seller: point-in-time or restated, exact start date by table, and whether models may be trained on it.
- **Free extensions of what we hold:** defence contracts for 2022-2023, Wikipedia for ranks 1001-2000, Form 4 footnotes as a table, exact 13F times after mid-2013.
- I would buy 4 and 5 first, and ask for a price on 2 and 3. Item 1 costs only computing time.

## 7. Possible faults in round 3

1. **Insider purchases (F104, F137, F138, F140, F184) include purchases that were no market orders.** Notes on 3-7% a year of the 26,733 events mention an offering, placement or subscription, and on 3-6% dividend reinvestment, an employee plan or an automatic purchase; the shares can overlap, and a mention is not proof. Worth cleaning before live use.
2. **EV55's surprise uses the latest stored estimate.** Its best control (+26 bp) may partly know the future. FT3 repeats it with point-in-time figures.
3. **Rules on pre-market activity** compare unlike years (lesson 7).
4. **Some variants hardly fired:** in F147 (EV143) 13, 71 and 76 trades, in F185 (EV158) two FOMC and two CPI days. Those variants count as untested, not as failed.
5. **Reopening prints** cover market-wide halts and 22 August 2013, not single-stock pauses. F45 knew this; nobody should use them as a halt flag.

## 8. Table

Expected and cost in bp per trade, both guesses made before any test. A cost of 5 means auctions at both ends with a hedge.

| Id | Title | Part | Priority | Data | Expected / cost | Parent |
|---|---|---|---|---|---|---|
| FT1 | What should the open have been? | A | A | release parser, 8-K reader | 15-30 / 13-20 | EV55, LL25 |
| FT2 | A reader trained on reactions | A | A | have; fits a model | 10-25 / 10-18 | EV82, EV22 |
| FT3 | Reported against the company's own outlook | A | A | release parser | 20-35 / 5 | EV55 |
| FT4 | The call clock | A | A | release parser | 10-20 / 6-10 | EV59 |
| FT5 | Next year, not last quarter | A | B | release parser | 15-30 / 5 | EV39, EV59 |
| FT6 | What the release leaves out | A | B | release parser | 20-40 / 5-13 | EV75 |
| FT7 | New sentences in the release | A | B | release parser | 10-20 / 5 | EV74 |
| FT8 | The first time a company says it | A | A | 8-K reader | 25-60 / 5-15 | EV81 |
| FT9 | Outlook statements buried in other filings | A | B | 8-K reader | 10-25 / 5-15 | EV39 |
| FT10 | Named in somebody else's filing | A | A | 8-K reader, name matcher | 15-40 / 6-20 | EV154 |
| FT11 | In the text, not in the tags | A | B | name matcher | 5-15 / 8-15 | EV26 |
| FT12 | Bursting words | A | A | word counts | 10-30 / 6-15 | LL12, F67 |
| FT13 | Breaking or prepared | A | C | have to 2019 | 5-15 / 6-12 | EV3, EV47 |
| FT14 | The crowded minute | A | B | have | adds 5-15 / 5 | EV68 |
| FT15 | Slow digesters | A | A | have | 10-25 / 7-15 | LL4 |
| FT16 | A stock picker crosses 5% | A | A | have | 15-35 / 5-18 | EV99 |
| FT17 | The evening the 13Fs arrive | A | B | have | 15-30 / 5 | new |
| FT18 | Exercise and keep | A | B | have | 8-20 / 5-15 | EV110 |
| FT19 | Insiders took part in the offering | A | C | footnotes | 20-50 / 5 | EV31 |
| FT20 | Fresh plans | A | B | footnotes | 10-25 / 5-11 | EV117 |
| FT21 | Shorting that retail buying does not explain | A | B | have | 3-7 / 5 | F43, F89 |
| FT22 | Rented by the day | A | A | composite; fees to buy | 8-20 / 5 | TS87 |
| FT23 | The 17:00 contract list | A | B | have to 2021 | 10-20 / 5 | EV40 |
| FT24 | The preferred speaks first | A | B | raw daily bars | 10-25 / 5 | new |
| FT25 | Wider than usual, and nobody says why | A | B | spread estimate | 4-10 / 2-5 | TS64, TS83 |
| FT26 | How many of today's moves have a reason? | A | B | have | 6-9 / 5-8 | LL78, LL51 |
| FT27 | The broker's evening inventory | A | C | have | 3-8 / 5-8 | new |
| FT28 | Readers before buyers | A | B | have, ranks 1-1000 | 6-15 / 5 | FL26, EV21 |
| FT29 | Patent Tuesday | A | C | have | 3-8 / 5 | new |
| FT30 | The weekly recall report | A | C | have | 10-30 / 5 | EV152 |
| FT31 | Bears and bulls in leveraged funds | A | C | raw daily bars | 5-12 / 2.4 | TS22, FL20 |
| FT32 | Big fallers without a reason | B | A | have | 25-45 / 10-17 | TS60 |
| FT33 | Enter when the spread is back to normal | B | A | spread estimate | saves 5-10 of cost | EV12, F6 |
| FT34 | Edge weather | B | A | have | 8-12 / 3 | LL71, LL55 |
| FT35 | Events the stock's traders have not noticed | B | B | have | 10-20 / 7-12 | EV12 |
| FT36 | Peers that did not trade before the bell | B | B | have | 10-20 / 5 | LL33 |
| FT37 | Industry laggards, night leg only | B | B | have | 2-5 / 3-5 | LL12 |
| FT38 | One classifier for shocks | B | B | have | 8-15 / 6-9 | LL51, TS46 |
| FT39 | Two decisions a day, all effects in one score | B | A | have | 4-8 / 2.4-4.8 | all 323 |
| FT40 | A ledger of evidence per stock | B | B | have | 25-40 / 5 | EV157 |

Counts: 40 theses. Part A 31 (10 A, 15 B, 6 C), part B 9 (4 A, 5 B). Section 2 lists the features, section 6 the data.

## 9. Test these ten first, in order

1. **FT4** The call clock: the strongest parent, cheaper hours.
2. **FT3** Against the company's own outlook: repairs a doubtful round-3 result with point-in-time numbers.
3. **FT39** Two decisions a day: start with the equal-weight version; it needs no new data.
4. **FT8** The first time a company says it: hard events, exact minute.
5. **FT1** What should the open have been: uses the parsers of 2 and 4, table version first.
6. **FT15** Slow digesters: could improve every event trade.
7. **FT16** A stock picker crosses 5%: ready to run.
8. **FT22** Rented by the day: daily breadth at auction cost.
9. **FT32** Big fallers without a reason: ready to run.
10. **FT12** Bursting words: the most original, so the least certain.

FT34 and FT33 come next. The release parser is the first thing to build: FT3, FT4 and FT1 need it, FT5-FT7 follow.

## 10. Overlap with the other files

Matched by title only; compare the rules before coding and test the shared idea once.

| Here | Other files |
|---|---|
| FT4 | NE1-NE8, LK50, LK51 |
| FT5, FT6, FT7 | NE14, NE17, NE53 |
| FT10, FT11 | NE55, LK7, LK8 |
| FT14 | NE21, LK44, PF17 |
| FT15 | LK40 |
| FT17 | LK35 |
| FT20 | NE31 |
| FT23, FT30 | LK30, LK29 |
| FT32 | PF45 |
| FT33 | PF58 |
| FT34 | PF6 |
| FT36 | LK47, NE11 |
| FT39 | NE37, PF36-PF38, CF34, CF35 |
