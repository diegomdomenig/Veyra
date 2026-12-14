# Intraday ideas, round 2: information and events lens (Fable 5.2, 2026-12-13)

Ideas only: nothing has been tested yet, and every expected gross is the agent's prior, not a result. Literature figures are quoted from memory and need checking.

## Context from the agent's read-only counts

- **When news arrives.** 76% of scored articles and about 85% of 8-Ks arrive between the close and the open. The running 8-K test covers only 09:30-15:30 acceptances. In 2012-2019 there are about 61,000 non-earnings 8-Ks accepted overnight on member-days, against about 12,400 in the session. About 44,000 of the overnight ones have no Jev-scored article from 3 hours before to 18 hours after.
- **EDGAR events with acceptance times, universe counts 2012-2019:**

  | event | in session (09:30-15:30) | overnight |
  |---|---|---|
  | Form 4 open-market purchases of $250k or more | 1,224 | 5,897 |
  | original 13D | 168 | 637 |
  | 13G to 13D switches | 26 | 95 |
  | NT 10-K / NT 10-Q | 100 | 599 |
  | 10-Q (all our CIKs) | 10,537 | 26,693 |

- **The 14:55-close hole.** Articles from about 14:55 to the close are traded by neither J-C nor J-A: 1,004 articles with conf ≥ 0.8 that are not earnings or price commentary.
- **Unused Benzinga channels:**

  | channel | articles |
  |---|---|
  | rumors | 45k |
  | options | 17.9k |
  | hedge funds | 13.1k |
  | cnbc | 11.1k |
  | short ideas | 10k |
  | movers | 82.7k |
  | offerings | 21k |
  | contracts | 29.9k |

## Conventions used in the specs

- **σ:** 63-session daily volatility through d−1. **σ_on:** the same for overnight returns.
- **Pre-market gap z:** (last trade at or before 09:25 over the previous close, minus SPY's) / σ_on. This is built in `alphas/_auction_data.py`.
- **MOO→MOC:** opening-auction print to the official close, 1 bp a side, SPY-hedged at the auctions (`alphas/auction.py`). Check the order cutoffs.
- **"+1 min":** `minute_events.MSpec(delay=1, width=3)`.
- **Jev custom:** a new question set under a new `PROMPT_VERSION`. SEC text is public; Benzinga text must be masked. The whole list needs about $10-12.
- **Shared infrastructure needed:**
  - an exit at the closing auction and at the next open in `minute_events`;
  - a helper that turns an overnight event table into MOO→MOC trades.

## A. Make the known news edges cheap and fill the holes

1. **Jev-confirmed gap at the auctions.**
   - **Trigger:**
     - a Jev article from the previous 16:00 to 09:20, conf ≥ 0.8, not earnings or price commentary;
     - a pre-market gap of |z| ≥ 2 that agrees with Jev's direction;
     - at least 2,000 shares traded 08:00-09:25;
     - one trade per name-day.
   - **Trade:** MOO→MOC. Variants: z ≥ 3; exit at the next open; no gap filter (J-A at the auctions).
   - **Expected:** 20-25 bp gross at about 2.6 bp cost.
   - **Pitfalls:** the article and the pre-market print must come before 09:25. Show costs at 3 bp a side as well. J-B was −10 bp in 2019.
   - **Kill:** gross below 12 bp, fewer than 6 of 8 years positive, or more than 30% of trades capped.
   - **Effort:** S.
2. **The last-hour news hole.**
   - **Trigger:** a Jev article 14:55-15:40, conf ≥ 0.8 (variant p ≥ 0.6). Add 8-Ks accepted 14:30-15:40.
   - **Trade:** MOC to the next MOC (variant: the next MOO).
   - **Expected:** 5-8 bp against 2 bp.
   - **Kill:** below 4 bp, or t below 1.5.
   - **Effort:** S.
3. **Fresh or confirmed.**
   - **Split:** J-C trades by m, the side-signed, hedged return from −30 to −1 minutes, in time-of-day σ units, into three cells:
     - fresh: |m| < 0.5;
     - confirmed: m > 2;
     - contradicted: m < −1.
   - **Trade:** enter at +1 min, exit at the MOC.
   - **Expected:** the confirmed cell 15-20 bp to the close. If the fresh cell drifts more, that argues for buying a wire feed. Exclude price commentary.
   - **Kill:** no cell reaches 14 bp with t above 2.5.
   - **Effort:** S.
4. **LLM "no news" and a news stop for the fades (C1-C3).**
   - **Changes:**
     - (a) treat as no-news any name whose only articles are price commentary, macro or other, or follow-up or commentary with materiality ≤ 1;
     - (b) drop names with an 8-K since the previous close;
     - (c) after entry, exit at the next bucket when a new article of materiality ≥ 2 arrives.
   - **Expected:** 1-3 bp more per trade and about 15% more trades.
   - **Kill:** the stop adds less than 1 bp, and the widened set's gross falls below C1's.
   - **Effort:** S.
5. **Gap anatomy.**
   - **Split:** the overnight return into after-hours, 04:00-08:00, 08:00-09:25, and the jump into the auction print. A "traded gap" is mostly made on extended-hours volume; an "auction gap" mostly appears at the print.
   - **Predictions:**
     - no-news auction gaps fade hardest;
     - no-news traded gaps do not fade;
     - news gaps still building after 08:00 continue most.
   - **Expected:** C3's auction-gap subset above 30 bp, against 19 bp pooled.
   - **Kill:** no class differs from its parent by 5 bp with t above 2.
   - **Effort:** S-M.

## B. EDGAR as the primary wire

6. **Overnight 8-Ks scored at source, and orphans.**
   - **Trigger:** non-2.02 8-Ks accepted 15:50 to 09:20, scored with the `eightk.units` text, conf ≥ 0.8.
   - **Trade:** MOO→MOC. Variants: orphans only (no article); materiality ≥ 2; fresh (report date within one business day); pre-market gap agrees at |z| ≥ 1.
   - **Size and cost:** about 61k units, roughly $3 of Jev.
   - **Expected:** 8-15 bp, 2-3 a day.
   - **Kill:** below 5 bp, or t below 2.
   - **Effort:** S-M.
7. **Burial score.**
   - **Score:** one point each for:
     - accepted after 17:30;
     - Friday or pre-holiday evening;
     - later than the firm's own 90th-percentile filing hour;
     - filed on the deadline day;
     - a "bad" item (5.02, 4.01, 4.02, 2.05, 2.06, 1.02, 3.01, 2.04);
     - no EX-99 attached.
   - **Trade:** score ≥ 3, short MOO→MOC. A second version interacts the score with a Jev "down" call.
   - **Expected:** 5-10 bp alone, 15-25 bp with Jev.
   - **Kill:** below 4 bp, and no monotone pattern in the score.
   - **Effort:** S.
8. **Typed 8-K events with signs fixed in advance.**
   - **Classes (Jev custom on the item text), all short:**
     - abrupt CFO or chief-accounting-officer exit with no successor;
     - covenant waiver or forbearance;
     - auditor resignation with reportable events;
     - non-reliance (4.02);
     - deficiency notice (3.01);
     - acceleration (2.04).
   - **Trade:** +1 min to the MOC in session, MOO→MOC overnight.
   - **Expected:** 20-60 bp, about 0.75 a day pooled.
   - **Kill:** pooled below 10 bp, or t below 2.
   - **Effort:** M.
9. **The diff reader: new sentences in 10-Qs and 10-Ks.**
   - **Trigger:** sentences with token-Jaccard below 0.5 against the prior comparable filing, excluding sentences that are new across many filers that quarter. Jev scores the new text, with a custom red-flag class:
     - going concern;
     - material weakness;
     - investigation or subpoena;
     - covenant breach;
     - customer loss;
     - impairment trigger.
   - **Trade:** red flags, or materiality ≥ 2 "down" at conf ≥ 0.8; +1 min or MOO to the MOC; variant +5 sessions. Exclude earnings sessions.
   - **Expected:** 100-150 flagged filings a year at 20-50 bp.
   - **Kill:** below 10 bp, or fewer than 300 flagged events.
   - **Effort:** L (M with risk factors and MD&A only).
10. **Late-filing notices (NT 10-K, NT 10-Q).**
    - **Trigger:** 716 in the universe. Jev classifies the reason: accounting or auditor, deal or systems, administrative.
    - **Trade:** short at +1 min or the MOO, to the MOC; variant +5 sessions.
    - **Expected:** 50-100 bp, about 90 a year.
    - **Kill:** below 20 bp.
    - **Effort:** S.
11. **Insider purchases at acceptance.**
    - **Trigger:** Form 4 code P, not a plan trade, $250k or more ($100k or more for a CEO or CFO), excluding fund 10% owners. Legs:
      - buys after a 5-day drop of 2σ;
      - a second insider within 5 sessions;
      - the first purchase in two years.
    - **Trade:** +1 min to the MOC, or MOO→MOC.
    - **Expected:** 20-40 bp on days 0-1, about 3.5 a day.
    - **Kill:** in-session gross below 8 bp and overnight gross below 6 bp.
    - **Effort:** S.
12. **The activist ladder.**
    - **Triggers:**
      - an original 13D by a serial filer (counted point in time);
      - a 13G to 13D switch;
      - a 13D/A whose Item 4 changes: board demand, call for a sale, deal opposition, settlement, stake up, exit;
      - a new 13G by an active manager.
    - **Trade:** +1 min or MOO, to the MOC and +3 days.
    - **Expected:** 50-150 bp for originals, 30-80 bp for escalations, 150-250 a year.
    - **Pitfalls:** many 13Ds follow a public letter, so measure the move before acceptance.
    - **Kill:** below 30 bp to +3 days, or t below 2.
    - **Effort:** M.
13. **Equity-offering fade.**
    - **Trigger:** overnight offerings, typed by Jev: primary or secondary, bought deal, size. Gap at the open of −2σ or worse.
    - **Trade:** buy MOO, exit at the MOC and +3 closes. A separate event study on at-the-market programmes.
    - **Expected:** 30-80 bp for secondaries and bought deals, 150-250 a year.
    - **Kill:** below 15 bp, or t below 1.5.
    - **Effort:** M.
14. **Convertible issuance hedging.**
    - **Trigger:** convertibles of at least 3% of market cap, with no concurrent buyback.
    - **Trade:** short MOO→MOC on the pricing day, then buy at that close and hold 5 sessions.
    - **Expected:** 50-150 bp reversal, 30-60 a year.
    - **Kill:** reversal below 30 bp, or t below 1.5.
    - **Effort:** M.
15. **Stock-deal acquirer pressure.**
    - **Trigger:** the acquirer in a stock or mixed deal worth at least 10% of its market cap, announced overnight.
    - **Trade:** short MOO→MOC; variant +2 closes.
    - **Expected:** 20-50 bp, 20-40 a year.
    - **Kill:** below 15 bp.
    - **Effort:** M.

## C. Earnings

16. **Headline window against call window.**
    - **Trigger:** the call start time parsed from the EX-99 release. The headline move runs from the close to the call start; the call move covers the next 75 minutes. Trade when the signs differ, the call move is at least half the headline move and at least 1σ, and call-window volume is 0.2% of ADV or more.
    - **Trade:** MOO→MOC in the call's direction.
    - **Expected:** 20-30 bp, about 2 a day in season. Report the gross outside the earnings book's legs.
    - **Kill:** below 10 bp, or below 5 bp outside those legs.
    - **Effort:** M.
17. **Distraction.**
    - **Split:** idea 1, J-A and the earnings book by terciles of how many universe names report that morning, the same-industry count, macro-release days and Fridays.
    - **Expected:** J-A rises from about 12 bp to 16-18 bp in the busy tercile.
    - **Kill:** tercile spread below 4 bp.
    - **Effort:** S.
18. **Typed read-through to peers.**
    - **Labels:** Jev labels the source event's driver: industry demand, costs, execution, share shift, one-off.
    - **Peers:** the top five 10-K text peers and named competitors.
    - **Sign:** the same for industry and cost drivers, the opposite for share shift.
    - **Trade:** when the peer has made less than half the implied move by 09:25: MOO to the MOC and the next close.
    - **Expected:** 10-15 bp on the typed subset, against 3.8 bp untyped.
    - **Kill:** below 6 bp, or the share-shift subset shows no opposite sign.
    - **Effort:** M.

## D. Analysts

19. **The analyst echo.**
    - **Step 1:** measure how often a downgrade article arrives before the next 09:20 after a Jev-negative, material day with a return of −3σ or worse.
    - **Legs:**
      - E1: short at that day's MOC, cover at the next MOO;
      - E2: if the echo arrived and the gap is a further −1σ, buy MOO→MOC;
      - E3: unprompted downgrades, short MOO→MOC.
    - **Expected:** E1 10-20 bp; E2 and E3 20-30 bp.
    - **Kill:** E1 below 5 bp, and the E2-E3 spread below 8 bp.
    - **Effort:** S-M.
20. **Price-target innovation and broker skill.**
    - **Measures:** innovation = target change minus the stock's return since the broker's last target. Skill = the shrunk trailing mean signed next-day return of the broker's past calls.
    - **Trade:** the top or bottom innovation decile with above-median skill and an agreeing gap, MOO→MOC.
    - **Expected:** lifts idea 1's analyst part by 5-10 bp.
    - **Kill:** decile spread below 6 bp.
    - **Effort:** S-M.
21. **Co-coverage spillover.**
    - **Trigger:** a broker's industry-reason rating change with a 2σ gap. Trade the same broker's other covered names in that industry that have no news and have made less than 30% of the implied move.
    - **Trade:** MOO→MOC.
    - **Expected:** 5-8 bp.
    - **Kill:** below 4 bp.
    - **Effort:** M.

## E. Attention and media

22. **Media-pick pop fade.**
    - **Trigger:** `cnbc` and weekend-pick articles labelled buy, sell or mention. A buy with a pre-market gap of +0.5σ or more and no material news: short MOO→MOC; mirror for sells.
    - **Midday leg:** stock up 1σ in the 30 minutes before a midday-show article, short at +5 min to the MOC.
    - **Expected:** 10-20 bp, 3-6 a day.
    - **Kill:** below 5 bp, or t below 2.
    - **Effort:** S-M.
23. **Celebrity 13F pop fade.**
    - **Trigger:** `hedge funds` articles near the 13F deadlines that name a new position, with a pre-market gap of +1σ or more.
    - **Trade:** short MOO→MOC.
    - **Expected:** 10-25 bp, about 300 a year.
    - **Kill:** below 6 bp, or negative in 4 of 8 years.
    - **Effort:** S.
24. **Wikipedia attention spike.**
    - **Trigger:** views in the top 2% against their own 28-day median, a day return above +1σ, and no material news or earnings.
    - **Trade:** short MOO→MOC on the first session the views are known.
    - **Expected:** 5-10 bp, 10-20 a day.
    - **Kill:** below 4 bp, or under 2 bp after controlling for the auction composite.
    - **Effort:** S.
25. **Movers-list fade.**
    - **Trigger:** names on a midday `movers` list with no fundamental article: fade from +5 min to the MOC. Compare with C1 events matched on move size and time that are not on a list.
    - **Kill:** listed minus matched below 4 bp.
    - **Effort:** S.
26. **Rumour grading.**
    - **Grading:** sourcing (major outlet, trade press, chatter, denial) and whether the article is a first report.
    - **Legs:** fade chatter after a 2σ pop in the prior 30 minutes, at +5 min to the MOC and +3 days; follow well-sourced first reports.
    - **Expected:** 30-60 bp for the fade, at half size because of takeover tail risk.
    - **Kill:** below 20 bp, or the worst 5% of trades lose more than six times the mean gain.
    - **Effort:** M.

## F. Context: who was positioned

27. **Pre-positioning.**
    - **Splits of idea 1 and J-A:**
      - no run-up against a run-up in the news direction;
      - positive news after abnormal short volume (could rescue the long side);
      - negative news after abnormal short volume;
      - negative news after retail net buying.
    - **Kill:** no split with a spread above 6 bp at t above 2, after allowing for four tests.
    - **Effort:** S.
28. **The close of a news day.**
    - **Trigger:** news-day names whose retail flow to 15:30 opposes the news and whose price has not reversed.
    - **Trade:** MOC to the next MOC, in the news direction. Also drop news-day names from the close-dislocation fade.
    - **Expected:** 5-10 bp.
    - **Kill:** below 4 bp.
    - **Effort:** S.

## G. Macro, alt data and other sources

29. **Scheduled-release laggards.**
    - **Step 1:** split J4's P&L by distance from scheduled release times (10:00 data, the weekly 10:30 energy reports).
    - **If concentrated:** trade only release windows, with a release-specific beta. A second version uses implied moves from fundamental exposures (foreign revenue, energy costs, leverage).
    - **Expected:** 12-15 bp.
    - **Kill:** under 30% of J4's P&L lies within 20 minutes of a release.
    - **Effort:** M.
30. **Defense awards at 17:00.**
    - **Trigger:** an award of at least 0.5% of trailing revenue, not a modification, with no `contracts` article in the prior 5 days.
    - **Trade:** MOO→MOC; variant +3 days.
    - **Expected:** 10-30 bp, 100-150 a year.
    - **Kill:** below 8 bp.
    - **Effort:** S.
31. **News-halt reopen.**
    - **Data needed:** halt times. The exchanges publish halt history free, depth to be checked; otherwise infer halts from gaps in the minute bars.
    - **Legs:** follow a material news halt with an agreeing Jev article from +2 min to the MOC; fade volatility pauses without news.
    - **Expected:** 30-80 bp, 100-200 a year.
    - **Kill:** below 20 bp, or fewer than 300 events.
    - **Effort:** M.
32. **Short-seller reports.**
    - **Labels:** new fraud or accounting reports against valuation opinions; seller credibility from the trailing returns of its earlier targets.
    - **Legs:** credible: short at +5 min to the MOC and +2 days. Not credible: fade.
    - **Expected:** 40-100 bp, 30-60 a year.
    - **Kill:** below 30 bp, or fewer than 200 events.
    - **Effort:** M.
33. **Options-alert articles.**
    - **Trigger:** parsed unusual-options headlines of $250k or more.
    - **Trade:** follow or fade, 60 minutes and to the close.
    - **Expected:** 3-6 bp; likely only a confirmation feature.
    - **Kill:** below 6 bp.
    - **Effort:** S.
34. **Customer shock to concentrated suppliers.**
    - **Trigger:** a negative customer gap of −2σ or worse; suppliers with at least 10% of revenue from it and less than half the implied move.
    - **Trade:** MOO→MOC.
    - **Expected:** low prior, 5-10 bp.
    - **Kill:** below 5 bp.
    - **Effort:** S.
35. **Alt-data event sweep.**
    - **Event tables:**
      - FDA approvals with no `fda` article;
      - device PMA approvals;
      - patent-grant Tuesdays with many claims;
      - trial terminated or results posted.
    - **Trade:** MOO→MOC and +3 days, each with its own kill at 8 bp.
    - **Effort:** S. Low prior.

## The agent's top 10 (expected value × probability)

1. Idea 1, Jev-confirmed gap at the auctions. The gross is known; only the venue changes, which saves about 10 bp.
2. Idea 6, overnight 8-Ks at source. Five times the filings of the running test, for about $3.
3. Idea 4, LLM "no news" and a news stop for the fades.
4. Idea 5, gap anatomy.
5. Idea 16, headline against call window.
6. Idea 19, the analyst echo.
7. Idea 9, the diff reader.
8. Idea 12, the activist ladder, with idea 11.
9. Idea 13, offering fade, with idea 14.
10. Idea 3, fresh or confirmed.

Ideas 17 and 27 are slices of idea 1's trade log and should ride along with it.

## Moonshots

1. **Trade after hours.**
   - Enter in the after-hours session on earnings and scored 8-Ks; exit at the next opening auction.
   - Needs an after-hours cost model from the quote files.
   - **Kill:** the drift from release +10 min to the open is below twice the after-hours cost.
2. **Nowcast news from the tape.**
   - Step 1 is an oracle bound: the drift after the first minute of jumps later confirmed by Jev.
   - If it is 15 bp or more, build a "news is coming" classifier.
3. **SEC comment letters.**
   - About 16k staff letters and 15k responses, released weeks after the review.
   - An LLM classifies what the staff questioned.
   - First, establish the public release time from EDGAR's daily indexes.
4. **Recurring monthly-metric 8-Ks.**
   - About 50 firms; LLM table extraction against a seasonal expectation, traded at the open.
5. **Exact-timestamp public sources.**
   - Presidential posts 2017-2019 classified for company mentions; appellate and patent-board decisions.
   - Small samples, so a reaction-speed study more than a book.
