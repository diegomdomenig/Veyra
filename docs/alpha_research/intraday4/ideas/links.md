# Round 4 ideas: links between companies, analysts, and cross-asset moves

*2026-12-22. Lens LK. Ideas only: no statistic on returns was computed for this file. Numbers of round 3 are gross bp a trade on 2012-2021 from the ledger; counts of events and coverage were taken from the data for 2012-2021. Expected values are guesses anchored on the parent.*

**What I know that I should not use.** The session notes and commit titles visible to me say that nine of the first 13 checked trades held on 2022-2023, two of the next five, and that a book of them had a high Sharpe ratio. They do not say which. No idea or priority here rests on that.

## Lessons

1. **The link is not the edge; a dated event plus a night to travel is.** Peers of overnight events earn 12-22 bp from the opening auction (F67). The same peers after an intraday price shock earn 1-2 (F48, F49, F51). So new sources with a clear overnight date (foreign reporters, guidance, named partners) should beat better lead-lag estimation.
2. **"Has not reacted yet" is real.** In three families the peers that had already moved earned about zero (F67 0.8, F146 0.3, F48 0.3) while the quiet ones drifted. This control worked everywhere. What we have never asked is *why* a peer is quiet: nobody looked, or somebody looked and saw nothing. Pre-market prints, mentions and options can tell.
3. **Hidden links beat obvious ones, as far as we can see.** Suppliers outside the customer's industry did best (57 bp in 3 sessions), peers covered by the same broker did better than all peers when an industry leader was called (39 against 14 to the next close; the holds differ), and names mentioned together in the news did worst (2). Everyone can see the last kind.
4. **Ownership and flow links carried nothing.** Common holders after a crash, common owners, retail themes, offerings in the industry, ETF flow to members: 0-2 bp. I add no thesis on shared ETFs, and shared holders only as a dated disclosure (LK35). Links work when they carry information.
5. **Two controls did better than the idea.** Unexplained jumps on heavy volume, meant to come back, went on by 41 bp (F75 control); large unexplained day moves went on overnight (F15 TS90), while moderate ones come back before the close (F62). "No news" has two meanings: nothing happened, or it is not public yet. Size, volume, silent analysts and quiet peers may separate them.
6. **What a screen can read is priced; what it cannot is late.** Filings without a story 43 bp to the next close, with one 1. Changes hidden in a story 65 in 3 sessions, ordinary target changes 3-8. This argues for reading text: call times, partners' names, comments without a rating.
7. **Macro moves alone gave nothing at speed.** The exceptions are slow instruments: funds of illiquid bonds.
8. **Costs decide the form.** Almost every rule below enters in the opening or closing auction. A link edge entered at 09:45 pays 13 bp; the same in an auction 4-5.

**The 2014-2017 analyst feed is thin.** Benzinga carried 24 broker-days with five or more target changes in 2017 and 1,753 in 2020. Any analyst thesis must be read by year, and "chosen on 2012-2017" rests mostly on 2012-2013.

## Conventions used in every block

- **Universe** the monthly top 2,000. **Hedge** the sector ETF at beta, in the same auction, unless stated. **Residual** = return less beta x hedge.
- **Overnight event** = accepted or published 16:00-09:24. **Opening auction** orders are decided at 09:25, **closing auction** orders at 15:40.
- **Implied move** = source's residual move x link weight x past sensitivity of the pair. **Quiet** = no article, 8-K or results of its own since the previous 16:00, not reporting within one session.
- **Link tables** are dated by the day they became known and used from the next session.
- **Placebo for every link thesis**, besides the control named: companies that use the same filing agent (first ten digits of the accession number). It is a real, dense link with no economic content, so it must earn nothing. That is the only use I see for it.
- **Choice and judgement:** any weight or cut-off is chosen on 2012-2017 and judged on 2018-2021. Four variants, one control.

## Part A. New theses

### A1. New links: who else is affected

#### LK1 · The analysts' own coverage lists as the link, for overnight reports
- **Story:** The people who carry a read-across from one company to the next are the analysts who cover both. Where two companies share analysts but not an industry code, the note on the second is written hours or days later, and nobody else is looking.
- **From:** F146 EV130: calls on industry leaders moved peers covered by the same broker 38.8 bp in 3 sessions against 14.1 to the next close for all peers; the coverage graph itself (LL38) was written in round 3 and never built. Paper: Ali and Hirshleifer 2020 (shared coverage absorbs most other link effects, monthly).
- **Rule:** Graph, rebuilt monthly from the 24 months before: pairs named in analyst items by at least 2 common brokers, weight = common brokers / square root of the product of each firm's broker count. Reporter: results 8-K accepted 16:00-09:24, pre-market residual move at 09:25 of 1.5 daily sigma or more. Linked names of ranks 301-2000 without news, whose own pre-market move is under a third of the implied one. Decide 09:25, enter in the opening auction, exit in the closing auction, sector hedge. **Pairs that are already text peers (TNIC) are left out**, so these are other trades than LL25.
- **Variants and control:** (1) main; (2) next close; (3) 3 sessions; (4) at least 3 common brokers. Control: names matched on size and sector that share no broker with the reporter.
- **Expected:** 12-20 bp against 4.5; 10-20 trades a day in season. Strongest where the linked name has 1-4 brokers. Refuted if the matched names without a common broker earn half as much or more.
- **Data:** To build: name x broker x month table from the analyst items we hold (12,700-22,400 name-broker pairs a year on 3,400-4,300 names; the parser exists in `_ratings.py`).
- **Priority:** A, best single result of my round-3 families, on a graph nobody has built.

#### LK2 · Only the links that no industry list shows
- **Story:** A pair in the same industry is on every sympathy screen. A pair that shares analysts, a customer, a technology or a country but not an industry is on none, so it should be the slowest.
- **From:** Surprise in F69: out-of-industry suppliers earned 57.3 bp against 52.4 for all; in F67 correlated names earned less (5.1) than text peers (7.5).
- **Rule:** All links from coverage, customer, patent and named-in-filing graphs where the two firms differ in two-digit SIC and are not text peers. Any clear overnight event of the source (results, guidance, takeover, FDA) with a 2-sigma pre-market residual move. Opening auction to closing auction; the target quiet as in LK1.
- **Variants and control:** (1) all such links; (2) 3 sessions; (3) source larger than the target by 3x; (4) at least two of the four graphs. Control: same-industry pairs of the same graphs on the same mornings (should earn less).
- **Expected:** 10-20 bp against 4.5, 3-8 trades a day. Refuted if the obvious same-industry pairs earn more per trade.
- **Data:** Have the graphs except coverage (LK1).
- **Priority:** A, states a testable ordering (hidden links beat obvious ones), which also tells us where to look next.

#### LK3 · Count the independent graphs that agree on a link
- **Story:** Each graph is noisy in its own way. A pair that text, coverage, co-mention, return correlation and patents all connect is a real pair; a pair in one graph only is often an accident.
- **From:** F70 EV150: every single graph worked a little (2.1 to 6.4 bp to the close), none well. They were tested one at a time.
- **Rule:** For each source event of F70's list that arrives overnight, score a target by how many of five graphs hold the pair in their top 15 (all known the month before). Trade scores of 3 or more in the opening auction, exit at the close.
- **Variants and control:** (1) score 3+; (2) score 4+; (3) score 3+, next close; (4) implied move weighted by the score. Control: score of exactly 1.
- **Expected:** 10-15 bp against 4.5 where the parent had 6.4 against 13.6. Must rise with the score; flat across scores refutes it.
- **Data:** Have; coverage graph to build.
- **Priority:** A, costs one table and improves every other link thesis.

#### LK4 · Trouble at one company, the same director on another board
- **Story:** A restatement, an auditor's exit or a probe says something about the people who signed the accounts. The other companies where the same directors sit are linked by name in Form 4 filings, but no screen shows it.
- **From:** New. Papers: Kang 2008 and Fich and Shivdasani 2007 on reputation spillovers through shared directors (from memory).
- **Rule:** People graph: directors and officers (not 10% owners) who filed Form 3, 4 or 5 for two or more issuers in the past 24 months. Event: 8-K 4.02 or 4.01 with disagreement, 5.05, a first probe or short-seller report, with a residual fall of 2 sigma. Short the linked companies without news: closing auction of that day if known by 15:35, else the next opening auction; 5 sessions; sector hedge.
- **Variants and control:** (1) all; (2) shared person on the audit side or CFO; (3) 2 sessions; (4) linked name in ranks 1001-2000. Control: the troubled firm's text peers with no shared person.
- **Expected:** 20-40 bp against 6; about 1,500-2,500 trades in ten years (589 non-reliance items, 1,661 auditor changes, 7,000-8,000 linked pairs a year). Refuted if peers without a shared person fall as much.
- **Data:** Have (`insider_owners`: about 4,500-5,200 people a year with two or more issuers).
- **Priority:** B, clean story, unused data, thin events.

#### LK5 · A corporate action travels through shared directors
- **Story:** Boards copy decisions of other boards their members sit on. After a well-received first dividend, large buyback or split, the director's other companies are more likely to do the same within months, and the market does not price the odds.
- **From:** New for us; F114 and F113 show what the action is worth when it comes (raises 28.8 to the close, buybacks with results 41). Recent work on mandatory director retirements supports the channel.
- **Rule:** Event: first dividend, first buyback of 5% or more, or forward split, with a 1-sigma positive reaction. Candidates: board-linked firms with net cash and no such programme. Long from the closing auction of the event day to 1 session after their next results.
- **Variants and control:** (1) buybacks; (2) dividends; (3) either, two shared directors; (4) hold to the results only. Control: linked firms that already have the programme.
- **Expected:** 20-50 bp over 2-8 weeks; slow and noisy, so mostly a daily feature.
- **Data:** Have.
- **Priority:** C, horizon is outside the intraday track; better as a feature for the daily library.

#### LK6 · An executive leaves for another listed company
- **Story:** When a senior officer of a strong company turns up at a smaller one, the hirer gets a vote of confidence from someone with better information, and the loser may have a problem. The 8-K of each names only its own side; the link is the person.
- **From:** F111: departures drift (short after an abrupt exit: 73 bp in 3 sessions). What was not used: where the person goes.
- **Rule:** A first Form 3 or an 8-K 5.02 at company B by a person who was an officer of listed company A in the last 24 months. Long B if A is larger and beat its sector over a year. Enter at the next auction after acceptance, 3 sessions.
- **Variants and control:** (1) long B; (2) CEO, CFO, COO only; (3) short A when the exit was not announced before; (4) 10 sessions. Control: hires with no listed past.
- **Expected:** 15-30 bp against 6; perhaps 150-250 events a year. Refuted if hires without a listed past do as well.
- **Data:** Have (`insider_owners`, 75,600 items 5.02).
- **Priority:** B, new use of the owner table; sign follows from the story.

#### LK7 · The press release names another listed company
- **Story:** A quarter of the press releases attached to 8-Ks name another listed company: a customer, a partner, a supplier, a licensee. For the small side of the pair it is news, and nobody files it under its ticker.
- **From:** New. EV154 and LL116 wanted a language model for this. A dictionary of company names is enough: in the first quarter of 2016, 595 of 2,876 exhibits named another listed company.
- **Rule:** Exhibit accepted at T; match against the dated name table (`name_index`, names of two words or more, with a stop list for banks, exchanges, index providers and phrases that are also company names). The named firm is smaller than the filer, or the filer's residual move is 2 sigma. Trade the named firm in the direction of the filer's move at T+5 minutes if in session, else in the opening auction; exit at the close.
- **Variants and control:** (1) all; (2) next close; (3) filer 5x larger; (4) first time the pair appears in 24 months. Control: exhibits naming only banks, advisers and exchanges.
- **Expected:** 8-15 bp against 4.5 at the open and 9-13 in session; about 2,000 pairs a year before filters. Refuted if repeated pairs do as well as first-time pairs.
- **Data:** Have the exhibits (about 11,000 a year); to build: the matcher and stop list (hours).
- **Priority:** A, turns 100,000 unread documents into dated links without a paid model.

#### LK8 · Named in the story, missing from the tags
- **Story:** News terminals and retail apps route stories by ticker tag. A company discussed in the body but not tagged reaches its holders by hand.
- **From:** EV26 (never run, needed a model). Counted: 487 of 4,627 single-ticker stories with a body name another listed firm in one quarter.
- **Rule:** Single-ticker story whose tagged stock moves 1.5 sigma in the 15 minutes after it, or gaps on it; body names a firm outside the tags in the first 2,000 characters. Trade the untagged name in the tagged one's direction, or against it where the learned pair sign (F68) is negative with t over 2. In session at +15 minutes, otherwise in the auction; to the close.
- **Variants and control:** (1) all; (2) ranks 1001-2000; (3) rivals by learned sign only; (4) next close. Control: the same for names that are tagged.
- **Expected:** 6-12 bp against 4.5-13; roughly 1,500 pairs a year. Drop stories revised over 30 minutes later: the body is the latest version.
- **Data:** Have; matcher shared with LK7.
- **Priority:** B, same tool, weaker source than the company's own words, and body timing is less certain.

#### LK9 · Same foreign market, different industry
- **Story:** When a company with a third of its sales in China warns about China, chip makers, sportswear and elevators are all affected. Analysts are organised by industry, so the read-across between industries is late.
- **From:** New; LL100-type cross-asset theses had no company exposure. Data: revenue by country from XBRL, 100 China disclosers in 2012 and about 200 a year from 2014.
- **Rule:** Exposure = country share of revenue in the last annual report (China, Germany, Japan, Brazil, Mexico, UK, Europe as a block). Event: evening or morning report of a firm with 20% or more in the country, whose release text names the country 3 times or more, and a 2-sigma pre-market fall or rise. Trade firms with 20%+ in the same country, another two-digit SIC and no news. Opening auction to close, sector hedge.
- **Variants and control:** (1) China; (2) all countries; (3) next close; (4) at least two such reporters the same morning. Control: firms of the target's industry with no sales there.
- **Expected:** 10-20 bp against 4.5; perhaps 300-600 trades a year. Strongest in 2015-16, 2018-19 and 2020, so it must also show outside them. Refuted if the unexposed industry mates move alike.
- **Data:** Have (`fsds/segments`), member names to normalise.
- **Priority:** A, a link type with real economic content that we have never used, from free data.

#### LK10 · A pure player reports, the conglomerate's segment is repriced late
- **Story:** A diversified company moves on its main business. News on its second segment has to be added up by someone, and few do it in the first hour.
- **From:** LL41 used return-based weights and was never run. Paper: Cohen and Lou 2012, monthly. We have reported segment revenue for about 1,250-1,350 firms a year with two or more segments.
- **Rule:** Map each segment to pure players by its name and the text peers of the firm that match no other segment. Implied move = segment share x average residual move of the segment's reporters this evening or morning. Trade the conglomerate when the implied move is 0.4 daily sigma or more and its own pre-market move under a third of it. Opening auction to close.
- **Variants and control:** (1) main; (2) next close; (3) segment under half of revenue; (4) at the close of the day, to the next close. Control: single-segment firms with the same implied move.
- **Expected:** 6-12 bp against 4 (large names, cheap). Refuted if single-segment firms close the gap as slowly.
- **Data:** Have segments; mapping to build (medium).
- **Priority:** B, documented slowly; the mapping is the work.

#### LK11 · The segment table in the 10-Q arrives after the headline
- **Story:** The press release gives group numbers. The 10-Q, often a day or more later, shows that one segment grew 20% or shrank. Pure players in that segment are the ones it concerns, and the filing makes no headline.
- **From:** New; F129 looked only at the filer's own reaction.
- **Rule:** 10-Q or 10-K accepted at T; segment revenue growth less the same segment's growth a quarter earlier, ranked against its own history. Trade the segment's text-matched pure players that have not reported yet this season, direction of the surprise, next auction, 3 sessions.
- **Variants and control:** (1) outer tenths; (2) filer 3x larger; (3) hold to the pure player's own report; (4) next close. Control: pure players that have already reported.
- **Expected:** 5-15 bp against 5; 10-Qs carry reported numbers that specialists do read. Refuted if firms that already reported react too.
- **Data:** Have (segments with `accepted`).
- **Priority:** C, slow, small, but nobody watches it.

#### LK12 · The customer industry reports, its suppliers have not
- **Story:** Input-output tables say which industries sell to which. When several truckers, builders or chip buyers report weak orders on one morning, the upstream industries hear it through sales weeks later.
- **From:** F69 showed the supplier direction is real (40-52 bp in 3 sessions) but rare, because named customer links are few (137-206 a year). Industry links cover everyone. Paper: Menzly and Ozbas 2010, monthly.
- **Rule:** BEA table known the year before. Downstream reading = mean residual reaction of at least 3 reporters in an industry since the last close. Upstream industries that sell 15% or more of output there; members quiet and not reporting within 2 sessions. Opening auction, 1 and 3 sessions, SPY-plus-sector hedge.
- **Variants and control:** (1) next close; (2) 3 sessions; (3) at least 5 reporters; (4) small upstream names. Control: industries that sell nothing to the reporters' industry.
- **Expected:** 5-12 bp against 5. Refuted if reversed links (upstream reports, downstream moves) work as well.
- **Data:** Have (`bea/io_links`).
- **Priority:** B, broad, cheap to build, but coarse.

#### LK13 · Rivals, partners and suppliers named in the 10-K
- **Story:** TNIC measures similar words. The 10-K's business section names actual rivals, key suppliers and partners, one direction at a time: a small firm names the giant; the giant does not name it.
- **From:** F67: a reporter larger than the peer gives 9.7 against 7.5 in the morning and 22.8 against 14.9 at the open. Named-by-the-small-one is a sharper version of that.
- **Rule:** Name matcher of LK7 on item 1 of every 10-K since 2004, with the class (competition, supplier, customer, licence) from the nearest heading or key word. Link holds from the acceptance for 15 months. Event of the named company overnight (results, guidance, FDA, takeover); target is the naming company. Rivals: with the learned sign; suppliers and customers: same direction. Opening auction to close.
- **Variants and control:** (1) all naming links that are not text peers; (2) competitors; (3) suppliers, customers, partners; (4) 3 sessions. Control: the reverse direction (the small one reports, the giant is traded).
- **Expected:** 10-20 bp against 4.5, 5-10 trades a day in season. Refuted if the reverse direction works as well.
- **Data:** Have the sections (2,800 a year); matcher to build.
- **Priority:** A, directed links are what our graphs lack.

#### LK14 · This quarter's story: releases that read alike
- **Story:** What matters for the next reporter is not what a company sells but what drives results now: freight cost, destocking, hospital staffing, cloud spending. Two firms telling the same story a quarter ago will tell it again.
- **From:** New. Our text graphs use the yearly 10-K and are up to 18 months old.
- **Rule:** TF-IDF of the exhibit text of each results 8-K, boilerplate and numbers removed. For tonight's reporter: the 10 firms whose latest release is most like tonight's text, outside its text-peer list, not reporting within 1 session. Trade with the reporter's pre-market move (1.5 sigma or more), opening auction to close.
- **Variants and control:** (1) main; (2) next close; (3) like the previous quarter's text of the reporter (tests timing); (4) nearest 3. Control: 10 nearest by 10-K text outside the TNIC list.
- **Expected:** 8-15 bp against 4.5. Refuted if last year's text does as well as tonight's.
- **Data:** Have (exhibits from 2004, accepted to the second); compute 1-2 hours, under 4 GB.
- **Priority:** A, a dynamic link, new here and rare in the literature.

#### LK15 · Technology neighbours of overnight reporters
- **Story:** Shared patents classes connect firms that sell different products. Investors who follow products miss it.
- **From:** LL42 (never run) used a text proxy. We hold patent classes and firm-to-firm citations with grant dates. Paper: Lee, Sun, Wang and Zhang 2019.
- **Rule:** Similarity = cosine of patent-class shares over 5 years, plus citations in the last 3. Source: reporter with R&D over 5% of sales and a 2-sigma pre-market move. Targets: 10 nearest outside its industry and text peers. Opening auction, to close and 3 sessions.
- **Variants and control:** (1) close; (2) 3 sessions; (3) target that cites the source; (4) guidance and product news only. Control: nearest by citations the wrong way round.
- **Expected:** 5-12 bp against 4.5. Strongest in small technology and medical device names.
- **Data:** Have to 2024.
- **Priority:** B, published slowly; intraday version untested.

#### LK16 · New links are the least known
- **Story:** The first time a supplier discloses a customer, or two firms enter each other's text neighbourhood, holders have not yet adapted. Old links are in everybody's spreadsheet.
- **From:** New: no round-3 family looked at the age of a link.
- **Rule:** Age of the link in its graph (customer, TNIC, coverage, co-mention). Overnight events of the source as in LK3; compare links in their first 12 months with links older than 3 years. Trade the young ones, opening auction to close.
- **Variants and control:** (1) young links, all graphs; (2) young customer links, 3 sessions; (3) young coverage links; (4) next close. Control: links older than 3 years.
- **Expected:** +3-6 bp over the parent's edge; a modifier that must be monotone in age.
- **Data:** Have.
- **Priority:** B, cheap modifier with a reason written in advance.

#### LK17 · The second ring moves a day later
- **Story:** A strong event moves the source at once and its peers in hours. The peers' own peers, which are not peers of the source, get it when the peers have moved.
- **From:** F70: text peers 6.4 to the close and 10.0 to the next close, so the wave is still travelling after one day.
- **Rule:** Day 0: source event, 3 sigma. Second ring = names within the top 10 of at least 3 first-ring names that moved with the source, and not in the source's top 50. At 15:40 of day 0: buy or sell in the closing auction, next close.
- **Variants and control:** (1) next close; (2) next open; (3) 3 sessions; (4) sources of ranks 1-300. Control: names in the source's industry in no ring.
- **Expected:** 3-7 bp against 3; many trades, so t is not the problem, size is.
- **Data:** Have.
- **Priority:** B, auction to auction, so a small edge can live.

#### LK18 · Foreign companies report before New York wakes up
- **Story:** Nokia, ASML, TSMC, Novartis, SAP or BHP report at 01:00-07:00 New York time. Their US peers open hours later with little pre-market trading, and US desks see the note at breakfast.
- **From:** F67 shows the peer effect needs a dated public event and a night to travel. All foreign sources were outside our universe, so the biggest reporters in chips, pharma, mining and autos were missing.
- **Rule:** Source: about 150 liquid ADRs and foreign listings with a Benzinga results or guidance item since 16:00 and a 2-sigma pre-market move at 09:25 on 5 times normal pre-market volume. Targets: US names linked by co-mention and coverage graphs (both hold ADR tickers), quiet. Opening auction to close.
- **Variants and control:** (1) main; (2) next close; (3) source 5x larger; (4) sector ETF as the traded leg. Control: ADR moves without a company item (currency or home market).
- **Expected:** 10-18 bp against 4.5; 42,900 stories tag 47 checked ADRs in 2012-2021, perhaps 300-500 clear events a year. Refuted if ADR moves without news do as well.
- **Data:** To build: minute bars of about 150 more tickers from the feed we already pay for (my estimate: 2 GB for 2012-2021).
- **Priority:** A, new events at no extra licence, same mechanism as our best family, trades never seen before.

#### LK19 · Speakers at the same conference
- **Story:** At a broker's conference ten firms of one industry speak on one day. The first says orders slowed; the others are still to speak.
- **From:** New. Paper: Green, Jame, Markov and Subasi 2014 (host brokers' later calls carry more).
- **Rule:** Line-up from 7.01 exhibits and headlines naming the same conference and day. A speaker's 1.5-sigma move within 60 minutes of its slot: trade the later speakers of the same industry in that direction until their slot.
- **Variants and control:** (1) to the slot; (2) to the close; (3) host broker's rating changes within 90 days followed 3 sessions. Control: same-industry firms not attending.
- **Expected:** 8-15 bp against 9; perhaps 200 events a year, and slot times are often missing.
- **Data:** To build: parser; coverage uneven (900-1,700 conference headlines a year, all types).
- **Priority:** C, too thin to test well with our news.

### A2. New things that travel along links, and what analysts do next

#### LK20 · Off-season warnings and raises reach the peers
- **Story:** Between seasons nobody expects news. A pre-announcement tells peers about a quarter that they themselves will report in weeks, and there is no peer-watch list open that day.
- **From:** F124 EV39 (the company itself: 35.5 to the next close). LL34, the peers, was written and never run.
- **Rule:** Guidance change outside the results release, accepted or published 16:00-09:24, 2-sigma pre-market move. Targets: coverage graph and text peers that have not guided this month. Opening auction, to the close and 3 sessions. In-session events: enter in the closing auction.
- **Variants and control:** (1) close; (2) 3 sessions; (3) cuts only; (4) in-session events, closing auction, next close. Control: peers that guided within 10 sessions.
- **Expected:** 12-20 bp against 4.5-5; 3,473 overnight parent events give 15,000-25,000 pairs.
- **Data:** Have.
- **Priority:** A, the strongest event type we have that was never sent through a graph.

#### LK21 · The broker changed twelve targets, not this one
- **Story:** An industry note changes many targets in one morning. The names the broker covers but left out get their update in the next days, or are read as unaffected; the reason given usually applies to them as well.
- **From:** F145: target changes on the name itself add little (3-8 bp). F146: calls on several firms this week did not beat single ones. What was never looked at: the covered name without a change.
- **Rule:** Before 09:25 a broker has changed 5 or more targets in one two-digit industry, at least 80% the same way. Targets: names of that industry on which it had an item in the last 12 months, untouched today, quiet. Opening auction with the batch, to the next close.
- **Variants and control:** (1) next close; (2) 3 sessions; (3) cuts only; (4) two brokers with batches in the industry within 2 sessions. Control: names of the industry that this broker does not cover.
- **Expected:** 8-15 bp against 4.5; 3,095 one-sided broker-days, but only 24-176 broker-days a year in 2014-2017 (the feed carried fewer targets then), so the choice window is thin.
- **Data:** Have; coverage list from LK1.
- **Priority:** B, good mechanism, uneven data.

#### LK22 · Next in the analyst's queue
- **Story:** An analyst who downgrades one name for an industry reason still rates its neighbours 'buy' with targets now close to the price. The next downgrades from the same desk are predictable.
- **From:** F146 EV130 (same-broker names 38.8 in 3 sessions) suggests the market waits for the desk. Paper: analysts take in linked news late (Ali and Hirshleifer 2020).
- **Rule:** After a downgrade by broker X, rank the other names X covers in the industry by (a) still rated buy, (b) upside to X's last target under 10%, (c) shared brokers with the downgraded firm. Short the top name or two of the queue from the next auction, 5 sessions; mirror for upgrades (hold-rated, target far above).
- **Variants and control:** (1) downgrades, 5 sessions; (2) upgrades; (3) 10 sessions; (4) downgraded firm not a leader (separates it from EV130). Control: the bottom of the same queue.
- **Expected:** 15-25 bp against 5; about 600-1,000 a year. Refuted if top and bottom of the queue fall alike. The hit rate (does X act within 20 days?) can be checked first without returns.
- **Data:** Have (`_ratings.py` keeps level and last target by broker).
- **Priority:** A, the first stage can be proven or killed without touching a return.

#### LK23 · Inside a batch of new coverage: the best against the worst
- **Story:** When a broker starts on 6-20 names at once, single launches carry little. The ranking inside the batch is the real opinion, and it is free of the industry call.
- **From:** F144 EV129: batches of five or more earned -5.7 as a group (control), single launches at hold or sell -67.6 on little-followed names.
- **Rule:** Batch of 5+ first-time items by one broker in one industry before 09:25. Long those at buy with the largest upside, short those at hold or sell, equal dollars. Opening auction, 3 sessions, pair hedge.
- **Variants and control:** (1) 3 sessions; (2) close; (3) short legs with 3 brokers or fewer; (4) 10 sessions. Control: long and short picked by the last month's return instead.
- **Expected:** 15-30 bp a side against 5.5; about 130 batches a year. Refuted if the edge sits in the industry leg.
- **Data:** Have.
- **Priority:** B, a neutral trade from events that looked worthless in the sum.

#### LK24 · Unanimity breaks
- **Story:** A stock that every broker rates buy has no seller in print. The first hold or sell gives holders the permission they needed; the tenth downgrade does not.
- **From:** F144: first hold or sell coverage on thinly covered names -67.6; brokers with under 5% sell ratings moved to sell 55.5 in 5 sessions; ordinary downgrades 3.5.
- **Rule:** Names with 3 or more known ratings, all buy, for 90 days. First downgrade to hold or sell known by 09:25. Short in the opening auction, 5 sessions, sector hedge.
- **Variants and control:** (1) 5 sessions; (2) close; (3) ranks 1001-2000; (4) mirror: first buy where all were hold or sell. Control: downgrades where opinion was already split.
- **Expected:** 20-35 bp against 5.5; perhaps 250-400 a year. Refuted if split-opinion downgrades do the same.
- **Data:** Have.
- **Priority:** A, one mechanism that explains three odd results at once.

#### LK25 · Analyst comments without a rating or a target
- **Story:** A comment such as 'checks point to weak orders' has no field for a screen to read: no rating, no target. It is slower to be traded than a downgrade.
- **From:** F145 EV128: changes hidden in a story, in session 65.1 in 3 sessions; F130: moves on filings without a story 42.9, with a story 0.9. Both say that what screens miss is priced late.
- **Rule:** The 25,818 single-ticker 'analyst color' items with no rating, target or initiation tag (17,061 in session, 7,396 before the open). Sign: the stock's residual move in the first 5 minutes, 1 sigma or more, confirmed by the balance of positive and negative words in the headline. Enter at +6 minutes, or in the auction for early items; to the close.
- **Variants and control:** (1) in session; (2) before the open; (3) ranks 501-2000; (4) next close. Control: items whose words and price disagree.
- **Expected:** 10-20 bp against 9 in session, 4.5 at the open. Counts fall from 3,000-5,200 a year to 1,000-1,600 after 2017.
- **Data:** Have.
- **Priority:** B, large unread set; quality of the items unknown.

#### LK26 · The broker defends the stock after a fall
- **Story:** After a 10% drop a holder wants to know whether the analyst has given up. A repeated buy with an unchanged or raised target within a day stops forced second thoughts; silence does not.
- **From:** New; EV80 looked at target echoes after results only.
- **Rule:** Residual fall of 3 sigma or more yesterday or overnight. By 09:25 the next day at least one covering broker repeats buy, and none has downgraded. Long, opening auction, 3 sessions.
- **Variants and control:** (1) 3 sessions; (2) close; (3) two or more brokers; (4) the broker did not cut its target. Control: equal falls with 3+ covering brokers and no item.
- **Expected:** 15-30 bp against 5; reiterations are plentiful (5,700-27,000 a year) but the feed's share varies. Refuted if undefended falls bounce the same.
- **Data:** Have.
- **Priority:** B, plausible both ways: analysts are often too loyal.

#### LK27 · The analysts say nothing
- **Story:** Within a day of a large move the covering brokers normally publish. When four or more cover the name and none has a word, they have nothing to explain it with: the move was flow, not information.
- **From:** Lesson 2 of the brief separates news from no news by articles and 8-Ks. Analysts' silence is a third, independent witness.
- **Rule:** Residual move of 2.5 sigma on day 0 without results; 4+ active covering brokers. At 15:40 of day 1: no broker item since. Fade in the closing auction, 3 sessions. If two or more published in the direction of the move: follow.
- **Variants and control:** (1) silent, faded; (2) answered, followed; (3) silent and no story either; (4) next close. Control: names with one broker or none, where silence means nothing.
- **Expected:** 10-20 bp against 4; thousands of events. Refuted if silence in uncovered names works as well.
- **Data:** Have; the broker list needs each broker's normal rate of publishing in the feed.
- **Priority:** A, a new classifier for the central question of every reversal trade, auction to auction.

#### LK28 · A plant stops, prices rise: the rivals gain
- **Story:** A fire, strike, force majeure or announced price rise has a sign for rivals that needs no model. Producers of the same good sell more or at better prices.
- **From:** EV152 (never run) lumped all bad events together; F68 shows learned signs are right but weak (7.7).
- **Rule:** Headline patterns for stops (about 175-390 a year) and price rises (15-75 a year) with a hand-checked word list fixed on 2012-2014. Targets: text peers and named competitors in goods industries (SIC 10-39). Long the rivals: +10 minutes in session, or the opening auction; to the next close.
- **Variants and control:** (1) stops; (2) price rises, including the announcer; (3) 3 sessions; (4) top 3 rivals. Control: stops in service industries.
- **Expected:** 10-25 bp against 5-13; about 200 clean events a year.
- **Data:** Have.
- **Priority:** B, the sign is known in advance; the count is small.

#### LK29 · A recall helps the device next door
- **Story:** FDA product codes say exactly which devices are substitutes. A class I recall or a withdrawn device moves orders within weeks.
- **From:** F73: drug read-through was weak because 'same class' was loose. Device product codes are exact.
- **Rule:** Recall headline or 8-K of a device maker with a 2-sigma fall. Rivals: firms with a clearance in the same product code in the last 10 years, weighted by the code's share of their clearances. Long, next auction, 3 sessions.
- **Variants and control:** (1) 3 sessions; (2) close; (3) rival with 20%+ of its clearances in the code; (4) short the recaller from day 2. Control: device makers without that code.
- **Expected:** 15-30 bp against 7; under 80 events a year.
- **Data:** Have (`device_510k`, `recalls`; the FDA report date lags the headline).
- **Priority:** C, exact link, few events.

#### LK30 · Contract awards at 17:00
- **Story:** The Pentagon lists awards at 17:00. Large primes barely notice; for a small contractor an award of 2% of its value matters, and the losing bidder is not named.
- **From:** F117: contracts of 5% of revenue did nothing to the next close, small ones 16.8. New part: the 17:00 list, and the losers.
- **Rule:** Awards of the day (14,689 matched, 2,937 over $100m). Winner: value over 2% of market cap, no story by 09:24: long, opening auction to close. Losers: firms that won the same product code from the same agency in the last 3 years: short 3 sessions.
- **Variants and control:** (1) winners; (2) losers; (3) new awards, no modifications; (4) next close. Control: primes with awards under 0.2% of market cap.
- **Expected:** 8-15 bp against 5; 100-200 a year.
- **Data:** Have to 2021 (release date; the hour is the published routine, to verify).
- **Priority:** C, small and partly known.

#### LK31 · Write-downs come in groups
- **Story:** Goodwill is tested on the same industry assumptions. After the first large write-down, peers with goodwill above their market value are next, and the date is known: their results.
- **From:** F132 tested only the filer.
- **Rule:** First 2.06 item or impairment release over 5% of market cap in an industry within 12 months. Targets: text peers with goodwill over half of market cap. Short from the next auction, 5 sessions, and again from the close before their results to the next open.
- **Variants and control:** (1) 5 sessions; (2) over their results; (3) 2.05 restructurings; (4) goodwill over market cap. Control: peers without goodwill.
- **Expected:** 15-30 bp against 7; 814 events in ten years.
- **Data:** Have.
- **Priority:** C, plausible, small, accounting news is mostly expected.

#### LK32 · A rival's default: contagion or gift
- **Story:** A bankruptcy hurts peers that are themselves indebted and helps those that are not. Both signs are fixed by the balance sheet before the event.
- **From:** New. Paper: Lang and Stulz 1992.
- **Rule:** 8-K 1.03 or 2.04 (495 and 772 items), or a bankruptcy headline. Peers split by debt to assets and by the industry's concentration. Long unlevered peers in concentrated industries, short levered peers elsewhere; next auction, 5 sessions.
- **Variants and control:** (1) both; (2) levered short; (3) unlevered long; (4) defaulting firm over $300m a year before. Control: the reversed assignment.
- **Expected:** 20-40 bp against 6; about 40-60 usable events a year, most in energy 2015-16 and 2020.
- **Data:** Have.
- **Priority:** C, good economics, clustered in two episodes.

#### LK33 · The bid falls through, the peers give back
- **Story:** Peers of a target rise on takeover hope. When the deal ends, the hope ends for all, but attention is on the target alone.
- **From:** F72: a bid lifts the closest small peers (day mean 25.7). Reverse never tested.
- **Rule:** Termination by 1.02 on a merger agreement, a withdrawal story, or a court block, with a 5% fall of the target. Peers that rose with the original bid (by more than 1 sigma that day). Short from the next auction, 3 sessions.
- **Variants and control:** (1) main; (2) next close; (3) blocked for competition reasons; (4) peers that did not rise. Variant 4 is the control.
- **Expected:** 20-40 bp against 6; about 25 events a year.
- **Data:** Have (`merger_terms`, 1.02 items).
- **Priority:** C, few events.

#### LK34 · The activist wins one, the others are repriced
- **Story:** A takeover bid for one of an activist's holdings proves the playbook and returns cash to buy more of the rest. Its other 13D names are on file, by name.
- **From:** LL40 (new stake lifts siblings) never run. This uses the success, not the start.
- **Rule:** Bid of 10%+ for a company where a filer has a live 13D. Siblings: the filer's other live 13Ds (60-98 filers a year hold two or more). Long next auction, 5 sessions.
- **Variants and control:** (1) bids; (2) announced settlement or board seats; (3) new 13D by a filer with a win in the last year, same close; (4) 10 sessions. Control: the filer's 13G names.
- **Expected:** 20-50 bp against 7; 30-60 events a year.
- **Data:** Have.
- **Priority:** C, small sample.

#### LK35 · Forty-five days after the quarter: the position nobody knew
- **Story:** On a few evenings a year thousands of holdings are published at once. New large positions of concentrated managers in small companies get copied, but it takes the aggregators a day or more to extract them.
- **From:** New here: 13F data only served as a slow graph.
- **Rule:** 13F-HR of a manager with 60 positions or fewer. A new position of 3%+ of the book and 1%+ of the company, ranks 501-2000. Acceptance time where our filing table has it (4,297 filings; 56% arrive in session, 33% after 16:00), otherwise the next day. Long at the next auction, 5 sessions.
- **Variants and control:** (1) 5 sessions; (2) close; (3) two such managers in the same quarter; (4) exits, short. Control: new positions of index-like managers.
- **Expected:** 10-25 bp against 6; 1,000-2,000 a year, clustered on 4 days a quarter, so the number of independent days is small.
- **Data:** Have; acceptance times for all filers to fetch (free, small).
- **Priority:** B, large, dated, free, and a different kind of information.

#### LK36 · The report on one, the fear for all
- **Story:** A short-seller's report on one company sells its lookalikes the same day. Most are innocent, and after two quiet days the shorts cover.
- **From:** F110: the target drifts down (49 bp in 3 sessions, 212 reports). Its peers were never traded.
- **Rule:** Report with a 5% fall of the target. Peers that fell 1.5 sigma the same day without news. Buy in the closing auction of day 1, 5 sessions.
- **Variants and control:** (1) from day 1; (2) from day 2; (3) peers followed down on day 0 from +30 minutes; (4) same accounting firm size and region. Control: peers that did not fall.
- **Expected:** 20-40 bp against 6; 200 reports, perhaps 600 peers.
- **Data:** Have.
- **Priority:** C, few dates.

#### LK37 · One probe is a company, two are an industry
- **Story:** The first subpoena is read as the company's own problem. When a second company in the trade gets one within a year, the practice is under attack, and the rest are next.
- **From:** F107: new investigations 22.2 bp in 3 sessions on the company itself. Peers never tested.
- **Rule:** New probe headline or filing on a firm whose text peer had one within 12 months. Short the remaining text peers and named competitors, next auction, 5 sessions.
- **Variants and control:** (1) second case; (2) first case (should do little); (3) drug, bank and education sectors excluded; (4) next close. Control: variant 2.
- **Expected:** 15-30 bp against 6; about 100-150 second cases a year.
- **Data:** Have (320-665 probe headlines a year).
- **Priority:** B, the first-versus-second contrast is a sharp test.

#### LK38 · The first cut in the industry
- **Story:** A board that cuts tells what boards in the same trade are discussing. The next cuts are in names with the same payout and debt.
- **From:** F114: dividend changes drift for days (28.8 to the close, cuts 72.7 in 3 sessions).
- **Rule:** First dividend cut in a text neighbourhood in 12 months, 2-sigma fall. Short peers with a payout over 80% of free cash flow and debt over 3 times EBITDA; next auction, 5 sessions.
- **Variants and control:** (1) cuts; (2) raises of 10% by a leader, long payers with low payout; (3) next close; (4) 10 sessions. Control: peers with low payout.
- **Expected:** 15-30 bp against 6; under 180 cuts in ten years, raises plentiful.
- **Data:** Have.
- **Priority:** C, cuts too rare; raises weak.

### A3. Has the peer really not reacted, and how much should it?

#### LK39 · Several reporters on one evening: add them up
- **Story:** One peer's report is noise plus signal. When three connected firms report the same evening and agree, the common part is clear before the open; when they disagree, there is nothing to trade.
- **From:** F67 took the plain average of the reporters' implied moves; their number, their agreement and the strength of each link were not used. In 2016, 6,224 of 30,159 peer-evenings had two or more linked reporters and 1,994 had three or more.
- **Rule:** Implied move = weighted mean of the linked reporters' moves (link strength x past sensitivity), times agreement (absolute sum over sum of absolutes). Trade when at least 2 report, agreement is 0.7+ and the implied move 0.4 sigma+. Opening auction to close.
- **Variants and control:** (1) two or more; (2) three or more; (3) one up and one down of equal weight (should be zero); (4) next close. Control: variant 3.
- **Expected:** 15-25 bp against 4.5; 10-15 trades a day in season. Refuted if agreement does not matter.
- **Data:** Have.
- **Priority:** B, standard statistics that the parent lacks, but it re-weights LL25's events, so much of it overlaps spent trades: judge it on morning reporters and non-text links.

#### LK40 · Some names are always late
- **Story:** How fast a stock takes in its peers' news depends on who holds and follows it, and that changes slowly. Names that were late in the last eight quarters will be late tonight.
- **From:** F51: the slowest third by 5-minute lags earned 1.9 bp, the fastest 0.5. The same idea at the scale of events was not tried.
- **Rule:** For each name: past peer events only, share of its reaction by the close that was already in its opening price, shrunk to its size group; at least 12 events. Trade the slowest third on all overnight peer events outside the spent list (guidance, ratings, FDA, takeovers, morning reports). Opening auction to close.
- **Variants and control:** (1) slowest third; (2) middle; (3) slow and small; (4) next close. Control: fastest third.
- **Expected:** +5-8 bp over the average peer trade, against 4.5. Refuted if the ranking does not persist from one year to the next, which can be tested before any trade.
- **Data:** Have.
- **Priority:** A, persistence is checkable first; helps every link trade.

#### LK41 · Some reporters matter, most do not
- **Story:** A few firms report early, serve the whole trade and speak plainly. Their peers' closing prices have followed their reports in the past; for others there was never a relation.
- **From:** F67: a larger reporter helps (22.8 against 14.9). Size is a rough stand-in for being informative.
- **Rule:** For each reporter: slope and fit of peers' event-day residuals on its move, last 12 quarters, shrunk to the industry. Trade only peers of the top third, implied move from the slope. Morning and evening reports, opening auction to close.
- **Variants and control:** (1) top third; (2) top third, not among the largest 300; (3) slope only as a weight; (4) next close. Control: bottom third.
- **Expected:** 15-25 bp against 4.5. Refuted if small bellwethers do no better than small reporters in general.
- **Data:** Have.
- **Priority:** A, separates information from size; cheap.

#### LK42 · Read whether the surprise is about demand or about the company
- **Story:** Peers should follow a surprise about orders, prices or volumes. A tax gain, a lawsuit or a plant problem is the company's own. The release says which, in words.
- **From:** F67 has 5-12 bp because half of the events carry no message for the others. LL2 split leader shocks with a language model and was never run.
- **Rule:** Count industry words (demand, orders, pricing, traffic, inventory, weather, market) and own words (tax, litigation, impairment, integration, restructuring, one-time) in the release text. Balance in the top third: follow with the peers. Bottom third: no trade, or fade peers that moved anyway.
- **Variants and control:** (1) industry-heavy; (2) own-heavy (should be zero); (3) industry-heavy, next close; (4) own-heavy, peers that moved, faded. Control: variant 2.
- **Expected:** +4-8 bp over the parent against 4.5; 11,000 releases a year.
- **Data:** Have (exhibits, accepted to the second). Word lists fixed on 2012-2014.
- **Priority:** B, right question, crude tool; a language model could replace the lists later.

#### LK43 · The first report of the season
- **Story:** The first firm of an industry to report resolves the quarter for all. By the fifteenth, peers know. The value of a report to its peers should fall with the number already in.
- **From:** F126: ETF read-through in the first two weeks +2.5 against -3.0 overall, too weak at ETF level. Peers never split by order. Paper: Foster 1981; Thomas and Zhang 2008.
- **Rule:** Order of the reporter among its linked names this season, known at the time. Follow peers of the first two; weight 1/order after. Opening auction to close.
- **Variants and control:** (1) first two; (2) third to eighth; (3) ninth and later; (4) first two, next close. Control: variant 3.
- **Expected:** 15-22 bp for the first two against 4.5; must fall with order.
- **Data:** Have.
- **Priority:** B, clear monotone prediction, but fewer trades.

#### LK44 · Crowded evenings and macro mornings
- **Story:** Attention is fixed, news is not. On evenings with 150 reporters, or before a CPI or Fed day, the second-order effects are what gets dropped.
- **From:** EV68 and EV148 (attention and the company's own news) never run. Paper: Hirshleifer, Lim and Teoh 2009.
- **Rule:** Load = number of results 8-Ks accepted since 16:00, against the last year; plus a flag for 08:30 releases and Fed days. All overnight peer events of this list; compare the top and bottom third of load.
- **Variants and control:** (1) top third of load; (2) macro mornings; (3) both; (4) top third, next close. Control: bottom third.
- **Expected:** +4-8 bp in the top third, against 4.5. Caution: crowded evenings are also mid-season, so compare within the same week of the season.
- **Data:** Have.
- **Priority:** A, a mask with a published reason that serves all overnight peer trades.

#### LK45 · The analyst is busy tonight
- **Story:** What delays the note on the peer is the desk's own workload: five of its companies reported this evening. The market waits for the note.
- **From:** Follows from LK1. Papers find that analysts with several reporters on one day revise late and that prices adjust later.
- **Rule:** For each target: average over its covering brokers of the number of their covered names that reported since 16:00. Same trades as LK1 and LK20, split by this load.
- **Variants and control:** (1) high load; (2) low load; (3) high load, 3 sessions; (4) high load, one or two covering brokers. Control: load of brokers that do not cover the target.
- **Expected:** +4-8 bp. The control is strong: if any broker's load works, it is LK44 and not the desk.
- **Data:** Have after LK1.
- **Priority:** B, elegant, depends on the coverage graph.

#### LK46 · Mentioned tonight, or left out
- **Story:** If the story on the reporter also tags the peer, everyone who follows the peer has seen it. The untouched peer is the slow one.
- **From:** F70: names mentioned together had the weakest link effect (2.2 to the close), text peers 6.4. Being mentioned may be the reason it is weak.
- **Rule:** All stories on the source since the event until 09:24: is the peer tagged or named? Follow only peers that are not. Opening auction to close.
- **Variants and control:** (1) not mentioned; (2) mentioned; (3) mentioned but unmoved; (4) not mentioned, next close. Control: variant 2.
- **Expected:** +3-6 bp over the parent, against 4.5.
- **Data:** Have.
- **Priority:** B, free filter with a reason.

#### LK47 · No trade at all before the open
- **Story:** A peer with a 1% pre-market move has been looked at. A peer without a single pre-market trade has not. Its opening price is set by whoever happens to be in the auction.
- **From:** F103 and the brief: thinly traded pre-open news drifts. For linked names, only the price gap was checked, never whether anybody traded.
- **Rule:** Overnight events outside the spent list (guidance, ratings, FDA, takeover, foreign reporters). Peers with zero pre-market volume by 09:24 although their 20-day average is above zero. Opening auction to 10:30 or the close.
- **Variants and control:** (1) to the close; (2) to 10:30 by market order; (3) peers with volume but no move; (4) ranks 1001-2000. Control: peers with twice normal pre-market volume.
- **Expected:** 15-25 bp against 4.5. Refuted if peers with volume and no move (looked at and judged unaffected) drift as much.
- **Data:** Have (pre-market bars).
- **Priority:** A, variant 3 separates 'not seen' from 'seen and rejected', the central question of the lens.

#### LK48 · One number: the move still to come
- **Story:** Links, size, agreement, coverage, load, pre-market activity and order in the season each say a little about how much of the implied move is missing. A small model puts them on one scale, so that the few best trades of a morning can be picked.
- **From:** All of F48, F49, F54, F67-F70, F146 are single cuts of the same quantity.
- **Rule:** For every quiet name with at least one linked overnight event: expected residual return from the opening auction to the close = ridge on 12-15 features, signs constrained by the theses above, fitted on 2012-2017 only, one refit rule. Trade the 20 largest absolute forecasts over 12 bp, capped by industry.
- **Variants and control:** (1) ridge; (2) shallow boosted trees with monotone constraints; (3) equal-weight sum of ranks (no fitting); (4) forecast over 20 bp. Control: the same model on shuffled links.
- **Expected:** 18-30 bp on the best 20 a day against 4.5, judged on 2018-2021. If (3) does as well, keep (3).
- **Data:** Have.
- **Priority:** A, the natural end product of this lens; run it after the single tests, not before.

#### LK49 · The peers' verdict on the reporter
- **Story:** When a firm beats and its rivals rise too, the message is demand, and it lasts. When the rivals fall, it is market share, and the first reaction is often too large. The peers' pre-market or first hour is a second opinion on the reporter itself.
- **From:** F120 found that agreement between gap and surprise helps (26 to the close). The surprise is not in our data at release time; the peers' reaction is.
- **Rule:** Reporters with a 2-sigma gap. At 10:30: mean residual of the ten closest peers since the previous close, against its own history of co-movement. Peers agree: follow the reporter to the close and 3 sessions. Peers move against it: fade.
- **Variants and control:** (1) agree, 3 sessions; (2) against, faded, 3 sessions; (3) agree, close; (4) entry in the closing auction, 3 sessions. Control: the sector ETF instead of the peers.
- **Expected:** 15-30 bp against 5-9; 50,700 evening reports with a time. Refuted if the ETF says the same.
- **Data:** Have.
- **Priority:** A, uses the graph backwards; the trade is in the reporter, which is liquid that day.

#### LK50 · The conference call starts after the open
- **Story:** A company reports at 07:00 and holds its call at 10:00 or 11:00. The first hour's price is an answer to the press release; the questions come later. The call time is printed in the release and nobody here has read it.
- **From:** New. A call time is in 8,168 of 10,842 exhibits of 2016; about 2,100 of them say 10 or 11 a.m. (1 to 3 p.m., another 1,000, is often Pacific time and so after the close) Paper: Matsumoto, Pronk and Roelofsen 2011 (calls add information beyond the release).
- **Rule:** Time zone read from the text (ET, CT, PT). Residual move from call start to +45 minutes, 1 sigma of that window or more: follow to the close. Before the call: do not chase the opening move (tests whether first-hour continuation fails on such days).
- **Variants and control:** (1) follow from +45; (2) from +75; (3) calls after 13:00, held to the next open; (4) call move against the gap. Control: the same clock times on report days with a call before the open.
- **Expected:** 10-20 bp against 7; 2,000+ events a year. Refuted if the control windows do the same.
- **Data:** Have the text; parser to build (easy, zone is the trap).
- **Priority:** A, a new, exact intraday timestamp for thousands of events a year.

#### LK51 · The peer waits for the call
- **Story:** Read-across for an industry is given in the answers, not in the headline numbers. Peers should complete their move during and after the call.
- **From:** F67 LL23: entry at 10:30 still earned 4.9, so something arrives later in the morning.
- **Rule:** Morning reporters with a call between 09:45 and 14:00. Peers' trade at call start +45 minutes, in the direction of the reporter's move during the call, if the peer has moved under a third of the implied amount; to the close.
- **Variants and control:** (1) main; (2) next close; (3) bellwethers of LK41; (4) reporter's move during the call against its gap. Control: peers of reporters with a call before the open, same clock time.
- **Expected:** 6-12 bp against 7; needs the closing-auction exit.
- **Data:** Have after LK50.
- **Priority:** B, good timing, cost is a problem.

#### LK52 · Links over the weekend
- **Story:** Friday evening and weekend events of one company have two days to reach its owners, and none to reach the peers' owners, who are not looking.
- **From:** F103 covers the company's own weekend news. Peers were not tested.
- **Rule:** Events of a source from Friday 16:00 to Monday 09:24, 2-sigma pre-market move Monday. Linked quiet names, Monday's opening auction to close.
- **Variants and control:** (1) Monday; (2) after holidays; (3) next close; (4) Friday after 18:00 only. Control: Tuesday to Thursday mornings.
- **Expected:** +3-8 bp over other days; about 15-20% of events.
- **Data:** Have.
- **Priority:** C, a mask of the others; run inside LK48.

#### LK53 · A large jump on heavy volume that nobody explains
- **Story:** A small stock moves 4 sigma on 5 times its volume and there is no story, no filing and no lookalike. Someone knows. The explanation often arrives within days.
- **From:** Surprise in my F75: the control (no confusable company, no news) was meant to be faded and lost 41.1 bp to the next close (t -2.1, 2,033 trades, 2 of 10 years positive for the fade). It says: follow. F130 agrees: moves on filings without a story 42.9, with a story 0.9.
- **Rule:** Ranks 1001-2000, z of 4, volume 5x, quiet at T. Follow at T+1 minute or in the closing auction to the next close. The peers' state decides: peers flat = private news (follow); peers moved too = industry move (skip).
- **Variants and control:** (1) peers flat, closing auction to next close; (2) all; (3) 3 sessions; (4) z 2.5-4 and volume under 2x, faded. Control: variant 4, the ordinary no-news move.
- **Expected:** 25-40 bp against 6 with auctions (the parent paid 18). The sign was seen in the data, over all of 2012-2021, so only 2022-2023 is clean evidence. First check without returns: how often does an article or 8-K follow within 3 days?
- **Data:** Have.
- **Priority:** A, contradicts lesson 2 at the extreme and gives the boundary between reversal and drift.

#### LK54 · Peers' nights and peers' days
- **Story:** Night and day traders are different crowds. If a stock's peers earned their return at night, the night crowd is buying the group, and the day crowd leans against it. It should show in the stock itself next.
- **From:** F16: a stock's own night and day parts persist (3.9 bp, t 4.9 at 20 sessions). A study of linked firms' night and day returns under shared coverage reports about 1.4% a month at night and -1.4% by day; I saw this only in a search summary (a 2023 conference file no longer opens, a journal version is from 2025), so check that a version before 2024 exists.
- **Rule:** Mean overnight residual return of the coverage-linked firms over 20 sessions, own part removed. Long the top tenth at the close, sell at the open; reverse during the day. Auctions only.
- **Variants and control:** (1) night leg; (2) day leg; (3) own and peers' parts agree; (4) 5 sessions. Control: random names of the same size.
- **Expected:** 3-5 bp a night against 2.7; about 200 names a day.
- **Data:** Have after LK1.
- **Priority:** B, thin after cost; useful as an order-timing input for LK67.

### A4. Cross-asset and macro moves, tied to companies

#### LK55 · Bond funds are slow: more funds, longer holds
- **Story:** A corporate bond ETF tracks bonds that trade a few times a day, so its price keeps going where the bond market went. The less liquid the bonds, the longer it takes.
- **From:** F151 TS17: HYG and LQD continued their 11:00 move, 2.9 bp to the close and 7.8 to the next close (t 3.8), cost 2. TLT, whose bonds are liquid, 3.3 (t 1.9).
- **Rule:** Same rule fixed as it is, on funds never looked at: JNK, BKLN, EMB, HYD, MUB, PFF, SJNK, VCIT, CWB. Move from the previous close to 11:00 beyond its own noise band, followed to the next close.
- **Variants and control:** (1) next close; (2) 3 sessions; (3) closing-auction entry on the day's move, next close; (4) ranked by the illiquidity of the bonds. Control: liquid funds (IEF, TLT, SHY).
- **Expected:** 8-15 bp against 2-4; 1-2 trades a day. Refuted if liquid Treasury funds continue as much.
- **Data:** To build: minute bars of 9 funds from the feed we have (under 0.2 GB).
- **Priority:** A, new instruments, so 2022-2023 is a clean test for them; low cost; not related to our other trades.

#### LK56 · The dollar and the share of sales abroad
- **Story:** A strong dollar cuts reported foreign sales. The size is known from the segment note, but intraday the adjustment is made by futures traders on the index, not name by name.
- **From:** LL85-LL103 used sectors and betas and found little. Reported country shares were not used.
- **Rule:** UUP (or EUR/USD) move from the previous close to 15:40, 2 sigma. Long low-foreign-share against high-foreign-share firms inside each industry (sales outside the US under 10% against over 50%). Closing auction to the next close.
- **Variants and control:** (1) next close; (2) 3 sessions; (3) hedgers excluded (derivative notional in the 10-K); (4) small names. Control: same sort on days without a dollar move.
- **Expected:** 4-8 bp against 3; 25 days a year.
- **Data:** Have shares; UUP bars to add.
- **Priority:** C, macro sorts have failed here; only the exposure data is new.

#### LK57 · China moves at night, exposed names open late
- **Story:** Beijing's data, tariffs and rate cuts arrive in the New York evening. FXI trades from 04:00. A US company with a third of its sales there should gap by a known amount.
- **From:** F1 (gap that under-reflects the sector or macro move) used betas; F153 found macro composites empty. Reported China sales are direct.
- **Rule:** FXI pre-market move at 09:25 over 1.5 sigma. Firms with China sales of 25%+, no own news: predicted gap = regression on FXI over 120 sessions, own pre-market gap under a third of it. Opening auction to close against the sector ETF.
- **Variants and control:** (1) main; (2) to 10:30; (3) next close; (4) firms with 40%+. Control: firms of the same industry with no China sales and equal FXI beta.
- **Expected:** 8-15 bp against 4.5; 40 mornings a year, concentrated in 2015-16 and 2018-19.
- **Data:** Have shares (about 200 firms); FXI bars to add.
- **Priority:** B, sister of LK9, with the ETF as the trigger.

#### LK58 · The users of a commodity react last
- **Story:** When oil, gas, copper or grain jumps, producers move at once. Users such as airlines, chemicals, packaging and food makers are hurt more slowly, because the cost shows up two quarters later.
- **From:** F149: producers 13.5 bp in small names in 60 minutes. Only LL92, never run, looked at the losers.
- **Rule:** Exposure = the commodity named in item 7A or among raw materials in item 1 (cost side), confirmed by a negative 250-day beta. Commodity ETF (USO, UNG, CPER, DBA, SLB steel proxy SLX) move of 2.5 sigma by 15:40. Users that moved under a third of the implied amount: closing auction to the next close, 3 sessions.
- **Variants and control:** (1) oil; (2) all; (3) 3 sessions; (4) low gross margin. Control: users by text with no measured beta.
- **Expected:** 6-12 bp against 4; 60-90 days a year over all commodities.
- **Data:** Have the text; bars of five ETFs to add.
- **Priority:** B, text exposure plus auction trading is new; the sign is certain.

#### LK59 · After the Fed, credit does not catch up, it falls further behind
- **Story:** After a statement equities jump first and the high-yield fund lags. We expected it to catch up. It fell further behind, as if credit holders were selling into the equity rally.
- **From:** F151 EV146: HYG shortfall after releases widened (-4.9 to the close, t -3.3), after Fed statements -9.9 in 60 minutes (t -2.9, 35 events). Sign known from the data.
- **Rule:** 14:15 on Fed days and 60 minutes after 08:30 and 10:00 releases: HYG behind its SPY-implied move by 1.5 sigma. Short HYG against SPY at beta to the close; and JNK, BKLN, small levered stocks as other legs.
- **Variants and control:** (1) JNK; (2) BKLN; (3) small stocks with net debt over 4x EBITDA; (4) HYG (seen, for reference). Control: ordinary days (0.3 in the parent).
- **Expected:** 5-10 bp against 2.5; 40-60 events a year.
- **Data:** Have HYG; JNK and BKLN bars as in LK55.
- **Priority:** C, sign fitted on the same window; only the new legs can confirm it.

## Part B. Better trades from edges that are real but too small or too costly

#### LK60 · Suppliers after a customer's shock: more links, one daily trade
- **Story:** A supplier with 20% of its sales at one customer loses real revenue when the customer stumbles. It is followed by few and its holders do not watch the customer.
- **From:** F69 LL29: 39.6 bp in 3 sessions at the close with z of 2 (2,936 trades, t 3.0, 10 of 10 years), 52.4 from 09:45; cost 5.4 at the close. The only large, cheap edge of my lens that stayed small because of the number of links. Warning: 10 sessions from 09:45 gave -42 and F70's 'strong events' gave suppliers only 1.9, so the effect needs a price shock at the customer and a short hold.
- **Rule:** **Lever: breadth.** Add links from the 10-K names of LK13, the XBRL major-customer axis (343 filers) and `customer_matches` rows not used in the edge file. All customers of a supplier summed by revenue share. At 15:40, implied move = sum of share x customer residual move since the last close; trade over 0.3 sigma, supplier's own move under a quarter of it. Closing auction, 3 sessions.
- **Variants and control:** (1) enlarged graph; (2) new links only; (3) 1 session; (4) customer moved with news only. Control: links that ended two years ago.
- **Expected:** 25-40 bp against 5.5; from 300 to perhaps 700-1,000 trades a year. Refuted if the new links alone give nothing.
- **Data:** Have; matcher of LK13.
- **Priority:** A, largest net edge of the lens that is not spent; the lever is only more links.

#### LK61 · Peers of a rating change, through the auctions
- **Story:** Most rating changes are published 06:00-09:00. The peers' reaction was measured from an open-market entry after the open, which is the most expensive half hour of the day.
- **From:** F146 LL33: 4.8 to the close (t 3.8), 11.2 in 2 sessions (t 3.5), downgrades 8.2 (t 4.4), peers that already moved 0.3; cost 10.8.
- **Rule:** **Lever: auction in, auction out.** Change published by 09:20, source gap of 1 sigma or more in its direction. Quiet peers (text or coverage graph) with a gap under a third of the implied one. Opening auction; exit at the second close.
- **Variants and control:** (1) downgrades, 2 sessions; (2) both; (3) coverage graph, 2 sessions; (4) sources outside the 5 largest of the industry, to stay clear of EV130. Control: peers that already moved.
- **Expected:** 10-15 bp against 5. Measured from the open it should be larger than from 10:00, but that is an assumption to test.
- **Data:** Have.
- **Priority:** A, clear t, one obvious cost lever.

#### LK62 · Strong events through text peers, small names, auctions only
- **Story:** In names below rank 1,000 the read-across is three times larger, because few people cover them; so is the spread, except in the auctions.
- **From:** F70 EV150: 6.4 to the close against 13.6 (ranks 1001-2000: 17.5), 10.0 to the next close, t near 5.
- **Rule:** **Lever: auctions and size.** Events of the F70 list without results or rating changes. Overnight: opening auction to close. In session: wait for the closing auction, hold to the next close. Peers of ranks 1001-2000 with a graph count of LK3 of 2 or more.
- **Variants and control:** (1) overnight; (2) in session, closing auction; (3) ranks 501-1000; (4) next close. Control: large peers.
- **Expected:** 12-20 bp against 5. The size mask was visible in the table; its reason (coverage) is old and general, but 2018-2021 is no longer a clean judge of it.
- **Data:** Have.
- **Priority:** A, t of 5 with a gap to cost that the auctions can close.

#### LK63 · Morning reporters' peers: enter at the close, hold two days
- **Story:** The first day's move of the peers is bought at the worst spread. The table says the drift goes on for three sessions, so the later part can be bought in an auction.
- **From:** F67 LL23: 7.5 to the close, 10.1 to the next close, 14.7 after 3 sessions (t 5.7), cost 13-14, all from 09:45. The part after the first close is then about 7 bp.
- **Rule:** **Lever: later, cheaper entry.** At 15:40 of the report day: peers whose residual so far is under half of the implied move. Closing auction, 2 sessions.
- **Variants and control:** (1) 2 sessions; (2) reporter larger; (3) ranks 1001-2000; (4) reporter kept its move into the afternoon. Control: peers that already moved.
- **Expected:** 6-10 bp against 4.5.
- **Data:** Have.
- **Priority:** B, arithmetic from the table, not a new idea; probably thin.

#### LK64 · Pairs that split during the day: trade the quiet leg, leave at the auction
- **Story:** Two look-alikes split because someone trades one of them in size. The spread closes the same day. The cost is four spreads, two of them at the wrong moment.
- **From:** F63 LL57: 12.8 to the close (t of day means 10.4, all ten years, still 9.1 with a 15-minute delay), cost 6.4; text-peer pairs 15.4. Not on the spent list.
- **Rule:** **Levers: time and one leg.** Split after 11:00, when spreads are half of the morning's; both legs without news; exit in the closing auction. Two forms: both legs, or only the leg whose volume was abnormal, hedged with the sector ETF.
- **Variants and control:** (1) both legs, 11:00-14:30; (2) only the abnormal leg; (3) both legs in ranks 1-700; (4) text peers and tested pairs combined. Control: pairs where one leg has news (should not close).
- **Expected:** 12-16 bp against 4.5-5. Watch the concentration: less its 5 best days the parent kept 5.7.
- **Data:** Have.
- **Priority:** A, the best-behaved intraday edge I tested; positive already.

#### LK65 · One reversal book instead of six
- **Story:** Pairs, peers, stakes and residuals all fade the same thing: a move without news. Each pays its own spread. Together they often want the same stock, or opposite sides of it.
- **From:** F62 (correlated peers, no news: 6.6 against 6.3), F63 (12.8 / 6.4), F65 (4.9 / 7.8), F26 (midday moves).
- **Rule:** **Lever: netting and selection.** At 11:30, 13:00 and 14:30 one score per stock = average of the standardised gaps against text peers, correlated peers, the pair partner and the sector, set to zero with news. Trade only the top and bottom 15 where three of four agree. Exit in the closing auction.
- **Variants and control:** (1) three agree; (2) all agree; (3) 13:00 only; (4) peers flat and the stock alone moved. Control: names with news.
- **Expected:** 10-14 bp against 5.5; 60-90 trades a day at most.
- **Data:** Have.
- **Priority:** A, uses four clear effects; the choice of weights is equal, so nothing to fit.

#### LK66 · Small lead-lag edges, one trade a day at the close
- **Story:** Six effects point to where a stock will open tomorrow, each worth 1 to 5 bp. None pays for a trade; their sum may, if it is traded once, in the auction, by names where the auction is deep.
- **From:** F54 laggards to the next open 3.4 (t 4.6); F50 large to small 1.3 (3.2); F92 peers' flow 1.5 (4.4); F93 members lagging flow 1.9 (4.1); F15 news residual to the next open 4.7 (5.6), already above cost; F48 text peers of late shocks 4.8 (1.4).
- **Rule:** **Lever: netting.** At 15:40 the equal-weight sum of the six signals, each scaled to its own expected bp from 2012-2017. Top and bottom 50 names, closing auction to the next opening auction; sector neutral.
- **Variants and control:** (1) next open; (2) next close; (3) only names with a news residual or a linked event; (4) top 1,000. Control: the same sum with the industries shuffled.
- **Expected:** 5-8 bp against 2.7. Not independent (four are 'the industry moved, this one did not'), so expect well under the sum of 17.
- **Data:** Have.
- **Priority:** A, the honest home for edges under 5 bp.

#### LK67 · Use link scores to time trades we make anyway
- **Story:** The daily book buys and sells hundreds of names a day and pays its cost regardless. An edge of 3 bp is worthless as a trade and worth 3 bp as a decision to buy at the open, during the day or at the close.
- **From:** All small and clear effects above, plus F16 (night against day, 3.9) and F92.
- **Rule:** **Lever: no cost at all.** For each order of the daily book: score for the next night and the next day from LK66, LK54, and pending link events. Buys with a positive night score go into the closing auction; negative ones wait for the open or midday, and the mirror for sales.
- **Variants and control:** (1) close against next open; (2) close against 11:00-14:00; (3) veto only: do not trade against a fresh linked event. Control: random timing with the same share of delayed orders.
- **Expected:** 1.5-3 bp a dollar traded, on all turnover, at no cost. Delay risk is the price: measure the variance too.
- **Data:** Have (needs the daily book's order list for 2012-2021).
- **Priority:** A, certain to be useful if the edges are real, no matter how small.

#### LK68 · Large day moves without news go on after the close
- **Story:** We expected a large unexplained move of the day to come back overnight. It went on, that night and the next morning. A fund that needed all day to push a stock 2.5 units has not finished at 16:00.
- **From:** F15 TS90, sign reversed: fading 2.5-unit moves lost 3.1 to the next open (t -3.1), 7.1 to the next close (-3.0, 9 of 10 years) and 8.9 to 10:00 (-4.4); cost 3.4 with auctions.
- **Rule:** **Lever: turn it round, auctions only, selection by footprint.** 15:40 residual since the open beyond 2.5 units without news, trades clustered at regular sizes or a one-sided off-exchange share: follow in the closing auction, exit at the next close.
- **Variants and control:** (1) all; (2) with footprint; (3) peers flat; (4) next open. Control: 1-1.5 unit moves.
- **Expected:** 7-10 bp against 3.4. The sign comes from the data; day means were only 2.9, so a few crowded days carry it. The sign was seen on all of 2012-2021: only 2022-2023 is clean.
- **Data:** Have.
- **Priority:** B, clear t, positive after cost, but weak by day; it also limits every fade of LK65 to the same close.

#### LK69 · Takeover rivals: fewer, closer, through the auction
- **Story:** After a bid, only the two or three names a banker would call next should rise.
- **From:** F72 EV37: five closest smaller peers, day mean 25.7 (t 3.1), 60-minute entry cost 19-28.
- **Rule:** **Lever: selection and auction.** Overnight bids of 10%+. Rivals in LK13 or LK3 (count of 3+), under half the target's size, not owned over 40% by insiders. Opening auction, 5 sessions.
- **Variants and control:** (1) top 3; (2) same buyer named rivals before; (3) industry with a second bid within 6 months; (4) close. Control: peers owned by a majority holder.
- **Expected:** 25-45 bp against 6; about 250 trades a year.
- **Data:** Have.
- **Priority:** B, better link and half the cost, but noisy.

#### LK70 · IWM behind SPY, in the last hour
- **Story:** Small caps follow the index by minutes after a shock. The spread of the pair is the whole cost.
- **From:** F53 LL16: 5-minute window 2.1 (t 5.5) against 2.6; after SPY moves beyond 3 units 4.2 against 2.7.
- **Rule:** **Lever: cheapest hour, strongest trigger, one leg.** SPY 5-minute shock beyond 3 units after 14:00; IWM alone (index already moved) for 15 minutes.
- **Variants and control:** (1) one leg; (2) both; (3) index futures if available. Control: QQQ.
- **Expected:** 3-5 bp against 1.5-2.5; about 30 a year.
- **Data:** Have.
- **Priority:** C, too few trades to matter.

#### LK71 · Financing for a company that burns cash
- **Story:** We expected a loan or private placement to be a bad sign. In session, companies that burn cash rose after it: the risk of running out of money was gone.
- **From:** F117 EV85, sign reversed: short lost 42.0 (t -2.0, 1 of 10 years positive), cost 25.
- **Rule:** **Lever: overnight filings and auctions.** Item 1.01 or 2.03 with a loan or placement, cash for under 4 quarters, no offering of shares. Accepted 16:00-09:20: long in the opening auction, 3 sessions. In session: closing auction.
- **Variants and control:** (1) overnight; (2) debt only; (3) closing auction, 3 sessions; (4) stock-paid deals (should fail). Control: companies with 3 years of cash.
- **Expected:** 20-40 bp against 7; 100-150 a year.
- **Data:** Have.
- **Priority:** B, sign from the data, t of 2 only; the story is good.

#### LK72 · Insiders with a record at other companies
- **Story:** Some buyers have bought before, in other companies where they sit, and were right. The market reads each company's filings separately; the person links them.
- **From:** F138 (spent). 2,315 of 18,868 buyers bought in two or more companies.
- **Rule:** **Lever: selection by a second source.** Record = mean 60-session residual return after the person's earlier purchases in all other issuers, known 60 sessions before today. Purchases by persons in the top third; opening auction, 3 sessions.
- **Variants and control:** (1) top third; (2) bottom third; (3) first purchase in this company by an experienced buyer; (4) two such people. Control: variant 2.
- **Expected:** +20-30 bp over the parent. As a subset of EV110 and EV111 it cannot be confirmed on 2022-2023; only live trading would.
- **Data:** Have.
- **Priority:** C, good feature for the daily library and for weighting, not a new trade.

## Part C. Theses that need new data

**Features to build from data we hold**

| Feature | From | What was checked | Serves |
|---|---|---|---|
| Broker x name x month coverage table, with last rating, last target, days since last item | Benzinga analyst items | 12,700-22,400 pairs a year, 3,400-4,300 names; about 880 names have one broker. Blank broker names must stay out | LK1, LK20, LK21, LK22, LK24, LK27, LK45, LK54 |
| Company names in text (dictionary, dated) | `name_index` against 8-K exhibits, 10-K item 1, story bodies | exhibits naming another listed firm: 595 of 2,876 in Q1 2016; stories 487 of 4,627. Needs a stop list: "Tuesday Morning" is also a company | LK7, LK8, LK13, LK60, LK69 |
| Conference-call start time | results exhibits | found in 8,168 of 10,842 exhibits of 2016. The time zone must be read too | LK50, LK51; and every results trade |
| People graph: who files for which issuers, and since when | `insider_owners` | 4,500-5,200 people a year with two or more issuers, 7,000-8,400 linked pairs | LK4, LK5, LK6, LK72 |
| Country and segment shares of revenue | `fsds/segments`, with acceptance times | 2,215 filers with regions, about 200 a year with China, 1,250-1,350 with two or more segments. Europe and Asia blocks need a mapping | LK9, LK57, LK10, LK11, LK56 |
| Release text: nearest releases, industry words against own words | results exhibits, about 11,000 a year | text is there with acceptance times from 2004 | LK14, LK42 |
| Link table with all graphs side by side: number of graphs, age, direction | all edge files plus the two new graphs | edge files are dated; `edges_fic` ends in 2016 | LK3, LK16, LK2, LK17, LK69 |
| Speed of a name, message of a reporter | our own peer events | to be computed on past events only | LK40, LK41, LK48 |
| Who has seen it: pre-market prints, mentions tonight, number of results tonight | minute bars, story tags, 8-K times | all present for 2012-2021 | LK47, LK46, LK44 |

N-PORT holdings start in October 2019 and are public two to three months later, so they give under two years before 2022. I built nothing on them. Coverage terminations are not usable either: 255 headlines in 2012, under 25 a year after.


#### LK73 · Is the peer's option market expecting something?
- **Story:** After a neighbour's report, a peer whose implied volatility stays high or rises is still in play; one whose volatility collapses has been judged unaffected. The option market answers 'has it reacted?' better than the last trade does.
- **From:** New; the central question of the lens.
- **Rule:** 09:45: change of the peer's at-the-money implied volatility (nearest expiry after 7 days) since the previous close, against its sector. Peers behind their implied move with rising volatility: follow the source to the close. Volatility down: skip.
- **Variants and control:** (1) rising; (2) falling; (3) skew moved in the same direction; (4) next close. Control: variant 2.
- **Expected:** +5-10 bp over the parents, against 9 (market entry at 09:50) or in the closing auction.
- **Data:** To buy: option minute bars (see list below).
- **Priority:** B, strong logic, needs the data first.

#### LK74 · Options of the quiet neighbour trade first
- **Story:** Someone who reads across buys calls in the quiet neighbour because the stock has not moved. Option volume in such names is close to zero on other days, so it stands out.
- **From:** F108: reported unusual option activity did little, but those reports are late and selected by a newsroom.
- **Rule:** Linked, quiet names after a source event. By 10:00, option volume over 5 times its normal pace, calls over puts 3 to 1 (or the reverse), short expiries. Trade the stock in that direction to the close and next close.
- **Variants and control:** (1) with a linked event; (2) without one; (3) after 11:00; (4) next close. Control: variant 2.
- **Expected:** 15-30 bp against 9; perhaps 5 a day.
- **Data:** To buy: option minute bars with volume; direction only by up or down ticks without quotes.
- **Priority:** B, the combination with links is what is new.

#### LK75 · Skew moves in the supplier before the stock does
- **Story:** After bad news at a customer, holders of the supplier buy puts before they sell. The skew steepens while the stock waits.
- **From:** F69 (40-52 bp in 3 sessions).
- **Rule:** 15:30: 25-delta put less call volatility of names linked to a source with a 2-sigma fall that day, change since the previous close in the top tenth, stock flat. Short in the closing auction, 3 sessions.
- **Variants and control:** (1) suppliers; (2) text peers; (3) skew flatter, long; (4) next close. Control: skew changes in names without a linked event.
- **Expected:** 20-40 bp against 6 for suppliers; small names often have no usable options.
- **Data:** To buy: end-of-minute quotes at three deltas, twice a day.
- **Priority:** C, needs quotes, and suppliers are small.

#### LK76 · The size of the move that options price for the next reporter
- **Story:** After a peer's shock the straddle of a firm that reports tomorrow should cost more. Where it does not, the firm's own report will surprise more than priced.
- **From:** F127: trading the pending reporter's direction gave nothing. The size of the move was never the question.
- **Rule:** Pending reporters with 3+ linked reports this season. Ratio of implied move to the average move of those peers. Low ratio: expect a large gap; use as a switch for post-results trades (follow gaps in 'underpriced' names, fade in 'overpriced').
- **Variants and control:** (1) underpriced, gap followed; (2) overpriced, gap faded; (3) the straddle itself, close to open. Control: names without peers in.
- **Expected:** 10-20 bp on the stock trade against 5; the straddle must beat 3-8% of its price in spread.
- **Data:** To buy: option minute bars or closing quotes.
- **Priority:** C, gives results trades a missing size signal.


### Data to acquire, in order

Prices and start dates below come from vendors' public pages and reviews in December 2026 and need checking before any purchase. Sizes are my estimates unless a source is given.

1. **More tickers from the stock feed we already pay for.** About 150 ADRs and foreign listings, and about 20 ETFs (JNK, BKLN, EMB, MUB, HYD, PFF, SJNK, VCIT, CWB, IEF, SHY, FXI, UUP, UNG, CPER, DBA, SLX). About 2-3 GB for 2012-2023. Nothing to buy. Serves LK18, LK55, LK57, LK56, LK58, LK59. For these instruments 2022-2023 has never been looked at.
2. **Option minute bars, reduced on arrival.** Our present vendor lists option minute and day bars from 2 June 2014, quotes only from March 2022. Raw minute bars for all contracts are probably 100-300 GB, but they need not be kept: download a day, reduce it, delete it. Keep for each of about 1,000 names, at 09:45, 10:30, 12:00, 14:00 and 15:30: at-the-money volatility at two expiries, 25-delta put and call volatility, call and put volume since the open, volume against 20 days, number of contracts traded. That is about 20 numbers x 5 times x 1,000 names x 1,900 days, **under 2 GB**. Weak point: bars are trades, so 25-delta volatilities will be missing or stale outside the largest 300 names. Serves LK73, LK74, LK76.
3. **Option quotes, for event days only.** If item 2 shows something: a vendor with minute quotes from 2016, or tick quotes from June 2012 on its top tier, at roughly $40-160 a month by third-party reports. Ask only for linked names on event days: five strikes, two expiries, five times a day, under 5 GB. Serves LK75, and makes LK73 tradable in smaller names. ORATS sells minute volatilities from August 2020 and two-minute ones from 2015; IVolatility minute data from August 2011.
4. **Analyst estimates and coverage with analyst names** (I/B/E/S detail or similar), from before 2012, with time stamps. Under 5 GB. It replaces the patchy broker feed of 2014-2017. Serves LK1, LK22, LK45, LK27. Expensive for an individual; an academic or trial extract of the coverage table alone would do.
5. **Dated supply-chain links.** S&P sells a point-in-time set with coverage from 2005; FactSet has another. Smallest extract: supplier, customer, start, end, date known, for US names, a few MB. Serves LK60, LK13. Build the free graph of LK13 first; buy only if it works.
6. **Free downloads, small:** acceptance times of all 13F-HR filings (LK35); proxy statements, where each company names its own peer group for pay (a link chosen by the company itself, about 2,500 documents a year from 2006; would feed LK3 and LK13); audit firms by company from the regulator's Form AP, from 2017 (LK4, LK36).
7. **Call transcripts with times.** Only if LK50 works. Smallest extract: start and end of the questions, for 2,000 names.


## All theses

| id | title | part | priority | data | expected bp / cost | parent |
|---|---|---|---|---|---|---|
| LK1 | The analysts' own coverage lists as the link, for overnight reports | A | A | have, build | 12-20 / 4.5 | F146 EV130 |
| LK2 | Only the links that no industry list shows | A | A | have, build | 10-20 / 4.5 | F69 LL29 |
| LK3 | Count the independent graphs that agree on a link | A | A | have | 10-15 / 4.5 | F70 EV150 |
| LK4 | Trouble at one company, the same director on another board | A | B | have | 20-40 / 6 | new |
| LK5 | A corporate action travels through shared directors | A | C | have | 20-50 / 6 | F113, F114 |
| LK6 | An executive leaves for another listed company | A | B | have | 15-30 / 6 | F111 EV42 |
| LK7 | The press release names another listed company | A | A | have, build | 8-15 / 4.5 | LL116, EV154 (never run) |
| LK8 | Named in the story, missing from the tags | A | B | have, build | 6-12 / 8 | EV26 (never run) |
| LK9 | Same foreign market, different industry | A | A | have | 10-20 / 4.5 | new |
| LK10 | A pure player reports, the conglomerate's segment is repriced late | A | B | have, build | 6-12 / 4 | LL41 (never run) |
| LK11 | The segment table in the 10-Q arrives after the headline | A | C | have | 5-15 / 5 | new |
| LK12 | The customer industry reports, its suppliers have not | A | B | have | 5-12 / 5 | F69 LL29 |
| LK13 | Rivals, partners and suppliers named in the 10-K | A | A | have, build | 10-20 / 4.5 | F67 |
| LK14 | This quarter's story: releases that read alike | A | A | have | 8-15 / 4.5 | new |
| LK15 | Technology neighbours of overnight reporters | A | B | have | 5-12 / 4.5 | LL42 (never run) |
| LK16 | New links are the least known | A | B | have | 8-14 / 4.5 | F67, F70 |
| LK17 | The second ring moves a day later | A | B | have | 3-7 / 3 | F70 EV150 |
| LK18 | Foreign companies report before New York wakes up | A | A | small build | 10-18 / 4.5 | F67 |
| LK19 | Speakers at the same conference | A | C | build | 8-15 / 9 | new |
| LK20 | Off-season warnings and raises reach the peers | A | A | have | 12-20 / 4.5 | F124 EV39 |
| LK21 | The broker changed twelve targets, not this one | A | B | have | 8-15 / 4.5 | F145, F146 |
| LK22 | Next in the analyst's queue | A | A | have | 15-25 / 5 | F146 EV130 |
| LK23 | Inside a batch of new coverage: the best against the worst | A | B | have | 15-30 / 5.5 | F144 EV129 |
| LK24 | Unanimity breaks | A | A | have | 20-35 / 5.5 | F144 EV129, EV133 |
| LK25 | Analyst comments without a rating or a target | A | B | have | 10-20 / 7 | F145 EV128, F130 |
| LK26 | The broker defends the stock after a fall | A | B | have | 15-30 / 5 | new |
| LK27 | The analysts say nothing | A | A | have | 10-20 / 4 | F15, F62 |
| LK28 | A plant stops, prices rise: the rivals gain | A | B | have | 10-25 / 8 | EV152 (never run) |
| LK29 | A recall helps the device next door | A | C | have | 15-30 / 7 | F73 EV155 |
| LK30 | Contract awards at 17:00 | A | C | have | 8-15 / 5 | F117 EV40 |
| LK31 | Write-downs come in groups | A | C | have | 15-30 / 7 | F132 |
| LK32 | A rival's default: contagion or gift | A | C | have | 20-40 / 6 | new |
| LK33 | The bid falls through, the peers give back | A | C | have | 20-40 / 6 | F72 EV37 |
| LK34 | The activist wins one, the others are repriced | A | C | have | 20-50 / 7 | LL40 (never run), F136 |
| LK35 | Forty-five days after the quarter: the position nobody knew | A | B | have | 10-25 / 6 | new |
| LK36 | The report on one, the fear for all | A | C | have | 20-40 / 6 | F110 EV41 |
| LK37 | One probe is a company, two are an industry | A | B | have | 15-30 / 6 | F107 EV53 |
| LK38 | The first cut in the industry | A | C | have | 15-30 / 6 | F114 EV34 |
| LK39 | Several reporters on one evening: add them up | A | B | have | 15-25 / 4.5 | F67 LL25, LL21 |
| LK40 | Some names are always late | A | A | have | 15-22 / 4.5 | F51 LL4, F67 |
| LK41 | Some reporters matter, most do not | A | A | have | 15-25 / 4.5 | F67 LL25 |
| LK42 | Read whether the surprise is about demand or about the company | A | B | have | 12-20 / 4.5 | F67, LL2 (never run) |
| LK43 | The first report of the season | A | B | have | 15-22 / 4.5 | F67, F126 |
| LK44 | Crowded evenings and macro mornings | A | A | have | 14-22 / 4.5 | EV68, EV148 (never run) |
| LK45 | The analyst is busy tonight | A | B | have, build | 15-22 / 4.5 | F146 |
| LK46 | Mentioned tonight, or left out | A | B | have | 12-18 / 4.5 | F70 EV150 |
| LK47 | No trade at all before the open | A | A | have | 15-25 / 4.5 | F103, F67 |
| LK48 | One number: the move still to come | A | A | have | 18-30 / 4.5 | F67, F70, F146 |
| LK49 | The peers' verdict on the reporter | A | A | have | 15-30 / 6 | F120, F68 |
| LK50 | The conference call starts after the open | A | A | have, build | 10-20 / 7 | F119, F123 |
| LK51 | The peer waits for the call | A | B | have, build | 6-12 / 7 | F67 LL23 |
| LK52 | Links over the weekend | A | C | have | 12-18 / 4.5 | F103 |
| LK53 | A large jump on heavy volume that nobody explains | A | A | have | 25-40 / 6 | F75 control, F130 |
| LK54 | Peers' nights and peers' days | A | B | have, build | 3-5 / 2.7 | F16 TS92 |
| LK55 | Bond funds are slow: more funds, longer holds | A | A | small build | 8-15 / 3 | F151 TS17 |
| LK56 | The dollar and the share of sales abroad | A | C | small build | 4-8 / 3 | F153 |
| LK57 | China moves at night, exposed names open late | A | B | small build | 8-15 / 4.5 | F1, F153 |
| LK58 | The users of a commodity react last | A | B | small build | 6-12 / 4 | F149 LL90 |
| LK59 | After the Fed, credit does not catch up, it falls further behind | A | C | small build | 5-10 / 2.5 | F151 EV146 |
| LK60 | Suppliers after a customer's shock: more links, one daily trade | B | A | have, build | 25-40 / 5.5 | F69 LL29 |
| LK61 | Peers of a rating change, through the auctions | B | A | have | 10-15 / 5 | F146 LL33 |
| LK62 | Strong events through text peers, small names, auctions only | B | A | have | 12-20 / 5 | F70 EV150 |
| LK63 | Morning reporters' peers: enter at the close, hold two days | B | B | have | 6-10 / 4.5 | F67 LL23 |
| LK64 | Pairs that split during the day: trade the quiet leg, leave at the auction | B | A | have | 12-16 / 5 | F63 LL57 |
| LK65 | One reversal book instead of six | B | A | have | 10-14 / 5.5 | F62, F63, F65 |
| LK66 | Small lead-lag edges, one trade a day at the close | B | A | have | 5-8 / 2.7 | F15, F50, F54, F92, F93 |
| LK67 | Use link scores to time trades we make anyway | B | A | have | 1.5-3 / 0 | F15, F16, F54, F92 |
| LK68 | Large day moves without news go on after the close | B | B | have | 7-10 / 3.4 | F15 TS90 |
| LK69 | Takeover rivals: fewer, closer, through the auction | B | B | have | 25-45 / 6 | F72 EV37, LL35 |
| LK70 | IWM behind SPY, in the last hour | B | C | have | 3-5 / 2 | F53 LL16 |
| LK71 | Financing for a company that burns cash | B | B | have | 20-40 / 7 | F117 EV85 |
| LK72 | Insiders with a record at other companies | B | C | have | 45-60 / 5.5 | F138 EV110, EV111 |
| LK73 | Is the peer's option market expecting something? | C | B | buy | 12-20 / 9 | F67 |
| LK74 | Options of the quiet neighbour trade first | C | B | buy | 15-30 / 9 | F108 |
| LK75 | Skew moves in the supplier before the stock does | C | C | buy | 20-40 / 6 | F69 LL29 |
| LK76 | The size of the move that options price for the next reporter | C | C | buy | 10-20 / 5 | F127, F120 |


## The ten I would test first, in order

1. **LK1, coverage graph on overnight reports.** It builds the table that eight other theses need.
2. **LK60, customers' shocks with more links.** Largest unspent net edge of my lens; only breadth is missing.
3. **LK61, peers of rating changes through the auctions.** One lever, an existing rule, an afternoon of work.
4. **LK20, peers of off-season guidance.** Strong event, never sent through a graph.
5. **LK64, same-day pairs after 11:00.** Already positive after cost in round 3.
6. **LK18, foreign reporters.** New events and new sources; needs 150 more tickers.
7. **LK50, conference calls after the open.** A new clock time for about 2,000 events a year.
8. **LK47, peers nobody traded before the open.** Decides what "has not reacted" means, for all link trades.
9. **LK55, funds of illiquid bonds.** Cheap, unrelated to the rest, clean new instruments.
10. **LK53, unexplained jumps on heavy volume.** Draws the line between reversal and drift.

Then LK48, once the single results are in, and LK66 with LK67 as the home for all edges under 5 bp.

**Sources for the papers and vendors.** Seen only as search summaries, none opened in full: [Ali and Hirshleifer 2020](https://www.nber.org/papers/w25201); [Burt and Hrdlicka 2021](https://econpapers.repec.org/RePEc:cup:jfinqa:v:56:y:2021:i:8:p:2634-2658_2), who warn that part of the link effect is shared momentum, a reason for the short holds here; linked firms' night and day returns, "Decoding Spillover" ([journal manuscript](https://jfqa.org/wp-content/uploads/2025/10/25681_Decoding_Spillover_JFQA_MS.pdf)); [Green, Jame, Markov and Subasi](https://www.shareholderforum.com/ACCESS/Library/20150910_Green-Jame-Markov-Subasi.pdf). Vendors: [option minute bars](https://massive.com/docs/flat-files/options/minute-aggregates), [option quotes](https://massive.com/docs/flat-files/options/quotes.md), [ThetaData tiers](https://docs.thetadata.us/Articles/Getting-Started/Subscriptions.html), [ORATS](https://orats.com/one-minute-data), [IVolatility](https://www.ivolatility.com/doc/intraday_data_guide_mar18.pdf). All other papers are cited from memory and should be checked before anyone relies on them.
