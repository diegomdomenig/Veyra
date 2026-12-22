# Intraday round 4: options data (OP)

*2026-12-22. Ideas and design only: no downloads, no return statistics. Round-3 numbers are from the digest and `results_2012_2021.md` (2012-2021). I opened none of the closed files. Commit titles and memory notes shown to me at the start say how many of the trades checked on 2022-2023 held, not which ones; I used none of it.*

## Lessons: what round 3 says about options

1. **Options are most useful to us as a ruler and a referee, less as a leading price.** The best-known test (Muravyev, Pearson and Broussard, JFE 2013, 39 liquid stocks) finds that when stock and option quotes disagree, the option quote gives way. So "the option price leads the stock by minutes" is the weakest use, and without quotes we could not measure it anyway (section C2). The ruler: how large a move did the market expect? The referee: did the people who trade volatility treat this move as news?
2. **The referee attacks our largest near-miss.** Moves without news come back, but 1-4 bp against a cost of 5-9. "No news" is our weak spot: it means no article reached us. Goncalves-Pinto, Grundy, Hameed, van der Heijden and Zhu (Management Science 2020) argue that option prices predict stock returns mostly because they anchor value while the stock is under price pressure. That is a reason, written before seeing our table, to split LL51, TS46, EV13 and TS60 by what options did.
3. **A placebo worked as well as the idea.** TS60: stocks down 8% but not 10% recover 37 bp by the close (t 3.8), about as much as at the Rule 201 trigger (42 bp, all). The rule is not the mechanism; exhausted selling is. Option volatility rolling over is the natural timing signal for that.
4. **Signed stock flow gave little.** Hu (JFE 2014) splits stock order imbalance into the part caused by option dealers hedging, which predicts returns, and the rest, which fades. Mixing the two would hide both.
5. **Peers of a reporter move late, and more so in small names** (LL23: 3 bp in ranks 1-500, 16 in 1,001-2,000). Listed options should speed up that reading; names without active options should stay slow. This needs only volume counts.
6. **Pinning and dealer-gamma proxies gave zero** (FL76, TS63, FL5, FL79). Better data can only partly rescue them. I rank these ideas lower than their popularity suggests.
7. **Heavy retail buying is followed by a loss overnight:** TS76, bought at five times normal retail flow, earns -20.6 bp to the next open (t -4.1; -8.4 in 2012-16, -31.4 in 2017-21). Retail call buying is the leveraged version.
8. **Much published option predictability is the borrow fee** (Muravyev, Pearson and Pollet, JFE 2025; working paper before 2024). Every thesis with a short leg here must show its result without names whose options imply a high fee.

## Conventions for all theses

- **Windows.** Massive's tape starts on 2014-06-02. Theses that need it choose on June 2014-2017 and are judged on 2018-2021. Theses that need only a daily 15:46 chain (ORATS, section C3) keep the full 2012-2017 / 2018-2021 split. Checks on 2022-2023 wait for the owner.
- **Clock.** Options trade 09:30-16:00. A 5-minute option bucket is known at its end; the opening-auction decision (09:25) can use only the previous session's options. Open interest (OI) for the previous close is published about 06:30 (ThetaData and Databento documentation). A 15:46 chain is too late for NYSE closing orders before March 2019 (cut-off 15:45), so those rules trade from 15:50 in the continuous market or at the next open. Early closes are skipped.
- **"Active options":** at least 100 contracts a day (20-session median through d-1) and trades on 15 of the last 20 sessions.
- **IM (implied move):** the one-day move priced for an event, from two expiries. With annual at-the-money (ATM) variances v1, v2 and times T1 < T2, both after the event: event variance = (v1 - v2) / (1/T1 - 1/T2); IM = 0.8 times its square root (Dubinsky, Johannes, Kaeck and Seeger, RFS 2019, use this idea). With no event, IM is the ATM one-day move.
- **dIV:** change of fitted 30-day ATM volatility, less what the stock's return normally does to it (a rolling 60-day beta, separate for ups and downs).
- **ODF (option delta flow):** the sum of sign x contracts x 100 x delta x stock price, over dollar volume. Signs come from section C2.
- **Needs** codes: **N** counts only; **IV** volatility from trades; **S** signed trades; **Q** quotes; **OI** open interest. "Without" says what is lost.
- **Default hedge:** sector ETF. Costs are round 3's modelled round trips. Expected figures are my judgement, not estimates from data.

---

# Part A. New theses

#### OP1 · The opening gap measured in units of the implied move
- **Story:** The straddle states before results what size of surprise is normal for this name on this day. A gap well beyond it is news nobody priced, and slow holders adjust over days; a gap inside it is the lottery everyone bought. Past volatility is a poor substitute because event risk varies by quarter.
- **From:** new; F122 EV61 and F119 EV54 (reporters' own gaps: 3-6 bp, t near 2) used past volatility.
- **Rule:** Evening and morning reporters with active options. IM from the last chain before the release. R = sector-hedged gap / IM. R > 1.25: follow at 09:35. Exit same close or third close.
- **Variants and control:** R > 1.25 to the close; to 3 sessions; R > 1.75; R < 0.4 with a gap over 1%, faded. Control: the same cut on gap / past earnings-day volatility, excluding names both rules select.
- **Expected:** 20-40 bp over 3 sessions, 3-6 trades a day in season; cost 9-14. Strongest in ranks 300-1,500. Refuted if the control does as well.
- **Data:** to buy. Needs IV. Without quotes: IM error about 10-15% in ranks 1-500, unusable for most of 1,001-2,000. A 15:46 NBBO chain solves this.
- **Priority:** A. A clean test of the ruler; also the unit used by OP33 and OP36.

#### OP2 · Results are out but the volatility did not collapse
- **Story:** After a scheduled release, event volatility should vanish at once. If 30-day volatility is still high at 10:00, traders see the question as open (guidance unclear, financing, restatement), and the first price is incomplete.
- **From:** new.
- **Rule:** Reporters with active options. Crush ratio C = (IV before - IV at 10:00) / (IV before - IV expected without the event). C < 0.5: follow the 09:30-10:00 residual at 10:05 to the close. C > 0.9: no trade.
- **Variants and control:** to the close; to the next close; C < 0.25; C > 0.9 faded. Control: names with C > 0.9, followed.
- **Expected:** 10-20 bp, 2-4 a day in season, cost 9-13. Refuted if C does not order the returns.
- **Data:** to buy. Needs IV within the first half hour; ranks 1-600 only.
- **Priority:** B: good story, small sample.

#### OP3 · A graph of links drawn by the options market
- **Story:** Traders who know that Y's results matter for X buy X options that expire just after Y reports, and X's volatility falls when Y has spoken. That reveals links no filing or industry code shows, and their strength. The stock market reads them late, as with our other link graphs.
- **From:** new. F67, F68 and F70 showed that read-across works on text, industry and correlation graphs. Hann, Kim and Zheng (Review of Accounting Studies 2019) find that peers' implied volatility moves with the first announcer's.
- **Rule:** For each pair (X, Y), the link L = the average fall in X's IV, net of its sector's, on Y's last 4-8 result dates (past only). Keep X's top 5 Y with t > 1.5. When Y reports with |R| > 1 (OP1), trade X in Y's direction times the learned sign of their past co-move: opening auction for evening reporters, 09:45 for morning ones, if X's own gap is under a third of the normal response. Exit at the close.
- **Variants and control:** to the close; next close; only pairs absent from the text and industry graphs; weighted by L. Control: pairs with the same return correlation and no volatility response.
- **Expected:** 10-20 bp, 5-15 a day in season; cost 4.5 by auction, 9-13 at 09:45. The new-pairs variant is the real test.
- **Data:** to buy; a daily chain is enough. Needs IV; ranks 1-1,000 for X.
- **Priority:** A. A new link graph feeds the mechanism with our best record.

#### OP4 · The peer's volatility has moved, its price has not
- **Story:** When A shocks, dealers in B's options reprice at once, because they are paid to think about linked risk. If B's volatility jumps and B's price stays put, the market has said "this matters for B" but not yet which way; A's sign says which.
- **From:** new; F48 LL1 and F70 EV150.
- **Rule:** A moves 3 sigma in 15 minutes with news. B is among its text or OP3 peers. dIV(B) in the top 5% of its own history within 15 minutes, |B's residual| < 0.5 sigma. Trade B with A's sign (learned sign for rivals) until the close.
- **Variants and control:** 60 minutes; close; next close; B's IV up 2 points or more. Control: the same pairs with dIV(B) near zero.
- **Expected:** 8-15 bp, 3-8 a day, cost 7-10. Refuted if the control matches.
- **Data:** to buy. Needs IV at 5 minutes: B in ranks 1-400 only, where lead-lag is weakest. That conflict caps the idea.
- **Priority:** B.

#### OP5 · The event date moves in the option curve before we know it
- **Story:** The bump in the term structure sits between the expiries around the expected event. When it moves to a later expiry with no announcement, the market has learned of a delay; delays of results or decisions are bad news that companies state late.
- **From:** new; F133 EV70 (overdue results, short 5 sessions: 12.8 bp, t 1.3) used calendar rules.
- **Rule:** Names with weekly expiries, 15 sessions before the expected results. Kink = the expiry interval with the largest event variance. If it moves later by an interval on two consecutive closes, short at the next open for 5 sessions or until a date is announced.
- **Variants and control:** later; earlier (long); without a published date; biotech with no results due (trial or agency dates). Control: kink moves in the week after a date is announced.
- **Expected:** 20-40 bp over 5 sessions, 0.5-1 a day, cost 5. Refuted if the kink moves only after public dates.
- **Data:** to buy; daily chain. Needs IV on 3-4 weekly expiries: about 300-500 names.
- **Priority:** C: elegant, few names, noisy trigger.

#### OP6 · The first half hour of option trading after overnight news
- **Story:** Informed traders who analysed the release overnight get leverage at 09:30. Bergsma, Fodor, Singal and Tayal (Financial Management 2020) report that signed option-to-stock volume in the first 30 minutes predicts the rest of the day, more for small, volatile and wide-spread stocks and after overnight earnings.
- **From:** paper; F119 EV54 (stock flow in the same window: 3 bp) is the stock-only version.
- **Rule:** Names with overnight news or results and active options. At 10:00, ODF of 09:30-10:00 against its 60-day distribution; top and bottom 10% traded with the flow from 10:00 to the close.
- **Variants and control:** news names; results only; all names; flow against the stock's move so far. Control: unsigned option volume in the same names.
- **Expected:** 10-15 bp on news days, 10-20 a day, cost 8-12. Strongest in ranks 500-1,500, where the options are thin. Refuted if ODF adds nothing beyond the stock's own first half hour.
- **Data:** to buy. Needs S. Without quotes I expect 65-75% correct signs instead of 80% or more, so roughly half the edge.
- **Priority:** A: published, intraday, and exactly our horizon.

#### OP7 · Split stock order flow into option hedging and the rest
- **Story:** A dealer who sells calls buys stock within seconds. That flow carries the option buyer's information; the rest of the imbalance is mostly liquidity demand that fades (Hu 2014). Our signed flow mixed the two.
- **From:** paper; F80, F88 and F92 (signed flow: about 0-1.5 bp).
- **Rule:** Each 5 minutes: hedge flow H = ODF; residual flow U = stock imbalance less its regression on H (60-day rolling). At 10:30, 12:30 and 15:30, rank within sector: long high H, short high U. Hold to the close; from 15:30, to the next open.
- **Variants and control:** H followed; U faded; both; both in one daily close-to-open book. Control: H built from options with shuffled signs.
- **Expected:** 3-6 bp to the close, 5-8 overnight, against 6-8 and about 3. Broad (500 names), so useful as a feature even below cost.
- **Data:** to buy (ODF) plus `trade_buckets`. Needs S. Without quotes: attenuated but unbiased if errors are random.
- **Priority:** A: it explains an unexpected zero.

#### OP8 · Options on the leader speak for the peers that have none
- **Story:** A trader with an industry view uses the most liquid options in the group. The leader's stock is efficient, but the small peers without options hear of it hours later. Shadow trading (Mehta, Reeb and Zhao, Accounting Review 2021) is the extreme case.
- **From:** new; F92 LL104 (peers' stock flow: 2.4 bp in ranks 1,001-2,000, t 4.4 over all).
- **Rule:** Leader: largest option dollar volume in the text-peer group. Its ODF over the day to 15:30 beyond 3 sigma, its own residual under 1 sigma, no news. Buy or sell peers without active options, ranks 501-2,000, in the closing auction; exit at the next close.
- **Variants and control:** closing auction to next close; to next open; 11:00 to close; two leaders agree. Control: peers with active options.
- **Expected:** 8-15 bp, 10-20 a day in 3-5 groups, cost 3-5 by auction. Refuted if peers with options respond equally.
- **Data:** to buy. Needs S, only in about 200 liquid leaders, where signs are best.
- **Priority:** A: liquid options, illiquid target, auction execution.

#### OP9 · Expiry Friday: a break through a strike crowded with same-day contracts
- **Story:** Contracts opened today and expiring today have extreme gamma. If customers are long them, dealers are short and must chase a break through the strike until the close. Same-day volume shows the crowd without open interest.
- **From:** new; F167 (pinning at assumed strikes: zero) lacked the crowd measure.
- **Rule:** Fridays from 2015 (later also SPY, QQQ, IWM on other days). At 14:30, strike K within 1% of the price with same-day volume x 100 above 5% of the stock's day volume. A 5-minute close through K by 0.15%: trade with the break, exit in the closing auction; stop at K.
- **Variants and control:** stocks; ETFs; from 13:30; only if signed flow shows customers net bought. Control: the same distance through a strike with volume under 1%.
- **Expected:** 6-12 bp, 5-20 names each Friday, cost 3-5 (ranks 1-200). Refuted if heavy strikes hold the price instead (then the pin side wins; report it).
- **Data:** to buy. Needs N by strike and minute; S helps for direction.
- **Priority:** B: the sign depends on who is long.

#### OP10 · Brokers close customers' expiring options in the last hour
- **Story:** Retail brokers force out expiring positions that a customer cannot afford to exercise, typically in the last hour. Selling in-the-money calls hands dealers long delta they hedge by selling stock: predictable, uninformed pressure that ends at 16:00. (Broker practice is from memory; check the published policies for each year.)
- **From:** new.
- **Rule:** Fridays 2018 on. Names in the top 10% of small-lot (up to 10 contracts) call volume in this week's expiry, price 0-3% above a strike with heavy volume. Short at 14:55, exit at the close; a separate leg buys the close and sells the next open.
- **Variants and control:** short leg; reversal leg; puts mirrored; 14:25 start. Control: the same names on Thursday.
- **Expected:** 5-12 bp each leg, 5-15 names a week, cost 4-6. Refuted if Thursday looks the same.
- **Data:** to buy. Needs N and trade size; S confirms selling.
- **Priority:** B: mechanical and testable; short sample.

#### OP11 · Assignment Monday
- **Story:** When a stock closes on expiry Friday just below a strike with many open puts, put sellers wake up on Monday owning stock they often did not want or cannot margin. They sell at the open. The mirror: call sellers who were assigned are short and buy back. The flow is known from Friday's close and OI, yet hardly anyone tracks it by name.
- **From:** new. I found no paper in a brief search.
- **Rule:** After each expiry: put-assignment pressure P = OI of puts in the money by 0-3% x 100 / average daily volume; call pressure likewise. Top names with P > 3%: short in Monday's opening auction, exit 10:30; from 10:30, long to the close. Mirror for calls.
- **Variants and control:** first leg; reversal leg; monthly expiries only; small strikes (typical of retail). Control: the same OI with the stock closing just out of the money by the same distance.
- **Expected:** 10-20 bp on the first leg, 5-20 names an expiry, cost about 6-9 (one auction side). Refuted if the control matches, or if market makers hold the short puts (then it is hedged and silent).
- **Data:** to buy. Needs OI. Without it: contract volume accumulated over the option's life, a poor stand-in. No quotes.
- **Priority:** A: a dated, uninformed flow with a sharp control.

#### OP12 · The pinned stock released, found with real open interest
- **Story:** Dealers long gamma at a big strike hold a trending stock still until expiry. On Monday the damper is gone and the held-back trend resumes.
- **From:** F167 FL77: 29 bp over 2 sessions, t 1.5, only 101 trades, because strikes were guessed; names not pinned -17.
- **Rule:** Monthly and weekly expiries. OI at one strike above 10% of daily volume, five closes within 1% of it, and a trend (sector residual) over the 20 sessions before. Buy or sell with that trend at Friday's close, 2 sessions.
- **Variants and control:** monthly; weekly; direction from peers' move during the pin; 5 sessions. Control: equally quiet names with no large strike.
- **Expected:** 15-30 bp, 3-10 an expiry, cost 5.
- **Data:** to buy. Needs OI.
- **Priority:** B: promising parent, still a small sample.

#### OP13 · Hedges decay into expiry week
- **Story:** Customers sell calls and buy puts in large caps. As those options lose value near expiry, dealers' hedges change on a schedule: they buy back stock held against out-of-the-money puts. That predicts drift in names with the most decaying delta.
- **From:** F168 FL78 (large less mid caps in expiry week: 9.2 bp, t 1.4; open to close by leg 4.7, t 3.7).
- **Rule:** From the Friday before monthly expiry, charm flow = the sum over strikes of OI x change of delta to the next session at an unchanged price, with customers assumed short calls and long puts; divided by daily volume. Long top fifth, short bottom fifth within ranks 1-500, close to close, through Thursday.
- **Variants and control:** whole week; Wednesday-Thursday only; close to open; index-put-heavy names. Control: two weeks after expiry.
- **Expected:** 4-8 bp a day, cost about 3 by auction. Refuted if the sign assumption gives no order.
- **Data:** to buy. Needs OI; the sign is assumed.
- **Priority:** C: the assumption carries everything.

#### OP14 · Yesterday's crowd in short-dated calls
- **Story:** Small-lot buying of cheap calls expiring within days is the clearest sign of attention. Dealers' hedging lifts the stock that day; the lift goes overnight and in the next session.
- **From:** new trigger; F89 TS76 (heavy retail stock buying: -20.6 bp to the next open, t -4.1). FL26 is the stock-only relative and is excluded from the claim: names in its top 5% are reported apart.
- **Rule:** At 15:30: volume in calls with delta under 0.35, expiry within 10 days and trades of up to 10 contracts, above 5 times its 20-day median and over half of the name's contracts; stock up on the day; no results within 2 sessions. Short from 15:50 to the next open; second leg open to close.
- **Variants and control:** overnight; next day; without the FL26/TS76 names; borrow fee under 5%. Control: the same surge in trades of 50 contracts or more.
- **Expected:** 15-25 bp overnight, 10-30 a day, cost about 4-5. Main risk: squeezes; cap each name.
- **Data:** to buy. Needs N and size; no signs.
- **Priority:** A: count data, a strong parent, a control that separates retail from size.

#### OP15 · The stock's late price against the options' price
- **Story:** At 15:46 calls and puts imply a stock price. If the stock trades 20 bp above it after a late buying wave, the wave was pressure, and the options do not believe it. It fades by the next morning.
- **From:** paper (Goncalves-Pinto et al. 2020; Cremers and Weinbaum, JFQA 2010, found 50 bp a week for the volatility-spread form, falling over time); F12 TS89 (closing print against late VWAP: 6.6 bp, t 2.1).
- **Rule:** Implied price from the 3-5 pairs nearest the money, 10-60 days, at mid quotes, less its own 20-day mean (this removes borrow and dividends). Deviation beyond 2 of its own deviations and more than the pair's half-spread. Trade towards the options at 15:50-15:55, exit in the next opening auction.
- **Variants and control:** deviation alone; only after a last-hour move that created it; exit 10:30; volatility-spread form. Control: a large deviation that has lasted 5 days (borrow, not pressure).
- **Expected:** 8-15 bp, 20-50 a day, cost 4-5 (one auction side). Refuted if the persistent control does as well.
- **Data:** to buy, 15:46 NBBO chain. Needs Q. From trades it fails outside the top 100 names (section C2).
- **Priority:** A if the quoted chain is bought, otherwise drop.

#### OP16 · A jump in the borrow fee that options imply
- **Story:** Conversions reprice within hours when stock loans are recalled. A fee that jumps while the price rises marks forced covering; a fee that collapses marks the end of a squeeze.
- **From:** new; F43 TS87 (crowded shorts); Muravyev, Pearson and Pollet (JF 2022) extract the fee from options.
- **Rule:** Fee f = parity gap at 20-60 days, net of rates and declared dividends. (a) f up 5 points a year or more in 2 sessions, stock up: long at the next open, 1-2 sessions. (b) f down by half from above 10%, after a rise of 20%: short from the open, 3 sessions.
- **Variants and control:** (a); (b); fee level over 20% alone; with days to cover. Control: fee jumps around ex-dividend dates.
- **Expected:** 30-60 bp, 1-3 a day, cost 10-15 plus the fee itself, which is measured and charged. Refuted net of the fee.
- **Data:** to buy. Needs Q. Our short interest starts only in 2018, so this gives a daily measure back to 2012.
- **Priority:** B; the fee itself (C1) is priority A as an input.

#### OP17 · Puts get dearer while the stock stands still
- **Story:** Someone pays up for downside protection on a quiet day. Steep put skew precedes weak returns (Xing, Zhang and Zhao, JFQA 2010); the intraday change is fresher than the level.
- **From:** paper, in changes.
- **Rule:** At 15:30: change since yesterday of 25-delta put less ATM volatility in the top 2% of its own year and of the day's cross-section, residual within 0.5 sigma, no event within 5 sessions. Short in the closing auction where its cut-off allows, 1-3 sessions.
- **Variants and control:** 1; 3 sessions; ODF from puts agrees; implied fee under 3%. Control: skew steepening in calls (mirror, long).
- **Expected:** 8-15 bp over 3 sessions, 5-10 a day, cost 4-5. Refuted if it disappears in low-fee names.
- **Data:** to buy. Needs IV on two strikes; quotes nearly essential below rank 200.
- **Priority:** B.

#### OP18 · The option market arms itself for a breakout
- **Story:** Volatility rises 2-3 points with no event, no news and no move: someone knows that something is coming, not which way. When the stock then leaves its range, the break is the news.
- **From:** new; F24 TS30 (range breakouts: 14.7 bp, t 5.3, cost 16.8) shows breaks run on.
- **Rule:** dIV in its top 2% at yesterday's close, no known event within the ATM expiry. For the next 3 sessions, the first 5-minute close beyond the prior two-day range by 0.25 sigma is followed to the close.
- **Variants and control:** same close; next close; option volume also 3x; first half hour excluded. Control: the same break after dIV near zero.
- **Expected:** 15-25 bp, 3-8 a day, cost 8-12. Refuted if armed breaks run no further.
- **Data:** to buy. Needs IV daily.
- **Priority:** B.

#### OP19 · Repeated urgent buying of one contract with no news
- **Story:** One sweep is noise. The same out-of-the-money, short-dated series bought on several exchanges, again and again over hours, is somebody with a deadline. Augustin, Brenner and Subrahmanyam (Management Science 2019) find abnormal volume in short-dated out-of-the-money calls before about a quarter of takeovers.
- **From:** paper; F108 EV48 (reported option trades: 10.7 bp to the next close, t 1.5); F85 (stock sweeps: nothing).
- **Rule:** A sweep = the same contract on 3 or more exchanges within 1 second, one direction. Four or more sweeps in one series over at least 60 minutes, premium over $100,000 in total, volume above 5 times normal, no news or results within 5 sessions. Follow the delta at once; exit third close.
- **Variants and control:** calls; puts; ranks 501-2,000; next open instead. Control: one single sweep of the same premium.
- **Expected:** 15-30 bp over 3 sessions with rare large wins, 3-8 a day, cost 7-12. Judge by median as well as mean.
- **Data:** to buy. Needs S, exchange and time stamps, all on the tape from 2014.
- **Priority:** B: persistence is the new part.

#### OP20 · Too many options for the stock's volume
- **Story:** Pessimists who cannot or will not short use options, so high option-to-stock volume precedes low returns (Johnson and So, JFE 2012: about 1.5% a month between extreme deciles). The change on the day should pay within days.
- **From:** paper.
- **Rule:** At 15:30: option volume x 100 / stock volume against its 60-day median, ranked within sector and size fifth, results weeks excluded. Short the top 5%, long the bottom 5%, close to close, 3 sessions.
- **Variants and control:** 1; 3; 5 sessions; low-fee names only. Control: option volume alone, not divided.
- **Expected:** 5-10 bp over 3 sessions, 50 names a day, cost 3-4. Refuted outside high-fee names.
- **Data:** to buy, daily volumes. Needs N.
- **Priority:** B: cheap, broad, well known.

#### OP21 · New positions only
- **Story:** Volume above the strike's open interest must include opening trades; volume in a crowded old strike is mostly closing. Only new positions carry views.
- **From:** new use of a known filter (Pan and Poteshman, RFS 2006, needed proprietary open-buy data, *from memory*).
- **Rule:** OP6's and OP19's signals counted only on series where the day's volume exceeds yesterday's OI. Traded at 15:30 for 1-3 sessions.
- **Variants and control:** new; old; new and next day's OI rose (entry next open, after 06:30); calls only. Control: the old-position flow.
- **Expected:** multiplies the parents' edge by 1.5-2 on a third of the trades.
- **Data:** to buy. Needs S and OI.
- **Priority:** B, after OP6 and OP19.

#### OP22 · Volatility falls after the announcement and stocks are bought all afternoon
- **Story:** After the Fed statement index volatility collapses; dealers short puts buy back hedges and volatility-targeting funds add over hours. The size of the collapse says how much is still to come.
- **From:** new; F156 EV141 (high beta on Fed days: 15.7 bp, t 1.9, small sample).
- **Rule:** Fed days: SPY's 1-5 day ATM volatility at 14:15 less 13:55. Largest falls (top half of the past): long SPY, or high-beta fifths against low, 14:15 to the close or next open. CPI and jobs days from 09:45.
- **Variants and control:** Fed; Fed to next open; CPI and jobs; high beta. Control: the same volatility fall on ordinary afternoons.
- **Expected:** 10-20 bp, about 8 Fed days and 24 others a year, cost 2.
- **Data:** to buy (SPY, QQQ, IWM minutes; small). Needs IV.
- **Priority:** C: too few days to prove.

#### OP23 · A theme bought through options
- **Story:** A fund that likes a theme buys calls on its five liquid names within minutes. The members it could not trade in options follow as the stock buying starts.
- **From:** new; F92.
- **Rule:** 30-minute ODF beyond 2 sigma in 3 or more names of one text cluster, sector ETF within 0.5 sigma. Buy the cluster's untouched members, ranks 301-2,000, to the close.
- **Variants and control:** close; next close; next open by auction; SIC4 clusters. Control: clusters with 3 names of opposing signs.
- **Expected:** 5-10 bp, 10-30 trades a day in bursts, cost 7-12; the auction variant 3-5.
- **Data:** to buy. Needs S in liquid names.
- **Priority:** B: shares its machinery with OP8.

#### OP24 · Something was settled quietly
- **Story:** Volatility drops sharply with no public event and no price move: a risk (a ruling, a financing, a deal date) is gone. Investors who stayed away return over days, and the premium for waiting is earned.
- **From:** new.
- **Rule:** dIV in its bottom 1% at the close, no scheduled event in the last 3 sessions, residual within 0.5 sigma. Long at the next open, 3-5 sessions.
- **Variants and control:** 3; 5; after an IV build-up of 10 sessions; ranks 501+. Control: the same fall straight after results.
- **Expected:** 10-15 bp, 3-6 a day, cost 5. The sign is a guess about risk premia.
- **Data:** to buy. Needs IV daily.
- **Priority:** C.

#### OP25 · Options know the dividend first
- **Story:** Long-dated parity contains the expected dividend. If it implies more or less than the last payment before the board meets, traders expect a change; the stock reacts fully only at the announcement.
- **From:** new trigger for the mechanism of F114 (dividend changes; EV34 itself is already checked and is not re-tuned).
- **Rule:** Payers with options of 6 months or more. Implied annual dividend less the declared rate, change over 20 sessions, beyond 2 of its deviations. Position at the close 5 sessions before the usual declaration date, exit after it.
- **Variants and control:** raises; cuts; special dividends; hold 2 sessions. Control: fee changes in non-payers.
- **Expected:** 15-30 bp per event, 100-200 a year, cost 5.
- **Data:** to buy. Needs Q: borrow and dividend are hard to separate.
- **Priority:** C.

#### OP26 · The last hour before results
- **Story:** People who guess or know the numbers have until 16:00. Kacperczyk and Pagnotta (RFS 2019) study real insider cases; the working paper finds signals weaker before scheduled news, so the bar is high.
- **From:** paper; F128 EV76 (always long through results: nothing).
- **Rule:** Evening reporters. ODF 15:00-15:40 in the expiry just after results, against the same hour in earlier quarters. Top and bottom 10%: from 15:50 to the next open.
- **Variants and control:** next open; whole-day flow; only when the stock has not moved; volume above OI. Control: unsigned volume.
- **Expected:** 15-30 bp, 1-4 a day in season, cost 4-5; event noise is large (300 bp or more), so t stays low.
- **Data:** to buy. Needs S.
- **Priority:** C: weak power.

---

# Part B. Better trades from real but small edges

*Masks marked "reason first" follow from a mechanism that could have been written before the table. I say so where that is not true.*

#### OP27 · Fade the shock that volatility did not believe
- **Story:** A fall caused by a large seller leaves the 30-day volatility on its usual path; a fall caused by news lifts it beyond. This replaces "no article reached us" by "the volatility market saw no news".
- **From:** F34 LL51 (no-news fade: 2.8 bp at 30 minutes, t 6.0; z5 14.3, t 3.4, cost 8.0), TS46 (1.0 bp, t 10.1).
- **Lever:** a subset where the mechanism is stronger. Reason first (lesson 2).
- **Rule:** Residual move over 3.5 sigma in 30 minutes, with or without an article. |dIV| under its median for such shocks: fade after 5 minutes. dIV in the top fifth: follow. Exit at the close.
- **Variants and control:** fade low dIV; follow high dIV; low dIV and no news; z5. Control: same shocks sorted by dIV measured the day before.
- **Expected:** fade 8-15 bp against LL51's 4.7 to the close, 15-30 a day, cost 7-8 (ranks 1-500). Refuted if low and high dIV revert alike.
- **Data:** to buy. Needs IV within 5-10 minutes of the shock; shocks bring option trades, so coverage is better than average.
- **Priority:** A: our largest near-miss, with a clean reason.

#### OP28 · Buy the big faller when its fear has peaked
- **Story:** Down 8%, selling is forced or panicked. Puts get dearer until the last forced seller is done; when volatility turns while the price is still low, the pressure is over.
- **From:** F44 TS60's placebo (down 8% but not 10%: 37 bp to the close, t 3.8, 44,896 trades, cost 16.7; without news 47); F25 TS96 (16.6, t 3.3).
- **Lever:** timing and fewer, stronger trades. Reason first for the turn; the 8% level comes from a placebo seen in the table, which I count as a trial.
- **Rule:** First touch of -8% from the previous close, not at Rule 201's -10%. Wait until fitted IV has fallen 10% of its rise from the day's peak while the price is within 1% of its low; buy, exit at the close.
- **Variants and control:** IV turn; IV turn and no news; next close; also after -10%. Control: buy the same names at a matched random delay.
- **Expected:** 50-80 bp, 3-8 a day clustered in bad markets, cost 15-20. Days, not trades, are the sample.
- **Data:** to buy. Needs IV at 5 minutes, about 500-700 names on such days.
- **Priority:** A.

#### OP29 · Nobody traded the options
- **Story:** In a name with active options, informed traders do not leave them alone. A 3.5-sigma move while option volume stays normal is liquidity; option silence is evidence that costs nothing to measure.
- **From:** F34 LL51; F27 LL83 (8 units, 30 minutes: 2.3 bp, t 8.7).
- **Lever:** second signal that must agree. Reason first.
- **Rule:** Shock as in OP27. Option volume from the start of the move to 10 minutes after, against the same clock time over 20 days. Under 1 times normal: fade to the close. Over 5 times: follow.
- **Variants and control:** silent; loud; silent and light stock volume; ranks 501-1,000. Control: names without active options, where silence means nothing.
- **Expected:** 6-12 bp faded, 20-40 a day, cost 7-9.
- **Data:** to buy. Needs N only, so nothing is lost without quotes, signs or OI.
- **Priority:** A: the most robust measurement in this file; first intraday test after the download.

#### OP30 · The synthetic price stayed behind
- **Story:** The strict version of OP27: the stock price implied by calls and puts did not follow the shock.
- **From:** F27 TS44, F34 LL51.
- **Lever:** second signal. Reason first.
- **Rule:** Ranks 1-150 and ETFs. Shock over 2.5 sigma in 5 minutes; implied price after it has covered less than half. Fade for 20 minutes.
- **Variants and control:** half; a quarter; 60 minutes; ETFs. Control: implied price fully followed.
- **Expected:** 3-6 bp against 3-5. Muravyev et al. suggest the options simply catch up, so I expect failure.
- **Data:** to buy at quote level. Needs Q; trades cannot do it.
- **Priority:** C.

#### OP31 · No-news gaps judged at the first option trades
- **Story:** A gap nobody can explain is either pressure in a thin auction or news we missed. Options open at 09:30 with a verdict: volatility up means news.
- **From:** F2 EV13 (fade to 10:30: 11.0 bp, t 3.8, cost 14.5). LL58 is already checked and is not re-tuned; its names are reported apart.
- **Lever:** a subset, and an auction exit. Reason first.
- **Rule:** Gap over 2 units without news. At 09:40 compare IV with yesterday's close, net of the usual gap response. Not up: fade at 09:41, exit at the close (auction). Up in the top fifth: follow.
- **Variants and control:** fade; follow; exit 10:30; ranks 1-500 only. Control: IV change at 15:30 the day before.
- **Expected:** 18-25 bp against 9-11, 3-6 a day.
- **Data:** to buy. Needs IV in the first 10 minutes, when option spreads are widest; ranks 1-500.
- **Priority:** B.

#### OP32 · Late NYSE opens
- **Story:** When a stock opens late with a jump, its options start in the following minute. If the implied price or volatility does not accept the print, the print was the imbalance.
- **From:** F6 TS34 (27.2 bp, t 3.7, cost 20), FL30 5 minutes late (44.0, t 3.9, cost 17).
- **Lever:** fewer, stronger trades. Reason first.
- **Rule:** TS34's trigger; 5 minutes after the open, IV at or below yesterday's: fade 30 minutes.
- **Variants and control:** 30 minutes; close; IV up, skipped. Control: IV up, faded.
- **Expected:** 35-50 bp, about 2 a day, cost 17-20.
- **Data:** to buy. Needs IV; about half of the events covered.
- **Priority:** B.

#### OP33 · Peers follow the unexpected part of the report
- **Story:** A 6% jump that options had priced as normal teaches peers little; a 6% jump where 2% was priced does.
- **From:** F67 LL23 (09:45: 7.5 bp, t 8.8, cost 13.1), EV64 (7.6, cost 8.4). LL21 and LL25 are already checked and stay as they are.
- **Lever:** fewer, stronger trades; longer hold. Reason first.
- **Rule:** LL23's rule for morning reporters, trigger replaced by R > 1 (OP1) for the reporter. Exits: close, 3 sessions.
- **Variants and control:** R > 1; R > 1.5; 3 sessions; weighted by OP3's link. Control: big gap with R < 0.6.
- **Expected:** 14-20 bp to the close, 25 over 3 sessions, 10-20 a day in season, cost 13.
- **Data:** to buy; daily chain. Needs IV on the reporter only, usually the larger firm. The peer needs none.
- **Priority:** A: sits on the best mechanism, and data demands are light.

#### OP34 · Read-across only into names whose options sleep
- **Story:** Where options are active, specialists reprice a peer within minutes. Where none trade, nobody is paid to.
- **From:** F67 LL23, F146 LL33 (rating changes to peers: 8.2, t 4.4), F70 EV150 (text peers 17.5 bp in ranks 1,001-2,000).
- **Lever:** coverage mask. Reason first; but size already sorts these returns, so the test is within size groups.
- **Rule:** Parents' rules, peers split by option activity (none, some, active) within thirds of size and of spread. Trade "none"; prefer the next open or the close to 09:45.
- **Variants and control:** LL23; EV150; LL33; all with auction entry. Control: active-option peers matched on size and spread.
- **Expected:** +30-60% on the parent at equal size, for example 20-25 bp in ranks 1,001-2,000 against 16; cost 15-22, about 5 by auction.
- **Data:** to buy, or the free contract list (which names have options at all). Needs N.
- **Priority:** A: cheapest useful fact in option data.

#### OP35 · Leaked or fresh
- **Story:** An event that option buyers anticipated is partly in the price, and its follow-through is short. One that surprised them has all its adjustment ahead.
- **From:** F136 EV99 (activist filings 42.9 bp, t 3.7), F113 EV33 (buybacks 28-41), F144 EV133 (15.7, t 3.5), F123 EV62 (in-session results 28.6, next close 49.9).
- **Lever:** second signal. Reason first.
- **Rule:** Leak score = option volume in the event's direction over the 5 sessions before, against 60 days, plus its ODF. Lowest half: the parent's trade held one step longer. Highest fifth: skip, or fade after the first hour.
- **Variants and control:** fresh, longer hold; leaked, faded; volume only; pooled over parents with one cut-off. Control: leak score measured 20-15 sessions before.
- **Expected:** +10-20 bp on fresh events, 2-4 a day pooled, cost 5-18.
- **Data:** to buy; day bars are enough for the volume form. Needs N; S sharpens.
- **Priority:** A, pooled; single parents are too small.

#### OP36 · Unscheduled news in units of what was priced
- **Story:** The same 4% is a shock in a utility and a Tuesday in a biotech. Implied volatility the day before says which, better than trailing volatility after a quiet spell.
- **From:** F107 EV53, F144 EV133, F134 EV31 (offerings: -39.6 from 10:00, so the short had it), F103.
- **Lever:** ruler.
- **Rule:** Reaction over the first 15 minutes / implied one-day sigma. Over 2: follow to the close; under 0.7: no trade.
- **Variants and control:** over 2; over 3; next close; IV above trailing volatility by half. Control: trailing volatility at the same selection rate.
- **Expected:** +3-6 bp on the parents.
- **Data:** to buy; daily chain. Needs IV.
- **Priority:** B: useful as a feature even if modest.

#### OP37 · Breakouts only where dealers must chase
- **Story:** With customers long options near the price, dealers are short gamma and buy strength: a breakout feeds itself. Where dealers are long gamma it dies.
- **From:** F24 TS30 (14.7 bp, t 5.3, cost 16.8; ranks 1-500 17.8 against 9).
- **Lever:** a subset. Reason first (Ni, Pearson, Poteshman and White, RFS 2021; Barbon and Buraschi, working paper: stronger in illiquid names).
- **Rule:** TS30's breakout, ranks 1-1,000. Gamma score = the sum of OI x gamma, calls positive and puts negative, in dollars per 1% over daily volume. Trade the lowest third. Exit at the close.
- **Variants and control:** lowest third; same-day expiries only; highest third, faded; sign from accumulated signed flow. Control: gamma score of 10 sessions earlier.
- **Expected:** 22-30 bp, 3-5 a day, cost 9-14.
- **Data:** to buy. Needs OI; the sign is an assumption unless ODF is accumulated.
- **Priority:** B, ahead of the other gamma ideas because the parent is already near its cost.

#### OP38 · Index ETFs into the close, by measured gamma
- **Story:** Baltussen, Da, Lammers and Martens (JFE 2021) tie late-day momentum to hedging of short gamma. Our proxy was the VIX.
- **From:** F21 TS2 (ten ETFs: 4.1 bp, t 3.8, cost 2.9; VIX over 20 8.5).
- **Lever:** market state. Reason first.
- **Rule:** TS2's rule only when the ETF's own gamma score is negative; size by gamma / volume.
- **Variants and control:** negative; lowest fifth; SPY only; all ten with SPY's score. Control: VIX matched, gamma positive.
- **Expected:** 8-12 bp, 0.5-1 ETF a day, cost 2-3.
- **Data:** to buy. Needs OI. SPX options, the main pool, are a separate series and must be included.
- **Priority:** B.

#### OP39 · Why does the last half hour repeat?
- **Story:** FL7's last half hour repeats day after day (2.5 bp, t 22.5: our clearest small effect). If it is hedging or programme flow linked to options, it should live in names with large gamma relative to volume.
- **From:** F157 FL7 (cost 6.1).
- **Lever:** fewer, stronger trades; closing-auction exit. The reason is a conjecture after the table, so discount it.
- **Rule:** FL7 with 20 sessions, top and bottom 5%, highest third of |gamma| / volume; enter 15:30, exit in the auction.
- **Variants and control:** high gamma; low gamma; expiry weeks; same-day expiries. Control: |gamma| ranks shuffled within size.
- **Expected:** 5-7 bp against 4-5.
- **Data:** to buy. Needs OI, or near-expiry volume as a stand-in.
- **Priority:** B.

#### OP40 · Single-stock moves into the close when dealers are short gamma
- **Story:** As OP38, in stocks whose options are large against their volume.
- **From:** F22 FL5 (proxy: 5.3 bp at 15:00-15:30, t 2.0, cost 1.6; otherwise 0).
- **Rule:** Ranks 1-600; day's residual over 1.5 sigma at 15:30; gamma score in its lowest tenth: follow to the close. Highest tenth: fade.
- **Variants and control:** follow; fade; Fridays; signed by accumulated ODF. Control: score 10 sessions earlier.
- **Expected:** 4-8 bp, 10-20 a day, cost 4-5.
- **Data:** to buy. Needs OI.
- **Priority:** C: the proxy gave little.

#### OP41 · Ex-dividend morning, by the calls left unexercised
- **Story:** FL61's short lost 7.1 bp from the last close to the ex-day open (t -8.6), so the buyer earned it: the price falls by less than the dividend. Before the ex-date, arbitrageurs exercise deep in-the-money calls and hold stock over the date. Where that activity is heavy, buyers compete and the gain is gone; where it is absent, it stays.
- **From:** F178 FL61, opposite side (a new trial).
- **Lever:** two auctions; a subset.
- **Rule:** Buy at the last close with the dividend, sell in the ex-day opening auction, SPY hedge. Trade names where deep in-the-money call volume that day is under 2 times normal.
- **Variants and control:** all names; quiet calls; busy calls; dividend over 0.5%. Control: the same names a week earlier.
- **Expected:** 8-12 bp, 5-15 a day, cost about 2.5-3. Dividend tax and the hedge's own dividend must be charged.
- **Data:** the base trade: have. The mask: to buy. Needs N.
- **Priority:** B: the flipped base trade needs no options and should be tested now.

#### OP42 · Crowded shorts, measured by the fee
- **Story:** Short interest is twice a month and starts in our data in 2018. The implied fee is daily and says who pays to stay short; those cover before nights and weekends.
- **From:** F43 TS87 (7.0 bp, t 5.1, cost 5.3), F38 TS95 (short leg -8.0).
- **Lever:** sharper selection, twice the history.
- **Rule:** TS87 with "crowded" = implied fee over 5% and rising. Close to open and Friday to Monday.
- **Variants and control:** fee; fee rising; weekend only; fee and utilisation from fails. Control: high short interest with fee near zero.
- **Expected:** 10-14 bp, 10-20 a day, cost 5.
- **Data:** to buy. Needs Q.
- **Priority:** B.

#### OP43 · Shocks counted in implied sigma
- **Story:** Every fade standardises by past volatility. When implied is far above past, a "4-sigma" move is not one, and fading it buys event risk.
- **From:** F34, F30 LL63 and FL82 (2.1-2.3 bp, t 8-12), F27.
- **Lever:** fewer false signals; better sizing.
- **Rule:** Replace sigma by yesterday's implied daily sigma, spread by the usual intraday profile. Skip names whose implied is over 1.5 times trailing.
- **Variants and control:** replace; skip; both; size by 1 / implied. Control: trailing volatility of peers.
- **Expected:** +1-2 bp, but higher Sharpe through fewer blow-ups.
- **Data:** to buy; daily chain. Needs IV.
- **Priority:** B: infrastructure for all fades.

#### OP44 · ETF-driven days, seen in implied correlation
- **Story:** When index volatility rises more than its members' does, traders are hedging baskets, not judging companies. Differences between members are then noise.
- **From:** F41 LL107 (3.9 bp, t 3.4, cost 6.4), F40 LL78.
- **Lever:** day type. Reason first.
- **Rule:** Sector ETF's IV change since the open less the weighted members'. Top fifth: fade members' residuals from 11:00 to the close, ranks 1-500.
- **Variants and control:** 11:00; 13:00; largest residuals; next open. Control: the ETF's volume share (the old mask).
- **Expected:** 6-9 bp, 20-40 names on a fifth of days, cost 5-6.
- **Data:** to buy. Needs IV on ETFs and their 10 largest members.
- **Priority:** B.

#### OP45 · ETF option flow reaches the slow members
- **Story:** XBI, KRE, SMH or XOP options are where a sector view goes first; dealers hedge in the ETF, and arbitrage takes it to members with a lag.
- **From:** F93 LL106 (members that lag: 1.9 bp, t 4.1, cost 5.5).
- **Lever:** stronger signal, auction entry.
- **Rule:** Sector ETF's ODF to 15:30 beyond 2 sigma. Members in the slowest third, closing auction to the next close.
- **Variants and control:** next close; next open; from 11:00; trades of 100 contracts or more. Control: ETF stock flow alone.
- **Expected:** 5-8 bp, 20-50 a day, cost 3-4.
- **Data:** to buy; 33 ETFs only. Needs S, good there.
- **Priority:** B: small data, broad book.

#### OP46 · Oil, gold and Treasury options before the equities
- **Story:** A volatility jump in USO or TLT marks a real move in the commodity or rates. Without it, the ETF's move is noise that equities rightly ignore.
- **From:** F149 LL90 (6.8 bp, t 3.9, cost 16.7).
- **Lever:** mask; auction exit.
- **Rule:** LL90's trigger with the ETF's dIV in the top third; energy equities in ranks 1-1,000, to the close.
- **Variants and control:** USO; GLD to miners; TLT to utilities and banks; next open. Control: dIV in the bottom third.
- **Expected:** 10-14 bp, 0.3-0.5 days a week with 20-40 names, cost 10-12.
- **Data:** to buy; ETFs only. Needs IV.
- **Priority:** C.

#### OP47 · One option score, traded once a day
- **Story:** Skew, put-call spread, option-to-stock volume, delta flow and dIV each give a few bp over 1-3 sessions and are weakly related. Alone none pays; netted into one book traded in auctions they cost 2-3 bp.
- **From:** papers (OP6, OP15, OP17, OP20); lesson 3 of the brief.
- **Lever:** netting; auctions.
- **Rule:** Five signals known at 15:46, each ranked within sector, equal weights (no fitting). Long and short top and bottom 10% of ranks 1-1,000 with active options at the next opening auction; hold to the following open, with a no-trade band.
- **Variants and control:** equal weights; without high-fee names; 3-session hold; from 15:50. Control: the score lagged 5 sessions.
- **Expected:** 5-9 bp a day gross per dollar, 100-150 names, cost 2.5-3.
- **Data:** to buy; one daily chain, plus day volumes. Needs Q for two of five.
- **Priority:** A: turns small published effects into something tradable.

#### OP48 · Option state as a size dial for trades already chosen
- **Story:** The trades already checked (insider purchases, rating changes, guidance, dividends, pre-open news, peers of evening reporters) can take the same leak, surprise and fee readings.
- **From:** EV110, EV111, EV122, EV39, EV34, EV12, LL25.
- **Lever:** sizing. **It cannot be confirmed on 2022-2023** (that window is used), so only the pooled rule, fixed in advance, is of interest and only paper trading can prove it.
- **Rule:** Size 1.5 if the event is fresh (OP35) and R > 1, 0.5 if leaked, zero shorts if the fee exceeds 10%.
- **Variants and control:** one rule; pooled. Control: size by the score 20 sessions earlier.
- **Expected:** +10-20% on Sharpe at best.
- **Data:** to buy; daily chain. Needs N and IV.
- **Priority:** C.

---

# Part C. Features, data design and vendors

## C1. Features

| Feature | Definition | Known | Serves | Layer |
|---|---|---|---|---|
| Option activity | contracts, trades and active series a day; days with a trade in 20 | next session | OP34, OP35, masks everywhere | day bars |
| Relative option volume, 5 min | against the same clock time, 20 days | bucket end | OP29, OP9, OP14 | trades |
| Implied move, kink date | two-expiry event variance; interval with the largest | 15:46 or close | OP1, OP3, OP5, OP33, OP36 | chain |
| ATM IV, skew, slope with errors | fitted state, 5 min and daily | bucket end | OP2, OP4, OP17, OP18, OP22, OP27, OP28, OP31, OP44 | trades plus chain |
| dIV | IV change net of the stock's move | bucket end | as above | derived |
| Delta flow (ODF), vega flow | signed; small, medium and large trades apart | bucket end | OP6, OP7, OP8, OP19, OP23, OP45 | trades |
| Crowd in short calls | small lots, delta under 0.35, within 10 days | bucket end | OP14, OP10 | trades |
| Gamma, charm, strike concentration, assignment pressure | from OI | about 06:30 next session | OP11-13, OP37-40 | chain |
| Implied fee and dividend | parity at 20-60 days | 15:46 | OP16, OP42, OP15, every short leg | chain with quotes |
| Volatility link graph | peer's IV response to a reporter | after each season | OP3, OP33 | chain |

From data we hold: contingent-trade volume (`qct_vol`) is zero until some time between March and September 2015 and about 1-2% of volume after, so it can proxy stock-tied option trades from late 2015 only. TS80 used it and found little.

## C2. A smart data design

**Main point: stream the trades file and do not download the minute bars.** The 54 GB trades file contains everything in the 24 GB minute bars plus size, exchange and conditions, and our stock-trade pass already works this way (stream, reduce, keep nothing raw).

| Layer | Size | Theses | Decision |
|---|---|---|---|
| Day bars | 4 GB | OP20, OP34, OP35 (volume), activity masks; daily IV from last trades (poor: the time of the last trade is unknown) | download first; it answers the coverage question in an hour |
| Minute bars | 24 GB | OP9, OP29, OP27, OP28, OP31, OP32 in unsigned form | skip; use a few days to check our own pass |
| Trades | 54 GB | all of those, plus OP2, OP4, OP6-8, OP10, OP14, OP19, OP21-23, OP26, OP44-46 | stream once, reduce, delete |
| Quotes | about 130 TB, from 2022-03-07 | OP30 | no; a few contracts by API at most, to check signs |
| Daily chain at 15:46 with NBBO and OI | about 500 GB raw (ORATS) | OP1, OP3, OP5, OP11-13, OP15-18, OP24, OP25, OP33, OP36-43, OP47, OP48 | the missing layer; reduce year by year |

**What trades cannot do: the synthetic price.** With an option tick of 1-5 cents and typical spreads of 5-10 cents on a $50 stock, the implied price from one call trade and one put trade is uncertain by 10-20 bp, before the stock's movement between the two. The signals of OP15 and OP30 are 10-30 bp. So parity needs quotes. Volatility is more forgiving: a 5 bp error in the matched stock price moves a 30-day ATM volatility by about 0.2 points, against event moves of 2-10.

**Which underlyings.** Members of the top 2,000 on the day (monthly, point in time) plus the 33 ETFs, plus SPX/SPXW for OP38 only. Everything else is dropped while streaming.

**Which contracts.**
- *Volume, flow and crowd:* all standard series, grouped by expiry (0-1, 2-10, 11-45, 46-120, over 120 days), by delta (under 0.15, 0.15-0.35, 0.35-0.65, over 0.65) and by size (1-10, 11-99, 100 or more contracts).
- *Volatility:* 3-120 days, out-of-the-money side, |delta| 0.10-0.55, price at least $0.10. Points kept: ATM at 7, 30 and 60 days; 25-delta put and call at 30 days. 10-delta only for the 50 largest names and ETFs: elsewhere it is noise.
- *Strikes:* expiries within 5 sessions plus the front monthly, strikes within 10%, top 12 by volume.

**Volatility from sparse trades.**
1. Drop cancelled and late prints (201-208) and extended-hours prints (248). Exclude multi-leg and stock-tied prints (232-247) from prices, keep them in volume. **Many trades before 2019-11-04 carry no condition** (Massive's knowledge base), so before then detect packages ourselves: the same underlying and exchange, two or more series within a few milliseconds, matching sizes or simple ratios. Sweeps are always defined by exchange and time, never by code, so that they mean the same over the whole sample.
2. Match each trade to the stock price of its minute (the average of the bar's high and low; the range gives the error). Invert with an American-exercise correction on the forward, using Treasury rates known that day and dividends already declared, else the last regular one.
3. Do not fit a surface to one bucket. Keep a **state per name**: level, skew, slope, plus an event variance. Start from yesterday's 15:46 chain (or last-hour trades), let it drift, and update it with each trade, weighted by vega, spread proxy, stock-match error and size, with outliers capped (a robust Kalman filter). The filter runs forward only.
4. Store the state's **standard error** and the **age** of its information. A rule reads IV only if the error is under 1.5 points (or a third of the move it tests) and the age is under 15 minutes. A missing trade is missing, never "unchanged".
5. Checks: against the 15:46 quoted chain on the same day; against Cboe's VIX and 9-day index for SPY; error by rank and hour. None of these looks at returns.

**Trade signs without quotes.** Compare each trade's IV with the state just before it (above: bought), then a tick rule on IV rather than price, and drop trades within a quarter of a typical spread. The JFQA 2003 study of option trade signs reports that the quote rule reaches over 87% only after removing 15% hard trades; tick-type rules are worse, so I assume 65-75% for ours. Measure it on a sample of trades with quotes (March 2022 on, through the API, no returns), if the owner agrees to touch that period for this.

**Mapping contracts to stocks.**
- Root to security through `ticker_map` **on the trade date**; exchanges change the root with the ticker. Share classes need a small table (BRKB is BRK.B).
- Roots ending in a digit (AAPL1) have adjusted deliverables: drop them. After a 2-for-1 split the root stays and strikes halve, so as-traded option and stock prices always match within a day; the filter's state is unitless (volatility against moneyness) and survives the split. Reset volumes by the split ratio.
- Contracts on ticker-reuse dates (`identity_break`) are dropped. The reference endpoint (`as_of`, `shares_per_contract`, `additional_underlyings`) resolves the rest.

**Tables kept** (June 2014-2023, about 2,410 sessions):

| Table | Rows | Columns | Size on disk |
|---|---|---|---|
| `opt_5m`: name x 5 min with an option trade | about 115 million (500 names x 55 buckets, 500 x 22, 1,000 x 7, ETFs) | about 45 | 7-9 GB |
| `opt_1m`: 125 most active names and the ETFs | up to 150 million | 12 | 3-4 GB |
| `opt_day`: name x day | about 4 million | 60 | 0.5 GB |
| `opt_strike_day`: near strikes | about 40 million | 10 | 0.7 GB |
| `opt_flags`: repeated sweeps, large trades, as sizes in units of normal | about 5 million | 12 | 0.2 GB |
| **Total** | | | **about 12-15 GB** |

A reduced ORATS set (2,000 names, up to 180 days, delta 0.05-0.95, 20 columns, 2012-2023) would add about 15-25 GB while we work.

**Time.** Our stock-trade pass processed 2019 at about 10 MB and 0.5 million rows a second per session-worker (68 seconds for 0.68 GB and 36 million rows). At that rate 54 GB is about 1.5 hours of transfer, and roughly 5 billion option trades (my estimate from file size) about 3 hours of work for one stream. The volatility inversion (about a billion contract-minutes) adds 1-3 hours on 24 of 28 cores. **Machine time: under a day with one full re-run;** peak disk under 25 GB, memory under 8 GB if done session by session. Building and testing the code comes on top.

**How many of the 2,000 names?** I found no published table by size rank. What exists:
- The SEC's options market-structure paper (2026 roundtable): 3,452 underlyings, funds included, had at least one option trade in 2012 and 8,439 in 2025. The ten most active equity names were 24.0% of equity volume in 2012 and 31.7% in 2025; for funds 75% and 84%.
- Our tape: share of name-days with a contingent (stock-tied) print, by dollar-volume rank, June 2018 / June 2021: ranks 1-250 88% / 96%; 251-500 52 / 71; 501-750 36 / 49; 751-1,000 24 / 40; 1,001-1,500 about 16 / 25; 1,501-2,000 about 7 / 11. This is only a loose lower guide to option activity.

My working assumptions, **to be replaced by counts from the day bars on the first evening**:

| Feature | Ranks 1-250 | 251-500 | 501-1,000 | 1,001-2,000 |
|---|---|---|---|---|
| Some option trade on the day | 99% | 97% | 90% | 65-75% |
| "Active options" as defined | 97% | 85% | 60% | 25% |
| Daily ATM IV and implied move, quoted chain | 99% | 97% | 90% | 60-70% |
| Daily ATM IV from trades only | 95% | 80% | 50% | 15-20% |
| 5-min ATM IV, usable share of buckets | 85% | 45% | 20% | under 10% |
| Intraday 25-delta skew | 60% | 15% | under 5% | about 0 |
| Signed delta flow, 5 min / day | 85 / 97% | 45 / 85% | 20 / 60% | 5 / 25% |
| Parity price from quotes, daily | 97% | 90% | 70% | 35% |
| Gamma and assignment pressure from OI | 99% | 97% | 90% | 65% |

**Consequence:** intraday option signals exist for about 500 names, daily ones for about 1,300-1,500. Our best stock edges are in ranks 1,001-2,000. So options should describe the *informed* side (the reporter, the leader, the event) and the trade should often be in the *other* name: OP3, OP8, OP33, OP34.

## C3. Vendors

Checked by web on 2026-12-22. I read the pages through a summarising tool that gives short excerpts, so read the licence texts yourself before paying. **V** = on the vendor's own page. **N** = not verified there.

### Massive (our vendor)
- **V** Options Advanced, $199 a month, individual use: all option flat files. Day and minute bars and trades from **2014-06-02**; quotes from **2022-03-07**. Developer ($79) has trades for 4 years only.
- **V** Trades: ticker, price, size, exchange, conditions, correction, nanosecond time. Bars: open, high, low, close, volume, transactions; **no open interest column**.
- **V** Correction to our assumption: Advanced now includes **open interest by contract, and end-of-day Greeks and IV at 15:45, both from 2022-09-01**, by API. Nothing for 2014-2021, so it cannot serve our research window.
- **V, important** Market data terms (last updated 2026-11-03):
  - When the plan ends, downloaded files must be **deleted within 30 days** (idle backups within 90). We may keep "your own analyses, code and other results that do not contain the Information" and cannot be used to recreate it. One month is enough only if the feature tables are finished in time and count as such results. I designed the tables with that in mind (`opt_flags` holds no prices), but whether they qualify is the vendor's call.
  - Training a **machine-learning model** on the data is prohibited "unless expressly permitted". If these terms also cover our stock plan, this touches the XGBoost and LightGBM strategies too. The owner should read that clause (5(g)) and get a written answer.

### Others

| Vendor | What | From | Rough price | Licence, private use |
|---|---|---|---|---|
| **ORATS near end of day** | every strike at 15:46: NBBO, IV, Greeks, volume, OI, implied rate; about 6,000 symbols, delisted kept (**V**) | 2007 (**V**) | **$599 once** for the history; $99 a month for updates (**V**) | individual licence offered (**V**). General terms let the client keep materials after termination for its own use, and also say it should not be relied on for investment decisions (**V**); the product page is silent on keeping the files. 14-day download window, about 500 GB (**V**) |
| ORATS one-minute | same fields each minute | August or October 2020 (their pages differ, **V**) | $1,999 for all symbols, then $199 a month; or drives at $2,000-4,000 (**V**) | too late a start; over 12 TB |
| **ThetaData Pro** | every trade with the NBBO at that moment, quotes, OI, IV | 2012-06-01; Standard tier 2016-01-01 (**V**) | $160 a month; Standard $80 (**V**) | personal use. On leaving, **all data and derived works must be expunged within 30 days** (**V**). Whole-market files cover 7 days only; history is per underlying and day by API, 8 at a time (**V**) |
| Databento OPRA | minute NBBO, trades, OI in its statistics; trades with NBBO only from 2023-03-28 | minute NBBO, trades, bars, statistics from 2013-04-01 (**V**); OI is included before 2023 (**V**), its exact start **N** | pay per use: about $2 a GB for minute NBBO, $11 statistics, $280 trades (**N**, search excerpt) | no deletion clause seen, but no use after termination; written for "internal business purposes" (**V**), so ask about individuals |
| Cboe DataShop, option trades | each trade with NBBO; IV and Greeks optional | January 2012 (**V**) | quoted in the cart (**N**) | not checked |
| Cboe DataShop, quote intervals / end-of-day summary | NBBO, IV, OI at 1-60 minutes; or at 15:45 and the close | January 2012 (**V**) | quoted in the cart (**N**). 15-minute full market 155 GB a year, 60-minute 40 GB (**V**) | not checked |
| Cboe open-close, 10 minutes | volume by customer type, opening or closing: true signs | January 2011 for the main Cboe exchange (**V**) | exchange fee schedule (**N**) | one exchange group's share only |
| historicaloptiondata.com | end of day, all strikes, IV, Greeks, OI | 2002 (**V**) | $1,495 for the full second-level history (**V**) | terms not stated on the page |
| IVolatility | end of day; 15:45 snapshots on request | 2005 (**V**) | $0.40 a ticker-day for option prices (**V**): over $1 million for our universe | pointless at this scale |
| OptionMetrics intraday | snapshots at 10:00, 14:00 and 15:45 | January 2018; end of day from 1996 (**N**, search excerpts) | none published | sold to institutions; universities through WRDS |

### Recommendation

**First purchase: the ORATS near-end-of-day history, $599 once,** after the owner has it in writing that an individual may keep the files and use them for a systematic strategy, including model training. Reasons:
1. It covers 2012-2021 in full, so our split survives. Massive's tape loses 2.5 years.
2. It has quotes and OI, which Massive's 2014-2021 data lacks; 26 of the 48 theses can be tested on it, 6 of my first ten among them.
3. It is the starting point the intraday volatility filter needs anyway.
4. Our edges that survive costs trade at auctions on daily information, and this matches.

Its limits: one snapshot a day, nothing within the session, and a 14-day window for 500 GB against 171 GB of free disk, so it must be reduced year by year as it arrives.

**Second: one month of Massive Options Advanced, $199,** for OP6-8, OP14, OP27-29 and the flow family. The reducing code should be written and tested on its first day's files before the bulk run. Condition: written clarity on keeping the feature tables and on model training. Order the two by which vendor answers first; the budget for both is about $800.

**Not now:** ThetaData has the best tape for the money (signs become reliable), but its terms would make us delete our own features on leaving, so it makes sense only as a permanent $160 a month. Consider it if OP6-8 work with poor signs. Databento's minute NBBO is the fallback for a narrow quote question: 300 names x 8 contracts x 1,900 days is about 140 GB, near $300 at the unverified price (80 bytes a record, from memory).

**With no purchase at all:**
- OP41's base trade (the flipped FL61) and TS76 flipped to the next open: no option data needed, both already clear in 2012-2021.
- OP34 with the free contract list as "has options or not", if the free plan's reference history allows (its page says 2 years of history for the free plan, so probably current contracts only).
- OP28 with a price-based turn instead of the volatility turn; OP1 with the median size of the name's last eight results-day moves instead of the implied move. These are also the controls the option versions must beat, so building them first loses nothing.

## C4. What looks odd in round 3

- **TS60:** its placebo is as strong as the thesis, so credit the 37 bp to big fallers in general, not to Rule 201.
- **FL61 and TS76 (next open)** have clear edges on the side not traded (7.1 bp, t 8.6; 20.6 bp, t 4.1). Their costs were computed for the original side and must be redone.
- **TS80** rests on `qct_vol`, which is empty before 2015: absence there is not a quiet market. The ledger shows only five years traded, so its result is not contaminated.

---

# Summary table

| id | title | part | priority | data (needs) | expected bp / cost | parent |
|---|---|---|---|---|---|---|
| OP1 | Gap in units of the implied move | A | A | chain (IV) | 20-40 / 9-14 | F122, F119 |
| OP2 | Volatility did not collapse after results | A | B | tape (IV) | 10-20 / 9-13 | new |
| OP3 | Link graph drawn by options | A | A | chain (IV) | 10-20 / 4.5-13 | F67, F68, F70 |
| OP4 | Peer's volatility moved, price did not | A | B | tape (IV) | 8-15 / 7-10 | F48, F70 |
| OP5 | The event date moves | A | C | chain (IV) | 20-40 / 5 | F133 |
| OP6 | First half hour of option flow | A | A | tape (S) | 10-15 / 8-12 | F119, paper |
| OP7 | Hedge flow and the rest | A | A | tape (S) | 3-8 / 3-8 | F80, F88, paper |
| OP8 | Leader's options, peers without | A | A | tape (S) | 8-15 / 3-5 | F92 |
| OP9 | Friday strike break | A | B | tape (N) | 6-12 / 3-5 | F167 |
| OP10 | Broker close-outs | A | B | tape (N) | 5-12 / 4-6 | new |
| OP11 | Assignment Monday | A | A | chain (OI) | 10-20 / 6-9 | new |
| OP12 | Pinned stock released | A | B | chain (OI) | 15-30 / 5 | FL77 |
| OP13 | Hedge decay in expiry week | A | C | chain (OI) | 4-8 / 3 | FL78 |
| OP14 | Crowd in short-dated calls | A | A | tape (N) | 15-25 / 4-5 | TS76 |
| OP15 | Late price against options' price | A | A | chain (Q) | 8-15 / 4-5 | TS89, paper |
| OP16 | Jump in implied borrow fee | A | B | chain (Q) | 30-60 / 10-15 + fee | TS87 |
| OP17 | Skew steepens, price still | A | B | chain (Q) | 8-15 / 4-5 | paper |
| OP18 | Armed breakout | A | B | chain (IV) | 15-25 / 8-12 | TS30 |
| OP19 | Repeated sweeps, no news | A | B | tape (S) | 15-30 / 7-12 | EV48, paper |
| OP20 | Option-to-stock volume | A | B | either (N) | 5-10 / 3-4 | paper |
| OP21 | New positions only | A | B | both (S, OI) | x1.5-2 | OP6, OP19 |
| OP22 | Volatility falls after the Fed | A | C | tape (IV) | 10-20 / 2 | EV141 |
| OP23 | Theme bought through options | A | B | tape (S) | 5-10 / 3-12 | F92 |
| OP24 | Settled quietly | A | C | chain (IV) | 10-15 / 5 | new |
| OP25 | Implied dividend | A | C | chain (Q) | 15-30 / 5 | F114 |
| OP26 | Last hour before results | A | C | tape (S) | 15-30 / 4-5 | EV76 |
| OP27 | Shock volatility did not believe | B | A | tape (IV) | 8-15 / 7-8 | LL51, TS46 |
| OP28 | Faller, fear peaked | B | A | tape (IV) | 50-80 / 15-20 | TS60 placebo, TS96 |
| OP29 | Nobody traded the options | B | A | tape (N) | 6-12 / 7-9 | LL51, LL83 |
| OP30 | Synthetic stayed behind | B | C | quotes (Q) | 3-6 / 3-5 | TS44 |
| OP31 | No-news gap, option verdict | B | B | tape (IV) | 18-25 / 9-11 | EV13 |
| OP32 | Late NYSE opens | B | B | tape (IV) | 35-50 / 17-20 | TS34, FL30 |
| OP33 | Peers follow the unexpected | B | A | chain (IV) | 14-20 / 13 | LL23, EV64 |
| OP34 | Peers whose options sleep | B | A | either (N) | 20-25 / 5-22 | LL23, LL33, EV150 |
| OP35 | Leaked or fresh | B | A | either (N) | +10-20 / 5-18 | EV99, EV33, EV133, EV62 |
| OP36 | News in implied units | B | B | chain (IV) | +3-6 | EV53, EV133, EV31 |
| OP37 | Breakouts with short gamma | B | B | chain (OI) | 22-30 / 9-14 | TS30 |
| OP38 | ETFs into the close by gamma | B | B | chain (OI) | 8-12 / 2-3 | TS2 |
| OP39 | Last half hour repeats | B | B | chain (OI) | 5-7 / 4-5 | FL7 |
| OP40 | Stocks into the close by gamma | B | C | chain (OI) | 4-8 / 4-5 | FL5 |
| OP41 | Ex-dividend morning | B | B | have; mask either (N) | 8-12 / 2.5-3 | FL61 flipped |
| OP42 | Crowded shorts by fee | B | B | chain (Q) | 10-14 / 5 | TS87, TS95 |
| OP43 | Implied sigma | B | B | chain (IV) | +1-2 | LL51, LL63, FL82 |
| OP44 | Implied correlation days | B | B | tape (IV) | 6-9 / 5-6 | LL107 |
| OP45 | ETF option flow to members | B | B | tape (S) | 5-8 / 3-4 | LL106 |
| OP46 | Oil, gold, Treasury options | B | C | tape (IV) | 10-14 / 10-12 | LL90 |
| OP47 | One option score | B | A | chain (Q) | 5-9 / 2.5-3 | papers |
| OP48 | Size dial for chosen trades | B | C | chain (N, IV) | Sharpe +10-20% | EV110, EV122, LL25 and others |

"Chain" = one quoted snapshot a day with OI (ORATS). "Tape" = option trades (Massive). "Either" = daily volumes from any of them.

**By part:** A 26 (8 priority A, 12 B, 6 C); B 22 (7 A, 11 B, 4 C). In all 48: 15 A, 23 B, 10 C.

# The ten to test first, in order

1. **OP33** peers follow the unexpected part of the report (chain)
2. **OP29** fade the shock nobody traded in options (tape, counts only)
3. **OP27** fade the shock volatility did not believe (tape)
4. **OP34** read-across into names whose options sleep (either)
5. **OP1** the gap in units of the implied move (chain)
6. **OP14** short yesterday's crowd in short-dated calls (tape, counts only)
7. **OP11** assignment Monday (chain)
8. **OP3** the link graph drawn by options (chain)
9. **OP47** one option score, traded at the open (chain)
10. **OP28** buy the big faller when its fear has peaked (tape)

OP8, OP6 and OP7 come next: they depend on trade signs, whose accuracy we should measure first.

# Sources

Vendor pages: [Massive options plans](https://massive.com/options), [trades file](https://massive.com/docs/flat-files/options/trades), [day bars](https://massive.com/docs/flat-files/options/day-aggregates), [quotes file](https://massive.com/docs/flat-files/options/quotes.md), [open interest](https://massive.com/docs/rest/options/analytics/open-interest-by-contract.md), [Greeks and IV](https://massive.com/docs/rest/options/analytics/greeks-iv.md), [condition codes](https://massive.com/knowledge-base/article/options-trade-conditions), [market data terms](https://massive.com/legal/market-data-terms-of-service); [ORATS near end of day](https://orats.com/near-eod-data), [one-minute](https://orats.com/one-minute-data), [drives](https://orats.com/hard-drive-delivery), [terms](https://orats.com/terms); ThetaData [tiers](https://thetadata.net/docs/Articles/Getting-Started/Subscriptions.html), [prices](https://www.thetadata.net/pricing), [flat files](https://thetadata.net/docs/Flat-Files/Getting-Started.html), [agreement](https://www.thetadata.net/subscriber-agreement); Databento [OPRA documentation](https://databento.com/docs/venues-and-datasets/opra-pillar), [history](https://databento.com/blog/opra-improvements-coming-soon), [agreement](https://databento.com/legal/user-agreement); Cboe [option trades](https://datashop.cboe.com/option-trades), [quote intervals](https://datashop.cboe.com/option-quote-intervals), [end-of-day summary](https://datashop.cboe.com/option-eod-summary), [open-close](https://datashop.cboe.com/cboe-open-close-volume-summary); [historicaloptiondata.com](https://historicaloptiondata.com/?p=335); [IVolatility](https://www.ivolatility.com/data-download-intro/); [OptionMetrics intraday](https://optionmetrics.com/united-states-intraday/).

Coverage: [SEC options market structure paper](https://www.sec.gov/files/roundtable-options-market-structure.pdf).

Papers: I checked abstracts or listings only, not full texts, for [Muravyev, Pearson and Broussard 2013](https://ideas.repec.org/a/eee/jfinec/v107y2013i2p259-283.html), [Goncalves-Pinto et al. 2020](https://pubsonline.informs.org/doi/10.1287/mnsc.2019.3398), [Muravyev, Pearson and Pollet 2025](https://ideas.repec.org/a/eee/jfinec/v172y2025ics0304405x25001618.html) and [2022](https://ideas.repec.org/a/bla/jfinan/v77y2022i3p1787-1828.html), [Hu 2014](https://ideas.repec.org/a/eee/jfinec/v111y2014i3p625-645.html), [Bergsma et al. 2020](https://econpapers.repec.org/RePEc:bla:finmgt:v:49:y:2020:i:3:p:769-804), [Dubinsky et al. 2019](https://ideas.repec.org/a/oup/rfinst/v32y2019i2p646-687..html), [Hann, Kim and Zheng 2019](https://ideas.repec.org/a/spr/reaccs/v24y2019i3d10.1007_s11142-019-9487-1.html), [Augustin, Brenner and Subrahmanyam 2019](https://econpapers.repec.org/RePEc:inm:ormnsc:v:65:y:2019:i:12:p:5697-5720), [Kacperczyk and Pagnotta 2019](https://ideas.repec.org/a/oup/rfinst/v32y2019i12p4997-5047..html), [Ni et al. 2021](https://ideas.repec.org/a/oup/rfinst/v34y2021i4p1952-1986..html), [Barbon and Buraschi](https://abarbon.com/papers/gamma-fragility), [Cremers and Weinbaum 2010](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/deviations-from-putcall-parity-and-stock-return-predictability/D9BA8F97580328AAFD7988B092FE5D50), [Xing, Zhang and Zhao 2010](https://cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/what-does-the-individual-option-volatility-smirk-tell-us-about-future-equity-returns/ECFD16BA9ACBDC8D577D1BD866FBEA72), [Johnson and So 2012](https://ideas.repec.org/a/eee/jfinec/v106y2012i2p262-286.html), [Mehta, Reeb and Zhao 2021](https://corpgov.law.harvard.edu/2020/10/08/shadow-trading), [option trade signs, JFQA 2003](https://ideas.repec.org/a/cup/jfinqa/v38y2003i04p881-902_00.html). From memory: Baltussen et al. 2021; Pan and Poteshman 2006.
