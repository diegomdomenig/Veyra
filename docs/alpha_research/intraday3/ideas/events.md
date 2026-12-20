# Intraday round 3 ideas: information arrival and events (EV)

*Ideation only. Written before any data was seen; no statistics on prices or returns were computed. Design date: end of 2023. Benzinga text is never quoted.*

## Counts

160 theses survive the sceptical pass (EV1-EV160). During that pass about fifteen first-pass ideas were merged into others as variants (for example the revenue-against-EPS split into EV71, the news-built earnings schedule into EV76, clustered insider sales into EV117) and a handful were moved to "Data we lack" (conference-call reactions, option-implied surprise, crypto-driven gaps, ISM and Treasury-auction reactions).

**By type** (the main mechanism; most theses in this lens are triggered by an event, so "event" is used only where the sign comes from the kind of event itself and not from a continuation or reversal of the first reaction):

| Type | Count |
|---|---|
| momentum (continuation of the reaction) | 65 |
| reversal (fade of the reaction) | 29 |
| event (signed by event class) | 23 |
| lead-lag (to peers, links, sectors, ETFs) | 20 |
| flow | 9 |
| relative value | 7 |
| calendar | 3 |
| liquidity provision | 2 |
| other | 2 |
| **Total** | **160** |

**By main holding horizon:**

| Horizon | Count |
|---|---|
| minutes (under 30 minutes) | 2 |
| intraday (30 minutes to the close) | 67 |
| overnight (to the next open or next close) | 23 |
| days (entry timed intraday, exit after 2-20 sessions) | 68 |

Nearly every block lists shorter and longer exits as variants, so these counts describe the main choice only.

**By shape:** 122 time series (triggered per name or per ETF), 38 cross-sectional (ranked at a stated time).

**By priority:** A 30 · B 86 · C 44.

**By section:** A company news inside the day (EV1-EV28) · B news by topic (EV29-EV53) · C earnings (EV54-EV80) · D SEC filings (EV81-EV109) · E insider trades (EV110-EV120) · F analyst actions (EV121-EV134) · G macro releases (EV135-EV149) · H events that travel between firms (EV150-EV155) · I books and cross-event rules (EV156-EV160).

**How the lens answers its own main questions.** (1) *Is it already priced?* Each rule measures it at the time: the pre-move before T, participation in the pre-market or after-hours session, silence around a filing, the spread. (2) *Late timestamps:* rules either wait for confirmation, trade something other than the first reaction (peers, the close, the next morning), or use EDGAR's exact clock. (3) *Holding period:* never fixed; the pattern expected across the catalogue is that the first minutes belong to faster traders, and the part available to us runs from about five minutes after T to the close and the next one to three sessions. (4) *Pairs of theses with opposite predictions are deliberate* (EV1 against EV3, EV65 against EV77, EV122 against EV132, EV6 against EV7): each pair is one experiment whose result tells us which regime we are in.

## Conventions used in every block

To keep the blocks short, these terms have one meaning throughout.

- **T (public time).** Benzinga: `published`. EDGAR: `accepted` + 1 minute (variants test +5 and +15). Macro: the scheduled time. The **decision** is taken at the end of the first complete minute bar that starts at or after T, or at a stated later time. Nothing dated after the decision is used.
- **E2 (standard entry and exit).** A 2-minute VWAP that starts in the minute after the decision. **MOO / MOC** = opening / closing auction (order in before the exchange cut-off; a 15:30 decision always reaches the close). Variants may use a marketable order or 1- and 3-minute VWAPs.
- **AR(a, b).** The stock's return from a to b minus beta × the SPY return over the same minutes (beta from 60 daily returns, known the previous session). "Sector-adjusted" replaces SPY with the mapped sector ETF.
- **z-move.** AR over a window divided by the stock's own standard deviation of AR over the same window length and the same clock time in the previous 20 sessions.
- **RVOL.** Volume in a window divided by the stock's median volume in the same clock window over the previous 20 sessions (minute bars, like with like).
- **Story.** A Benzinga article with `n_tickers` ≤ 2, mapped to a universe member, not in the analyst channels and not in list channels (`movers`, `pre-market outlook`, `after-hours center`, `intraday update`, `markets`, `movers & shakers`). Articles on the same name within 10 minutes are one Story (first timestamp). A **first Story** has no Story on the name in the previous 24 hours.
- **Clean event.** No earnings release within ±1 session and no other qualifying event (Story, 8-K, analyst item) on the name in the previous 24 hours, unless the block says otherwise.
- **Session window.** Unless stated, intraday triggers are accepted from 09:35 to 15:30 (to 12:30 on early closes); positions "to the close" exit MOC.
- **Liquidity sets.** L300 = ranks 1-300 by 21-day dollar volume, L1000 = ranks 1-1,000, S1000 = ranks 1,001-2,000.
- **Cost yardstick** (from the data card). Round trip, crossing twice in mid-session: about 4 bp in L300, about 7-8 bp in ranks 300-1,000, assumed 15-25 bp in S1000; about double in 09:30-10:00; about 2-3 bp when both legs are auctions. "Needs" in each block means the gross edge per trade at which the rule clears these.
- **LLM reads.** Text is anonymised (names, tickers and dates masked) and scored with a prompt fixed in advance. The model's training data may post-date the article; anonymisation is the guard, and each LLM thesis keeps a non-LLM variant where one exists.
- **Late timestamps.** Benzinga can trail the original release. Every news thesis therefore states how it guards against a late T: confirmation by price and volume after T, a pre-move filter, or a trade on something other than the first reaction (peers, the close, the next day).

---

## A. Company news inside the day

#### EV1 · `news_confirmed_drift` — fresh story, confirmed by price and volume, drifts to the close
- **Thesis:** Firm news is absorbed over tens of minutes, not seconds, because many holders are not watching and institutions work orders over time. A first Story whose first minutes show an abnormal move on abnormal volume keeps going in the same direction.
- **Origin:** adapted from Jiang, Li and Wang (2021, *checked*) and Gross-Klussmann and Hautsch (2011, from memory); the confirmation rule is new.
- **Type · shape · horizon:** momentum · time series · intraday (15 min to close)
- **Instruments and universe:** single stocks, L1000 main (spread small against the move); S1000 as a variant.
- **Inputs and timing:** first Story at T (`published`); minute bars to T+5; RVOL and z-move from earlier sessions.
- **Rule:** at T+5 compute z = z-move of AR(T−1, T+5) and RVOL(T, T+5). If |z| ≥ 2 and RVOL ≥ 3, and |AR(T−30, T−1)| < 1 own-σ (no pre-move), enter E2 in the direction of z. Exit MOC. Hedge beta with SPY. Equal risk per trade (size ∝ 1/σ).
- **Variants:** exit at T+30, T+60, MOC (main), next open; confirmation window 2, 5 or 10 minutes; thresholds |z| ≥ 1.5 / 3. Expect MOC strongest for stories before 13:00, T+60 for later ones.
- **Costs:** about 5-15 trades a day; needs about 10 bp gross in L1000; lever: stronger threshold, MOC exit.
- **Predictions:** +15 to +40 bp per trade to the close; stronger in mid and small caps, for single-ticker stories with a body, on days with many events; doubt it if the sign flips between 5- and 10-minute confirmation or the edge sits only in the first minute after entry.
- **Closest known effect:** intraday post-news drift; here the market's own first reaction signs the news, so no text model is needed and a late timestamp only weakens, never reverses, the trade.
- **Priority:** A — the base case of the lens; sparse, signed by the market, robust to late timestamps.

#### EV2 · `news_untouched_first_touch` — a story the price has not noticed yet
- **Thesis:** Some stories land with no move at all before or in the first minute (mid-day, small names, nobody watching). When the price then starts to move, the first sustained push is the start of the reaction, not its end.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · intraday (30 min to close)
- **Instruments and universe:** single stocks, ranks 300-2,000 (attention is scarce there).
- **Inputs and timing:** first Story at T; minute bars T−60 to T+60.
- **Rule:** require |AR(T−60, T+2)| < 0.5 own-σ and RVOL(T−30, T) < 1.5 (untouched). Watch to T+60: the first time |AR(T, t)| exceeds 1.5 own-σ of a same-length window with RVOL ≥ 2 in the last 5 minutes is the trigger. Enter E2 in that direction, exit MOC or after 90 minutes, whichever is first. SPY hedge.
- **Variants:** watch window 30 / 60 / 120 minutes; exit 30 min / 90 min / MOC; require a body (`body_len` > 0). Expect 60-minute watch with MOC exit strongest.
- **Costs:** 3-8 trades a day; needs 15-20 bp (smaller names); lever: skip names under $10.
- **Predictions:** +20 to +50 bp; stronger 11:00-14:00 and in S1000; doubt it if the triggered moves revert as often as placebo breakouts on no-news names (the control to run).
- **Closest known effect:** delayed reaction to low-attention news (Hirshleifer, Lim and Teoh 2009, daily). This is the intraday, self-timed version.
- **Priority:** B — good story, fewer events, needs the placebo comparison.

#### EV3 · `news_explains_move_fade` — the story arrives after the move
- **Thesis:** Many Benzinga items are written because a stock is already moving. Such a story brings attention, not information: late retail buyers (or sellers) pile in and the last leg reverses.
- **Origin:** adapted from Tetlock (2011, *checked*) and Barber and Odean (2008, from memory).
- **Type · shape · horizon:** reversal · time series · intraday (30 min to close)
- **Instruments and universe:** single stocks, all ranks; main test in names with high retail share (`retail_volume_share`, previous 20 sessions, top third).
- **Inputs and timing:** Story at T; AR(T−90, T) and AR(T, T+10) from minute bars; retail share known the previous session.
- **Rule:** if |z-move of AR(T−90, T)| ≥ 3 (the move came first) and AR(T, T+10) has the same sign with RVOL ≥ 2 (the chase), enter E2 against the move at T+10. Exit MOC; stop if the move extends by a further 1.5 own-σ. Sector-ETF hedge.
- **Variants:** enter at T+10 / T+20 / on the first 5-minute bar that closes against the move; pre-window 30 / 90 minutes / since the open; up-moves only (short-covering makes down-moves different). Expect up-moves in retail-heavy names strongest.
- **Costs:** 5-10 trades a day; needs 15 bp; lever: wait for the first reversal bar, which cuts adverse selection.
- **Predictions:** +10 to +30 bp; stronger in 2020-2021, in low-priced and retail-heavy names, for stories carrying `movers`-like or `trading ideas` channels; doubt it if the continuation after T is as strong as in EV1 (then "late" stories are not stale).
- **Closest known effect:** overreaction to stale news. New: staleness is measured by the pre-move, minute by minute.
- **Priority:** B — plausible, but the split between EV1 and EV3 must come out clean.

#### EV4 · `news_burst_continuation` — several stories in half an hour
- **Thesis:** When the newsroom writes three or more items on one name within 30 minutes, something large is being digested. Large information events take longer to price, and analysts and funds react over the rest of the day and the next morning.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · overnight (to the close and next open)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** article timestamps (rows, not merged Stories, any ticker count ≤ 3); minute bars.
- **Rule:** trigger when the third article on a name within 30 minutes is published (T3) and the name had ≤ 1 article in the previous 5 sessions' same clock window on average. Direction = sign of AR(first article − 5 min, T3 + 2). Enter E2 if |z| ≥ 2. Exit MOC (main) or next MOO. SPY hedge.
- **Variants:** 2 / 3 / 4 articles; exits MOC, next MOO, next 10:30; exclude earnings days. Expect next-open exit to add to MOC.
- **Costs:** 2-6 trades a day; needs 10 bp; lever: MOC and MOO exits.
- **Predictions:** +20 to +60 bp to the close; stronger outside earnings and for names with low base-rate coverage; doubt it if the edge vanishes once EV1 names are removed.
- **Closest known effect:** news-intensity effects on volatility; the directional continuation is the claim here.
- **Priority:** B — few but large events.

#### EV5 · `news_stale_repeat_fade` — textually stale story, price reacts anyway
- **Thesis:** A story that largely repeats one from earlier in the week carries no information, yet attention-driven traders react. The reaction reverses.
- **Origin:** Tetlock (2011, *checked*); Fedyk and Hodson (When can the market identify old news?, from memory).
- **Type · shape · horizon:** reversal · time series · overnight (to the close and next day)
- **Instruments and universe:** single stocks, all ranks; bodies needed, so 2019-2023 is the dense sample.
- **Inputs and timing:** body text at T; similarity to the name's previous 10 Stories (bag of words or embeddings, fitted on pre-2012 text only).
- **Rule:** staleness = mean cosine similarity of the article to the name's previous 10 Stories. If staleness is in the top quintile (within year) and |z-move of AR(T−1, T+15)| ≥ 2, enter E2 against the move at T+15. Exit MOC; variant exit at the next close. Hedge SPY.
- **Variants:** recombination staleness (text covered by the union of earlier stories) against simple reprints; LLM answer to "does this add a new fact?"; exits MOC / next close / 3 sessions. Expect recombination stories strongest.
- **Costs:** 3-6 trades a day; needs 12-15 bp; lever: MOC exit.
- **Predictions:** +10 to +25 bp; stronger in retail-heavy names; doubt it if stale stories simply cause no reaction (then there is nothing to fade).
- **Closest known effect:** Tetlock's weekly reversal; this is intraday and conditional on a visible overreaction.
- **Priority:** B — sound literature, uneven body coverage before 2019.

#### EV6 · `nonews_shock_reversal` — a large move with no information behind it
- **Thesis:** A sharp intraday move with no Story, filing or analyst item is more likely a liquidity shock (a large order, a stop run) than information, and liquidity shocks revert as providers are paid.
- **Origin:** adapted from Chan (2003, *checked*) and Boudoukh, Feldman, Kogan and Richardson (2019, *checked*); intraday timing is new.
- **Type · shape · horizon:** reversal · time series · intraday (30 min to close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** minute bars; all event tables (Benzinga, EDGAR, analyst items) up to the decision; sector ETF move.
- **Rule:** at each 5-minute mark, if the sector-adjusted 30-minute z-move is ≥ 4 in absolute value, RVOL ≥ 3, and there is no event on the name since the previous close and none on a top-5 linked peer in the last 2 hours, wait 5 minutes (to let a late Benzinga story appear), re-check, then enter E2 against the move. Exit after 60 minutes or MOC. Sector hedge.
- **Variants:** z 3 / 4 / 5; wait 5 / 15 / 30 minutes; exit 30 / 60 minutes / MOC / next open; down-shocks only. Expect a 15-minute wait with a 60-minute exit strongest.
- **Costs:** 5-15 trades a day; needs 10 bp; lever: limit entry at the extreme.
- **Predictions:** +15 to +40 bp; stronger for down-shocks, in the last two hours, in high-VIX regimes; doubt it if a story appears within the hour in a large share of cases (Benzinga lag makes "no news" unreliable; measure that share first).
- **Closest known effect:** no-news reversal (monthly, daily). New: minute-level identification and the wait for late stories.
- **Priority:** A — a clean control group for every news thesis and likely an edge itself.

#### EV7 · `nonews_shock_informed_continuation` — a no-news move with an institutional footprint
- **Thesis:** Not every no-news move is noise. A move built by blocks and exchange-traded signed flow, with retail on the other side, looks like someone trading ahead of news that is not yet public; it continues until the news arrives.
- **Origin:** new; motivated by Hendershott, Livdan and Schürhoff (2015, from memory).
- **Type · shape · horizon:** flow · time series · overnight (to the close and next open)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** new per-5-minute trade features: tick-rule signed volume split by venue (TRF or exchange), block volume share, sub-penny retail imbalance. All known at the end of each bucket.
- **Rule:** same no-news trigger as EV6 but at z ≥ 2.5 over 60 minutes. Footprint score = sign-consistent exchange order-flow imbalance (≥ 0.2 of volume) + block share above the name's 80th percentile + retail imbalance of the opposite sign. If all three hold, enter E2 with the move. Exit next MOO (main) or MOC. SPY hedge.
- **Variants:** two of three conditions; exit MOC / next MOO / first Story or filing on the name; move window 30 / 60 / 120 minutes. Expect next-open exit strongest (news often comes after the close).
- **Costs:** 2-5 trades a day; needs 10 bp; lever: MOO exit.
- **Predictions:** +20 to +50 bp; a news item or filing in the next 2 sessions should be more frequent than for EV6 names; doubt it if EV6 and EV7 names revert alike.
- **Closest known effect:** informed trading before news. New: a rule that separates EV6 from EV7 at the time.
- **Priority:** B — needs the per-bucket trade features; high value if the split works.

#### EV8 · `news_conditioned_reversal_book` — a 15:30 book: fade no-news movers, ride news movers
- **Thesis:** The day's winners and losers are a mix of information and price pressure. Sorting the same return by whether information arrived turns a weak reversal signal into two stronger ones with opposite signs.
- **Origin:** adapted from Chan (2003, *checked*); the cross-sectional intraday book is new.
- **Type · shape · horizon:** relative value · cross-sectional · overnight (15:30 to next open or close)
- **Instruments and universe:** long-short baskets, L1000, sector-neutral.
- **Inputs and timing:** return from the previous close to 15:30; event tables to 15:30 (earnings, Stories, 8-Ks, analyst items since the previous close).
- **Rule:** at 15:30 compute each name's sector-adjusted return since the previous close, r. News names (any event since the previous close): score = +r. No-news names: score = −r. Go long the top decile and short the bottom decile of the score within each group, MOC entry, exit next MOO (main) or next MOC. Dollar- and sector-neutral.
- **Variants:** r since the open instead of the previous close; exit next MOO / 10:30 / MOC; news group restricted to first Stories and 8-Ks (drop analyst echo); weight by |r|. Expect the no-news leg strongest to the next open, the news leg to the next close.
- **Costs:** about 200 names a day, both legs at auctions: 2-3 bp round trip; needs 5 bp.
- **Predictions:** +5 to +15 bp per name-day for each leg; stronger in high-volatility regimes; doubt it if the two legs have the same sign.
- **Closest known effect:** short-term reversal conditional on news. New: decided at 15:30, traded in the auctions.
- **Priority:** A — cheap to trade, broad, and a direct test of the lens's core claim.

#### EV9 · `lunch_news_slow_drift` — news at lunch is priced slowly
- **Thesis:** Between about 11:30 and 13:30 volume and attention are lowest. News released then is priced more slowly, so drift per unit of initial move is larger and lasts into the afternoon ramp in volume.
- **Origin:** new; attention literature (DellaVigna and Pollet 2009; Hirshleifer, Lim and Teoh 2009, from memory).
- **Type · shape · horizon:** momentum · time series · intraday (to the close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** first Story or non-earnings 8-K with T in 11:30-13:30; minute bars.
- **Rule:** at T+10, if |z-move of AR(T−1, T+10)| ≥ 1.5 (a lower bar than EV1 because volume is thin), enter E2 with the move. Exit MOC. SPY hedge. Compare with the same rule for T in 09:45-11:00 and 14:00-15:00.
- **Variants:** entry at T+10 / T+20; exit 14:30 / 15:30 / MOC; 8-Ks only (no newsroom lag). Expect 8-Ks with MOC exit strongest.
- **Costs:** 3-8 trades a day; needs 8-10 bp (midday spreads are the day's second lowest).
- **Predictions:** drift per trade 1.5-2 times that of morning stories of equal initial z; doubt it if the ratio is at or below one.
- **Closest known effect:** Friday and busy-day inattention; this is the time-of-day analogue.
- **Priority:** B — simple and cheap to test alongside EV1.

#### EV10 · `late_day_news_overnight` — news in the last hour, priced overnight
- **Thesis:** News arriving after about 15:00 leaves too little time for slow investors; closing-auction flows that day are dominated by index and risk trades unrelated to the news. The rest of the reaction comes overnight and the next morning.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · overnight (MOC to next open or 10:30)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** first Story or non-earnings 8-K with T in 15:00-15:40 (must precede the MOC cut-off of the listing exchange by 5 minutes); minute bars.
- **Rule:** direction = sign of AR(T−1, min(T+8, cut-off − 2)); require |z| ≥ 1.5. Enter MOC. Exit next MOO (main). SPY hedge held overnight.
- **Variants:** exit next MOO / next 10:00 / next MOC; enter by E2 at once instead of MOC; include T in 15:40-16:00 with entry in the after-hours session (cost unknown, judge fills from after-hours bars). Expect exit at 10:00 strongest.
- **Costs:** 2-6 trades a day; auctions both sides: needs 5 bp.
- **Predictions:** +10 to +30 bp overnight; stronger for negative news (shorts need a locate) and smaller names; doubt it if the overnight return is unrelated to the pre-close sign.
- **Closest known effect:** overnight price discovery (Barclay and Hendershott 2003, from memory). New: late-session events as the trigger.
- **Priority:** B — cheap execution, modest count.

#### EV11 · `after_hours_news_next_open` — after-hours stories and the next morning
- **Thesis:** After-hours trading is thin and dominated by fast traders; price discovery is incomplete. For non-earnings news after the close, the after-hours move under-states the full reaction, and the rest shows up between the open and mid-morning.
- **Origin:** adapted from Barclay and Hendershott (2003) and Jiang, Likitapiwat and McInish (2012), both from memory.
- **Type · shape · horizon:** momentum · time series · intraday (next open to 10:30 or close)
- **Instruments and universe:** single stocks, L1000 (after-hours bars exist for most of them).
- **Inputs and timing:** first Story or 8-K (non-earnings) with T in 16:00-20:00; after-hours minute bars; the next open.
- **Rule:** r_ah = return from the 16:00 official close to the last after-hours trade (need ≥ 20 after-hours trades after T). r_gap = close to next open. If sign(r_ah) = sign(r_gap) and |r_gap| ≥ 1.5 daily-σ-scaled overnight z, enter MOO with the gap; exit 10:30 (main) or MOC. If the gap has given back more than half of r_ah, no trade (variant: trade the give-back direction). SPY hedge.
- **Variants:** exit 10:00 / 10:30 / MOC; entry at 09:35 E2 instead of MOO; split by after-hours volume (thin moves are less trustworthy). Expect MOO-to-10:30 on high after-hours volume strongest.
- **Costs:** 5-10 trades a day; MOO entry, one crossing near 10:30: about 4-5 bp; needs 8 bp.
- **Predictions:** +10 to +25 bp; stronger for 8-Ks than Stories; doubt it if gaps on news fade like gaps on no news (EV13).
- **Closest known effect:** post-announcement drift measured from the open. New: non-earnings, with the after-hours path as a filter.
- **Priority:** B — many events, cheap entry; the after-hours filter is untested.

#### EV12 · `premarket_news_open_drift` — pre-open news that the pre-market did not trade
- **Thesis:** A story at 07:00 with real pre-market volume is mostly priced by the open. A story with little pre-market trading is priced by the opening auction alone, which is a single noisy print; the adjustment continues in the first hour.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · intraday (open to 10:30)
- **Instruments and universe:** single stocks, all ranks; S1000 gets its own test.
- **Inputs and timing:** first Story or 8-K with T between the previous 20:00 and 09:25; pre-market bars (04:00-09:30) volume after T; the opening print (first regular minute); 09:30-09:45 bars.
- **Rule:** participation = pre-market dollar volume after T ÷ the name's median daily dollar volume. For names with participation in the bottom half and |overnight z| ≥ 1.5, at 09:45 require AR(open, 09:45) to have the gap's sign; enter E2 with the gap; exit 10:30 or 11:30. SPY hedge.
- **Variants:** no confirmation (enter MOO); exits 10:30 / 11:30 / MOC; T after 08:30 only (least time). Expect late pre-market stories with confirmation strongest.
- **Costs:** 10-20 trades a day; entry at 09:45 costs about 6-9 bp round trip in L1000; needs 15 bp; lever: MOO entry variant.
- **Predictions:** +10 to +30 bp; stronger when T is within 60 minutes of the open; doubt it if high-participation names drift just as much.
- **Closest known effect:** opening price discovery. New: pre-market participation as a measure of how much is already priced.
- **Priority:** A — many events every day, and the measure of "already priced" is concrete.

#### EV13 · `gap_news_vs_nonews` — overnight gaps with and without a reason
- **Thesis:** A gap with a public reason is information; a gap without one is overnight price pressure in a thin market and tends to fade after the open.
- **Origin:** adapted from Chan (2003, *checked*) and from the overnight-intraday tug of war (Lou, Polk and Skouras 2019, from memory).
- **Type · shape · horizon:** relative value · cross-sectional · intraday (open to close)
- **Instruments and universe:** long-short, L1000, sector-neutral.
- **Inputs and timing:** overnight return (previous close to the opening auction), known at the open; all events between the previous 15:30 and 09:25.
- **Rule:** at the open, take names with |overnight sector-adjusted z| ≥ 2. No-event names: trade against the gap. Event names: trade with it. Enter E2 at 09:35 (variant MOO, using the pre-market last price at 09:25 as the gap estimate), exit MOC. Equal weight within each group, sector-neutral.
- **Variants:** exit 10:30 / 12:00 / MOC; z 1.5 / 2 / 3; earnings gaps excluded or separate (section C); market-gap days separate. Expect the no-news fade strongest to 10:30 and the news leg to the close.
- **Costs:** 20-50 names a day; 09:35 entry and MOC exit: about 6 bp; needs 10 bp; lever: MOO entry.
- **Predictions:** no-news fade +10 to +25 bp, news leg +5 to +20 bp; doubt it if both groups fade (then gaps are over-shot regardless of news).
- **Closest known effect:** gap fade. New: split by timestamped information.
- **Priority:** A — frequent, simple, cheap variants exist.

#### EV14 · `weekend_news_monday` — weekend and Friday-evening news
- **Thesis:** News published between Friday's close and Monday's pre-market has two days to be read but no market to trade in; Monday's open concentrates the reaction and can over- or under-shoot. Bad news is disproportionately released then, and holders react slowly.
- **Origin:** adapted from DellaVigna and Pollet (2009) and Niessner (2015, strategic disclosure timing), from memory.
- **Type · shape · horizon:** momentum · time series · intraday (Monday open to close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** Stories and 8-Ks with T from Friday 16:00 to Monday 04:00 (or the session before a holiday); Monday's open.
- **Rule:** for names with such an event and |gap z| ≥ 1, enter MOO with the gap, exit MOC. Hedge SPY. Compare with Tuesday-Friday after-close events (EV11) as the control.
- **Variants:** negative gaps only; Friday 16:00-20:00 against Saturday-Sunday; exit 10:30 / MOC / Tuesday close. Expect negative Friday-evening 8-Ks strongest (see EV92).
- **Costs:** 5-15 trades each Monday; auctions: needs 5 bp.
- **Predictions:** +10 to +30 bp on negative events; doubt it if Monday drift equals the mid-week control.
- **Closest known effect:** Friday inattention. New: applied to all timestamped events and traded intraday on Monday.
- **Priority:** B — one day a week, but bad news clusters there.

#### EV15 · `neglected_name_news` — the first story in a long time
- **Thesis:** A name with no coverage for a month has few people set up to react. Its first story is priced slowly, and in the small half "no news" is the normal state, so such events are informative.
- **Origin:** new; investor-recognition and inattention literature.
- **Type · shape · horizon:** momentum · time series · days (entry intraday, exit in 1-3 sessions)
- **Instruments and universe:** single stocks, ranks 500-2,000.
- **Inputs and timing:** Story at T with no article of any kind on the name in the previous 30 calendar days; minute bars.
- **Rule:** at T+15 (session) or 09:45 (pre-open stories), direction = sign of AR since the previous close or T−1, whichever is later; require |z| ≥ 1.5. Enter E2; exit MOC of the next session. Sector hedge.
- **Variants:** drought 30 / 60 / 90 days; exits MOC same day / next close / 3 sessions; exclude earnings (they break every drought). Expect the 3-session exit strongest.
- **Costs:** 3-8 trades a day; needs 25 bp (wide spreads); lever: MOC exits, hold longer.
- **Predictions:** +30 to +80 bp over 2 sessions; stronger the longer the drought; doubt it if the result is the same as for well-covered names.
- **Closest known effect:** neglected-firm under-reaction. New: defined from the newsroom's own coverage gap.
- **Priority:** B — strong story in the small half, where costs are highest.

#### EV16 · `news_volume_without_price` — heavy trading on news, little price change
- **Thesis:** When a story draws heavy volume but the price barely moves, two sides disagree and one is absorbing the other. Once the absorbing side is done, the price moves in the direction of the net aggressive flow.
- **Origin:** new.
- **Type · shape · horizon:** flow · time series · intraday (30 min to close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** first Story or 8-K at T; per-minute tick-rule signed volume (new feature) T to T+20; minute bars.
- **Rule:** at T+20, if RVOL(T, T+20) ≥ 4 and |z-move| < 0.75, compute OFI = signed volume ÷ volume over the window. If |OFI| ≥ 0.15, enter E2 in the direction of OFI. Exit after 90 minutes or MOC. SPY hedge.
- **Variants:** exit 60 / 90 minutes / MOC; non-retail OFI only (drop sub-penny prints); mirror rule: enter against OFI (if absorption marks a wall). Expect non-retail OFI strongest.
- **Costs:** 3-6 trades a day; needs 8-10 bp.
- **Predictions:** +10 to +25 bp; doubt it if the sign of OFI is unrelated to the later move.
- **Closest known effect:** volume-return dynamics after news. New: the "disagreement first" filter.
- **Priority:** C — speculative, cheap once the per-minute flow features exist.

#### EV17 · `news_price_without_volume_fade` — a move on news nobody traded
- **Thesis:** A price move after a story on thin volume is quotes backing away, not investors trading. If no volume follows within minutes, the move is not validated and reverts.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · intraday (30-60 min)
- **Instruments and universe:** single stocks, ranks 300-2,000.
- **Inputs and timing:** Story at T; minute bars T−1 to T+15.
- **Rule:** if |z-move of AR(T−1, T+15)| ≥ 2 and RVOL(T, T+15) < 1.2, enter E2 against the move. Exit after 60 minutes or when half the move is retraced. Sector hedge.
- **Variants:** RVOL cap 1.0 / 1.2 / 1.5; exit 30 / 60 minutes / MOC; limit-order entry at the extreme of the move (fill if a later trade prints through the limit). Expect limit entry strongest net of costs.
- **Costs:** 3-6 trades a day; needs 15 bp; lever: limit orders.
- **Predictions:** +10 to +20 bp; doubt it if low-volume moves continue (then volume is not needed for validation).
- **Closest known effect:** volume-confirmed momentum (Gervais, Kaniel and Mingelgrin 2001, daily, from memory).
- **Priority:** C — small expected edge; limit-order fills decide it.

#### EV18 · `news_retail_vs_institutions` — after news, side with the non-retail flow
- **Thesis:** After a story retail traders tend to be contrarian on bad news and attention-buyers on good news; institutions trade on the content. When the two disagree in the first half hour, the non-retail side predicts the rest of the day and the next.
- **Origin:** adapted from Kaniel, Liu, Saar and Titman (2012), Kelley and Tetlock (2013) and Boehmer, Jones, Zhang and Zhang (2021), from memory.
- **Type · shape · horizon:** flow · time series · overnight (to the close and next close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** first Story or 8-K at T; per-5-minute sub-penny retail imbalance and tick-rule imbalance of non-TRF volume (new features), T to T+30.
- **Rule:** at T+30, retail_oib and exch_oib over the window. If they have opposite signs and |each| ≥ its own 70th percentile, enter E2 with exch_oib. Exit MOC (main) or next MOC. SPY hedge.
- **Variants:** window 15 / 30 / 60 minutes; exit MOC / next MOC; pre-open news with the 09:30-10:00 window (`ofi_tick_first30` and the retail analogue). Expect next-close exit strongest.
- **Costs:** 5-10 trades a day; needs 8 bp.
- **Predictions:** +10 to +30 bp to the next close; stronger on negative news (retail buys the dip); doubt it if retail flow has the better sign (some papers find retail informed around news).
- **Closest known effect:** retail order imbalance predicting returns. New: the disagreement trigger right after an event.
- **Priority:** B — the literature disagrees on who is informed, so the test is informative.

#### EV19 · `news_day_two_morning` — the second-day reaction
- **Thesis:** A news day ends with unfinished business: overnight readers, analysts' notes the next morning, funds that trade on a one-day lag. The first hour of day 2 continues day 1's news-driven move.
- **Origin:** adapted from Jiang, Li and Wang (2021, *checked*).
- **Type · shape · horizon:** momentum · cross-sectional · overnight (MOC day 1 to 10:30 day 2)
- **Instruments and universe:** long-short, L1000, sector-neutral.
- **Inputs and timing:** for each name with a first Story or 8-K in day 1's session before 15:00: news-window return = AR(T−1, 15:30).
- **Rule:** at 15:30 rank event names by news-window z; long the top third, short the bottom third, enter MOC, exit 10:30 next day by E2 (main) or next MOO. Sector-neutral, equal weight.
- **Variants:** exit next MOO / 10:30 / next MOC; use the news-window return against the full-day return (the non-news part should not predict); events before 12:00 only. Expect news-window sorting to beat full-day sorting.
- **Costs:** 20-40 names a day; MOC in, one crossing out: about 4 bp; needs 7 bp.
- **Predictions:** +5 to +15 bp per name; this thesis is robust to late Benzinga timestamps by construction (a late T only shortens the window); doubt it if full-day return sorts equally well.
- **Closest known effect:** Jiang-Li-Wang news-return drift; here limited to the first morning to keep the cost-to-edge ratio low.
- **Priority:** A — robust to timestamp lag and cheap to trade.

#### EV20 · `analyst_echo_overnight` — front-run the next morning's analyst notes
- **Thesis:** After a large news-driven move, brokers publish rating and target changes the next morning in the direction of the move. Their clients trade on them at and after the open. Holding overnight from the news day's close captures the echo.
- **Origin:** new; motivated by Altinkilic and Hansen (2009, recommendations piggyback on news, from memory).
- **Type · shape · horizon:** momentum · time series · overnight (MOC to next 10:00)
- **Instruments and universe:** single stocks, L1000 with ≥ 5 distinct brokers in the past year (analysts must exist to echo).
- **Inputs and timing:** day-1 event names with |AR(prev close, 15:30)| ≥ 3 daily-σ-scaled z; broker counts from parsed analyst items known before day 1.
- **Rule:** at 15:30 select such names; enter MOC with the move; exit at 10:00 next day (E2). SPY hedge.
- **Variants:** exit MOO / 10:00 / MOC; require that no analyst item has yet appeared on day 1; negative moves only (downgrades after bad news are near-certain). Expect negative moves with no analyst item yet strongest.
- **Costs:** 3-8 trades a day; needs 6 bp.
- **Predictions:** +10 to +25 bp; the frequency of next-morning analyst items should be several times the base rate; doubt it if echo days show reversal at the open (the echo is the top).
- **Closest known effect:** analyst piggybacking. New: trade the predictable echo itself.
- **Priority:** B — a predictable follow-on flow; few trades.

#### EV21 · `attention_open_fade` — yesterday's attention makes today's open too high
- **Thesis:** Retail buyers act on yesterday's vivid events at today's open, pushing the opening price up; the price falls back during the day.
- **Origin:** Berkman, Koch, Tuttle and Zhang (2012, Paying attention: overnight returns and the hidden cost of buying at the open, from memory); Akbas, Boehmer, Jiang and Koch (2022, from memory).
- **Type · shape · horizon:** reversal · cross-sectional · intraday (open to close)
- **Instruments and universe:** short basket against sector ETFs, all ranks; main in retail-heavy names.
- **Inputs and timing:** day t−1 attention = article count on the name (rows, incl. list channels) relative to its 60-day mean, plus |return| and RVOL of t−1; overnight return into t; all known at the open of t.
- **Rule:** at the open of t, names in the top 5% of t−1 attention with a positive overnight return above 1 z: short MOO, cover MOC. Hedge with the sector ETF. Skip names with a fresh event after the previous close (those are EV11/EV12).
- **Variants:** cover 10:30 / 12:00 / MOC; attention from articles only against articles + price; long side (high attention, negative gap) as a test of asymmetry. Expect the short side only, strongest to noon.
- **Costs:** 10-30 names a day; auctions both sides: 2-3 bp; borrow cost on crowded names; needs 5-8 bp.
- **Predictions:** +10 to +30 bp; stronger in 2020-2021 and for names in `movers`, `trading ideas`, `social media` channels; doubt it if the fade is absent outside 2020-2021.
- **Closest known effect:** Berkman et al. New: attention measured from the newsroom and timed with auctions.
- **Priority:** A — auction-to-auction, known mechanism, many names.

#### EV22 · `llm_direction_materiality` — a language model reads the story
- **Thesis:** Most stories are immaterial; a few change the value of the firm. A reader that scores direction and materiality at T can act before the slow part of the market, and can ignore the noise that dilutes every count-based news signal.
- **Origin:** adapted from von Beschwitz, Keim and Massa (2020, news analytics, from memory); the anonymised LLM read is ours.
- **Type · shape · horizon:** event · time series · intraday (5 min to close)
- **Instruments and universe:** single stocks, all ranks; score only first Stories with a body (cost control: about 20-40k articles a year).
- **Inputs and timing:** title, teaser and body at T (latest version: a caveat, since under 2% of rows are edited more than an hour later).
- **Rule:** ask the model: (1) direction for the equity, −2…+2; (2) materiality, 0-3; (3) is this new information or a report of something already public, and when; (4) event class. If |direction| = 2, materiality ≥ 2 and "new", enter E2 at T+1 in the model's direction. Exit MOC. SPY hedge. Size by materiality.
- **Variants:** require price agreement at T+3 (model and market agree); exits T+30 / MOC / next close; trade only where the price has moved less than 0.5 σ by T+1 (unpriced). Expect the unpriced subset to the close strongest.
- **Costs:** 5-15 trades a day; needs 10 bp.
- **Predictions:** +20 to +50 bp to the close on the unpriced subset; doubt it if the edge exists only in the first minute (then it is a latency game we cannot win).
- **Closest known effect:** news sentiment analytics. New: materiality and "already public" judged by a model, and the unpriced filter.
- **Priority:** A — the owner's own example, built so it can be tested honestly.

#### EV23 · `llm_market_disagreement` — when the reader and the tape disagree
- **Thesis:** If a careful reading says "clearly good" and the stock falls in the first minutes (or the reverse), either the reading misses something or the first trades were noise. Testing which side wins tells us whether to follow or fade first reactions.
- **Origin:** new.
- **Type · shape · horizon:** other · time series · intraday (15 min to close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** EV22's scores at T; AR(T−1, T+10).
- **Rule:** if |direction| = 2, materiality ≥ 2, and z-move of AR(T−1, T+10) ≤ −1 in the model's terms (price moved against the reading), enter E2 at T+10 in the model's direction. Exit MOC; stop at a further 1.5 σ against. SPY hedge. The mirror variant follows the tape.
- **Variants:** follow the model / follow the tape; T+5 / T+10 / T+30; earnings-related stories separately (the tape usually knows guidance the headline omits). Expect "follow the model" to work off earnings and "follow the tape" on earnings.
- **Costs:** 1-4 trades a day; needs 10 bp.
- **Predictions:** +10 to +30 bp off earnings; doubt it if the tape wins everywhere (then EV22 adds nothing beyond EV1).
- **Closest known effect:** none direct.
- **Priority:** B — few trades, high diagnostic value.

#### EV24 · `llm_complexity_underreaction` — news that is hard to read
- **Thesis:** News that needs work to value (a contract with staged payments, a regulatory step, a legal ruling, a change in terms of debt) is priced more slowly than news with a number in the headline.
- **Origin:** adapted from Cohen and Lou (2012, Complicated firms, from memory); the article-level measure is new.
- **Type · shape · horizon:** momentum · time series · days (entry intraday, 1-3 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** EV22's read, plus: "how hard is it to put a dollar value on this for shareholders, 0-3?" and "is a headline number given?".
- **Rule:** for stories with materiality ≥ 2 and complexity ≥ 2, at T+30 take the sign of AR(T−1, T+30) (or the model's direction if |z| < 1). Enter E2; exit MOC of the next session. Sector hedge.
- **Variants:** exits same MOC / next MOC / 3 sessions; complexity proxy without LLM: 8-K item count ≥ 3 or body length in the top decile; compare with simple, high-materiality stories. Expect 3-session exits strongest.
- **Costs:** 2-5 trades a day; needs 12 bp.
- **Predictions:** drift over 2 sessions at least twice that of simple stories of equal first move; doubt it if complexity only predicts volatility.
- **Closest known effect:** complicated-firm under-reaction. New: complexity of the item, not the firm.
- **Priority:** B — longer hold makes costs small; needs the LLM read.

#### EV25 · `llm_original_vs_recap` — is this the first telling?
- **Thesis:** The newsroom mixes first reports with recaps. Only first reports are worth chasing; recaps are worth fading when they draw attention. A model can tell which from the text ("announced today" against "shares are trading higher after").
- **Origin:** new.
- **Type · shape · horizon:** event · time series · intraday (5 min to close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** title, teaser, body at T; question: "does the text describe an announcement being made now, an announcement made earlier (how much earlier), or a price move?".
- **Rule:** label each Story original / lagged / move-recap. Originals: apply EV1 with the confirmation window cut to 2 minutes. Lagged (≥ 30 minutes old by the text): no entry on the first reaction; apply EV19. Move-recaps: apply EV3. Report the three groups side by side.
- **Variants:** a keyword rule without the LLM (fixed list of phrases written before testing); per-channel priors (`press releases`, `exclusives` are original by construction). Expect the LLM label to sharpen EV1 and EV3 both.
- **Costs:** as EV1 and EV3; the LLM adds a cost per article.
- **Predictions:** originals show most of the move after T, recaps most before; doubt the label if pre-move shares do not differ between groups.
- **Closest known effect:** none; it is the direct answer to the late-timestamp problem.
- **Priority:** A — fixes the main weakness of the news data.

#### EV26 · `untagged_mention_propagation` — firms named in the text but not tagged
- **Thesis:** A story about firm A often names a customer, supplier, partner or rival B in the body without tagging B's ticker. Traders who follow B by ticker never see it. B's price reacts late.
- **Origin:** new; related to Scherbina and Schlusche (2015, links from news, from memory).
- **Type · shape · horizon:** lead-lag · time series · intraday (30 min to close, next open)
- **Instruments and universe:** single stocks (B), all ranks; A must have a |z| ≥ 3 reaction.
- **Inputs and timing:** body at T; entity extraction (a fixed company-name dictionary built point in time from the security master, or an LLM) for names not in `tickers`; A's reaction to T+10.
- **Rule:** when A's AR(T−1, T+10) has |z| ≥ 3, for each untagged B ask the model for B's role (customer, supplier, partner, rival, acquirer, other) and the expected sign for B. If B's own |z| over the same window is < 1, enter B by E2 in the expected sign. Exit MOC (main). Hedge with B's sector ETF.
- **Variants:** dictionary-only with the sign set by role defaults (rival negative on A's win, others positive); exit MOC / next MOO / next MOC; tagged co-mentions as the comparison (EV151). Expect untagged to beat tagged.
- **Costs:** 2-6 trades a day; needs 10 bp.
- **Predictions:** +15 to +40 bp; stronger when B is larger than A (nobody maps a small firm's news to a large one) only if A is a material counterparty; doubt it if B does not move even by the next close.
- **Closest known effect:** economic-links momentum (Cohen and Frazzini 2008, monthly). New: the link is created by the article at T, and it is one most systems miss.
- **Priority:** A — uses the bodies in a way a ticker feed cannot.

#### EV27 · `rule201_news_day` — short-sale restriction triggered by bad news
- **Thesis:** When bad news takes a stock down 10% from the previous close, Rule 201 bars shorting at the bid for the rest of that day and all of the next. Selling pressure loses its most aggressive part; the price stabilises or bounces while the rule is on, and the decline can resume when it lifts.
- **Origin:** new as an intraday rule; Rule 201 studies (Jain, Jain and McInish 2012, from memory) found limited effects on average.
- **Type · shape · horizon:** reversal · time series · overnight (trigger to next close; then day 3)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** minute lows against the previous official close (trigger time = first trade at −10% or lower); event tables for whether there is news.
- **Rule:** at the trigger + 15 minutes, if a negative event exists since the previous close, enter long by E2; exit next MOC. Variant leg: short at the MOC of the day after the trigger, cover one session later (the rule lifts). Sector hedge.
- **Variants:** with news / without news; entry +15 / +60 minutes / MOC of the trigger day; exclude earnings. Expect the no-news triggers to bounce more, the news triggers to resume falling on day 3.
- **Costs:** 2-6 a day (many more in stress); needs 20 bp (volatile names, wide spreads).
- **Predictions:** +20 to +60 bp to the next close for no-news triggers; doubt it if news triggers keep falling through the restricted day (then the rule does not bind).
- **Closest known effect:** price-test restrictions. New: split by news and traded on the rule's own clock.
- **Priority:** C — interesting mechanics, uncertain sign.

#### EV28 · `halt_reopen_after_news` — reopening after a news halt
- **Thesis:** A halted stock reopens through an auction with a wide range of opinions and little depth; the reopening print often overshoots, and the first minutes after it give back part of the jump.
- **Origin:** adapted from Corwin and Lipson (2000, order flow and liquidity around NYSE trading halts) and Christie, Corwin and Harris (2002), from memory.
- **Type · shape · horizon:** reversal · time series · minutes (5-30 min after reopening)
- **Instruments and universe:** single stocks, all ranks; halts approximated.
- **Inputs and timing:** a gap of ≥ 5 minutes with no bar during the session in a name that normally trades every minute (≥ 95% of minutes with a bar in the prior 20 sessions), followed by a bar whose open is ≥ 3% from the last pre-gap close; a Story or 8-K inside or just before the gap marks it as a news halt.
- **Rule:** at the end of the first full minute after trading resumes, enter E2 against the jump. Exit 30 minutes later or MOC. Sector hedge. Separate test for volatility pauses with no news (5-minute gaps after a fast move).
- **Variants:** with the jump instead (continuation); exit 10 / 30 minutes / MOC; jumps above 10% only. Expect the fade for no-news pauses and continuation for news halts.
- **Costs:** under 1-3 a day; needs 30 bp (spreads are wide after a halt); lever: limit orders.
- **Predictions:** ±30 to ±100 bp; doubt everything here if the halt proxy mislabels more than a third of cases (check against a hand sample).
- **Closest known effect:** post-halt volatility and reversal. New: nothing but the data; listed under "Data we lack" for true halt flags.
- **Priority:** C — depends on the quality of the proxy.

---

## B. News by topic (Benzinga channels and LLM topic reads)

Channel labels drift over the years (the news card shows it), and they are in the article's latest version. Each rule below uses a channel only as a filter for which articles to look at, takes T from `published`, and states a variant in which an LLM assigns the topic from the text.

#### EV29 · `fda_decision_intraday` — regulatory decisions for drug and device makers
- **Thesis:** An approval, rejection or trial read-out changes a small biotech's value by tens of percent. The first print is set by a few fast traders; specialist funds re-underwrite over hours and generalists over days.
- **Origin:** new as an intraday rule; biotech event studies are many (from memory).
- **Type · shape · horizon:** momentum · time series · overnight (to the close and next close)
- **Instruments and universe:** single stocks with SIC 2833-2836, 3841-3845, 8731; mostly ranks 500-2,000. XBI hedge.
- **Inputs and timing:** Story in channel `fda` (or `biotech` with an LLM topic of "regulatory decision or clinical result") at T; minute bars.
- **Rule:** at T+10, if |AR(T−1, T+10)| ≥ 5% (against XBI) with RVOL ≥ 5, enter E2 with the move. Exit MOC; variant next MOC. Hedge XBI.
- **Variants:** negative moves only (rejections and failed trials drift as holders exit over days); |move| 5% / 10% / 20%; pre-open events with a 09:45 entry. Expect negative events to the next close strongest.
- **Costs:** under 1-2 a day; needs 40 bp (spreads of 10-30 bp after such moves); lever: MOC.
- **Predictions:** negative: −50 to −150 bp further over 2 sessions; positive: near zero or reversal (EV30); doubt it if negative events bounce.
- **Closest known effect:** drift after extreme bad news. New: intraday entry, XBI hedge.
- **Priority:** B — large moves, few events.

#### EV30 · `fda_approval_sell_the_news` — approvals in small biotechs fade
- **Thesis:** An expected approval was bought in advance by event traders who sell into the announcement, and the company often raises equity within days. The pop fades.
- **Origin:** new (practitioner lore, untested here).
- **Type · shape · horizon:** reversal · time series · days (entry intraday, exit in 1-5 sessions)
- **Instruments and universe:** single stocks, biotech SICs, market cap under about $5bn (point in time).
- **Inputs and timing:** as EV29, positive events; run-up = sector-adjusted return over the 20 sessions before T (daily data); shelf on file (S-3 `shelf_registration` or EFFECT within 3 years).
- **Rule:** if AR(T−1, T+30) ≥ +5%, the 20-session run-up is ≥ +15% and a shelf is on file, short by E2 at T+30; cover at the MOC 3 sessions later. Hedge XBI. Skip hard-to-borrow names (short interest above 20% of float from 2018).
- **Variants:** no run-up condition; cover same MOC / 3 / 5 sessions; LLM confirms "approval was the expected outcome". Expect run-up plus shelf strongest.
- **Costs:** a few a month; needs 50 bp including borrow.
- **Predictions:** −100 to −300 bp over 3 sessions; an offering within 5 sessions in a visible share of cases; doubt it if approvals drift up.
- **Closest known effect:** "buy the rumour, sell the news". New: the shelf-on-file filter.
- **Priority:** C — few events, risky shorts, but large per-trade size.

#### EV31 · `offering_priced_overnight_rebound` — follow-on offerings priced overnight
- **Thesis:** An overnight follow-on is priced at a discount and allocated to funds; the stock opens near the offer price under pressure from arbitrage shorts and flippers, then recovers part of the discount as the supply is absorbed.
- **Origin:** adapted from Corwin (2003) and Altinkilic and Hansen (2003) on SEO discounts and from Gerard and Nanda (1993), all from memory.
- **Type · shape · horizon:** reversal · time series · intraday (open to close, next days)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** a 424B5 / 424B4 / 424B7 (`offering`, `resale_offering`, not `note_program`) accepted between the previous 16:00 and 09:25, or a Story in channel `offerings` in the same window; overnight return ≤ −3%.
- **Rule:** enter long MOO; exit MOC. Sector hedge. Variant: enter at 10:00 by E2 after the first half hour's selling.
- **Variants:** exit MOC / next MOC / 5 sessions; primary (424B5) against selling-holder (424B7) offerings; gap −3% / −6% / −10%; LLM extracts the offer price from the Story so the trade is long only when the open is at or below the offer price. Expect "open below offer price" strongest.
- **Costs:** 1-3 a day; MOO to MOC: 3 bp; needs 10 bp.
- **Predictions:** +30 to +80 bp open to close; stronger for larger discounts and in up markets; doubt it if the first-day return from the open is negative for primaries (dilution news still being priced).
- **Closest known effect:** SEO price pressure and recovery. New: entry at the open on the pricing morning.
- **Priority:** A — forced, visible supply with a known clearing price.

#### EV32 · `offering_intraday_announcement` — an offering or shelf announced during the session
- **Thesis:** An intraday announcement of an equity raise (less common, often smaller firms or at-the-market programmes) drops the price at once, and the fall continues as the deal is marketed and shorts press toward the expected offer price.
- **Origin:** new as an intraday rule; Henry and Koski (2010, shorting around SEOs, from memory).
- **Type · shape · horizon:** momentum · time series · overnight (to the close and next open)
- **Instruments and universe:** single stocks, all ranks; borrowable names.
- **Inputs and timing:** Story in `offerings` or a 424B5 / 424B3 prospectus supplement / S-3 accepted 09:30-15:30 at T.
- **Rule:** at T+5, if AR(T−1, T+5) ≤ −1.5%, short by E2. Cover MOC (main); if the deal has not priced by the close, variant holds to the next MOO (pricing is usually overnight) and then flips to EV31.
- **Variants:** prospectus without a price drop (an ATM supplement: a slow overhang, short on strength over the next 10 sessions); cover T+60 / MOC / next MOO. Expect cover at next MOO strongest.
- **Costs:** under 1-2 a day; needs 20 bp.
- **Predictions:** −30 to −100 bp further; doubt it if the price recovers the same day in most cases.
- **Closest known effect:** SEO announcement effect.
- **Priority:** B — pairs naturally with EV31.

#### EV33 · `buyback_announcement` — repurchase announcements
- **Thesis:** A new or enlarged repurchase authorisation is a positive signal priced only partly on the day; the daily literature finds drift for months, so the first hours should show it too.
- **Origin:** adapted from Ikenberry, Lakonishok and Vermaelen (1995, from memory).
- **Type · shape · horizon:** momentum · time series · days (entry intraday, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** Story in channel `buybacks` at T (session or pre-open); LLM or a fixed regex extracts the authorised amount; market cap from the previous session.
- **Rule:** size = authorisation ÷ market cap. If size ≥ 3% (or no size but a positive first reaction of z ≥ 1), enter E2 at T+5 (09:45 for pre-open), long. Exit MOC of the 3rd session. Sector hedge. Exclude announcements inside an earnings release unless the Story is a separate item.
- **Variants:** size 3% / 5% / 10%; accelerated repurchases and tender offers (see EV104); after a drawdown (price ≥ 20% below the 52-week high: management says "cheap"); exits MOC / 3 / 10 sessions. Expect large size after a drawdown strongest.
- **Costs:** 1-3 a day; needs 10 bp over several sessions.
- **Predictions:** +20 to +60 bp over 3 sessions; doubt it if drift is absent once the earnings-day cases are removed.
- **Closest known effect:** buyback announcement drift. New: sized, intraday entry.
- **Priority:** B — well-documented daily effect, intraday entry untested.

#### EV34 · `dividend_change_news` — dividend raises, cuts, initiations and specials
- **Thesis:** Dividend changes carry management's view of durable cash flow. Cuts and omissions are priced fast but not fully; initiations and large raises drift up as income funds can now buy.
- **Origin:** adapted from Michaely, Thaler and Womack (1995, from memory).
- **Type · shape · horizon:** event · time series · days (entry intraday, exit 1-5 sessions)
- **Instruments and universe:** single stocks, dividend payers (and initiators), all ranks.
- **Inputs and timing:** Story in `dividends` at T; LLM or regex gives old and new amount; the firm's dividend history from the vendor records as known the session before (to compute the change where the text gives only the new amount).
- **Rule:** change = new ÷ last regular amount − 1. Raise ≥ 10% or initiation: long. Cut or omission: short. Enter E2 at T+5 (09:45 if pre-open, MOO if after the close). Exit MOC 3 sessions later. Sector hedge.
- **Variants:** unexpected timing (a change outside the firm's usual declaration month); specials as a separate class; exits MOC / 3 / 10 sessions. Expect cuts and initiations strongest.
- **Costs:** 2-5 a day in season; needs 8 bp.
- **Predictions:** cuts −50 to −150 bp over 3 sessions after the first reaction; raises +10 to +25 bp; doubt it if routine annual raises show the same drift as surprises.
- **Closest known effect:** dividend initiation and omission drift.
- **Priority:** B — cuts are rare but strong.

#### EV35 · `stock_split_announcement` — split announcements draw buyers
- **Thesis:** A forward split changes nothing fundamental but draws retail attention and signals confidence; the announcement pop continues for days. Reverse splits signal distress and drift down.
- **Origin:** adapted from Grinblatt, Masulis and Titman (1984) and Ikenberry, Rankine and Stice (1996), from memory.
- **Type · shape · horizon:** momentum · time series · days (entry intraday or next open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** Story in `stock split` at T (the splits table has no announcement date, so news is the only source); LLM or regex gives the ratio and direction.
- **Rule:** forward split: long by E2 at T+5 (MOO next session if after the close); exit MOC 3 sessions later. Reverse split: short, same clock. Sector hedge.
- **Variants:** exits MOC / 3 / 10 sessions; the execution day as a second event (open-to-close fade of the retail rush on the first split-adjusted session); price above $300 before a forward split. Expect high-priced names in 2020-2022 strongest.
- **Costs:** well under 1 a day; needs 10 bp.
- **Predictions:** +30 to +100 bp over 3 sessions for forward splits; doubt it if the effect is confined to a handful of mega-caps.
- **Closest known effect:** split announcement drift.
- **Priority:** C — few events in our universe.

#### EV36 · `mna_rumor_spike_fade` — takeover chatter
- **Thesis:** Most takeover rumours never become bids. The spike on a rumour story is bought by momentum and retail traders; absent a confirmation within hours, it decays.
- **Origin:** adapted from Ahern and Sosyura (2015, Rumor has it, from memory).
- **Type · shape · horizon:** reversal · time series · days (entry intraday, exit 1-5 sessions)
- **Instruments and universe:** single stocks, L1000 (borrow needed).
- **Inputs and timing:** Story in `rumors` (with or without `m&a`) at T; minute bars; LLM grades the source (named outlet citing people familiar, unsourced chatter, a denial).
- **Rule:** if AR(T−1, T+30) ≥ +3% and no 8-K, Rule 425 or SC TO filing has appeared, short by E2 at T+30; cover MOC 3 sessions later; stop out at once on any merger filing or a second Story citing talks. Sector hedge.
- **Variants:** unsourced chatter only (short) against named-outlet reports (long: these more often come true); entry T+30 / MOC / next MOO; cover MOC / 3 / 10 sessions. Expect unsourced chatter shorts strongest; the named-outlet long as the mirror.
- **Costs:** 1-2 a day; needs 20 bp; tail risk of a real bid (size small, many names).
- **Predictions:** −50 to −150 bp over 3 sessions on unsourced spikes; doubt it if the mean is driven by tail gains from real bids on the wrong side.
- **Closest known effect:** rumour overreaction. New: source grading by the model.
- **Priority:** B — a known effect with a dangerous tail; the source grade is the edge.

#### EV37 · `mna_target_rivals` — a bid for one firm reprices its rivals
- **Thesis:** A takeover bid raises the odds that similar firms are next and reveals a buyer's valuation of the industry. Rivals rise, but with a lag of minutes to hours because the link has to be made by a person.
- **Origin:** adapted from Song and Walkling (2000, acquisition probability hypothesis, from memory).
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (open or T+5 to close, next close)
- **Instruments and universe:** baskets of the target's closest rivals (same 4-digit SIC, 10-K competitor graph, text-similarity top 5), similar size or smaller.
- **Inputs and timing:** target event: Story in `m&a` with the target's jump ≥ +10% (z ≥ 5), or an SC TO-T / 8-K 1.01 with merger terms, at T; link graphs known the month before.
- **Rule:** at T+5 (or the open for overnight deals) buy the 3-5 closest rivals not yet up more than 1%, equal weight; exit MOC. Hedge with the sector ETF.
- **Variants:** exit T+60 / MOC / next MOC; rivals smaller than the target only; premium above 30% only. Expect smaller rivals to the next close strongest.
- **Costs:** about 0.5-1 events a day, 3-5 names each; needs 10 bp.
- **Predictions:** +20 to +50 bp per rival; doubt it if rivals' moves are complete at the open on overnight deals.
- **Closest known effect:** rival returns around bids. New: the intraday lag.
- **Priority:** B — clear mechanism, moderate count.

#### EV38 · `mna_acquirer_drift` — acquirers keep falling on stock deals
- **Thesis:** Acquirers paying with stock fall on the announcement (overpayment, dilution) and merger arbitrageurs short them steadily while they build the spread trade. The selling lasts days.
- **Origin:** adapted from Mitchell, Pulvino and Stafford (2004, Price pressure around mergers, from memory).
- **Type · shape · horizon:** momentum · time series · days (entry at open or T+10, exit 1-5 sessions)
- **Instruments and universe:** single stocks (acquirers), L1000.
- **Inputs and timing:** our company is the acquirer in a `merger_communication` (Rule 425), `merger_registration`, or an 8-K 1.01 plus an `m&a` Story, at T; stock or mixed consideration from `merger_terms` (to 2021) or an LLM read of the Story or 8-K text; deal value ÷ acquirer market cap.
- **Rule:** if the deal is at least part stock, deal value ≥ 10% of the acquirer's cap and the acquirer's first reaction is negative (AR to T+10, or the gap), short by E2 (or MOO); cover MOC 5 sessions later. Sector hedge.
- **Variants:** cash deals as the control (no arbitrage shorting); cover MOC / 3 / 10 sessions; positive first reactions as a long. Expect stock deals with a negative first reaction strongest.
- **Costs:** a few a week; needs 10 bp.
- **Predictions:** −30 to −100 bp over 5 sessions; doubt it if cash and stock deals behave alike.
- **Closest known effect:** merger-arbitrage price pressure.
- **Priority:** B — the terms table is thin; the LLM read extends it.

#### EV39 · `guidance_news_midquarter` — guidance changes outside the earnings release
- **Thesis:** A mid-quarter guidance change is unscheduled, so fewer investors are prepared than on an earnings date, and the reaction is slower. Cuts in particular are followed by analyst revisions for days.
- **Origin:** adapted from the pre-announcement literature (Skinner 1994; Soffer, Thiagarajan and Walther 2000, from memory).
- **Type · shape · horizon:** momentum · time series · days (entry intraday or open, exit 1-3 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** Story in `guidance` at T with no 8-K item 2.02 for the firm's regular quarterly release within ±1 session; LLM (or the first reaction) gives the direction: raised, lowered, reaffirmed, withdrawn.
- **Rule:** raised: long; lowered or withdrawn: short; reaffirmed: no trade. Enter E2 at T+5 (MOO if overnight). Require the first reaction to agree in sign. Exit MOC of the next session. Sector hedge.
- **Variants:** exits same MOC / next MOC / 3 sessions; lowered only; guidance given at a conference (item 7.01 the same day). Expect lowered guidance to 3 sessions strongest.
- **Costs:** 1-4 a day; needs 10 bp.
- **Predictions:** lowered: −40 to −120 bp over 2 sessions after entry; raised: +15 to +40 bp; doubt it if the reaction is complete within the entry window.
- **Closest known effect:** pre-announcement drift.
- **Priority:** A — unscheduled, material, directional by construction.

#### EV40 · `contract_award_small_cap` — contracts that are large for the winner
- **Thesis:** A contract worth a large share of a small firm's revenue is material but announced without fanfare (government awards are posted in batches late in the day). The price adjusts over a day or more.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · days (entry intraday or next open, exit 1-3 sessions)
- **Instruments and universe:** single stocks, ranks 300-2,000.
- **Inputs and timing:** Story in `contracts` at T; contract value by regex or LLM; trailing-twelve-month revenue from fundamentals as known.
- **Rule:** size = value ÷ TTM revenue. If size ≥ 5%, long by E2 at T+5 (MOO if after the close); exit MOC of the next session. Sector hedge.
- **Variants:** size 5% / 10% / 25%; the award is new against an option exercise or modification (LLM); exits MOC / next MOC / 5 sessions. Expect new awards above 10% of revenue strongest.
- **Costs:** 1-3 a day; needs 20 bp.
- **Predictions:** +30 to +100 bp; doubt it if the size ratio does not order the returns.
- **Closest known effect:** none specific; under-reaction to quantitative news that needs scaling.
- **Priority:** B — scaling by revenue is what a headline reader skips.

#### EV41 · `short_seller_report` — activist short reports
- **Thesis:** A public short report drops the target sharply; holders cannot verify the claims quickly, so selling continues for days, while companies that rebut convincingly bounce.
- **Origin:** adapted from Ljungqvist and Qian (2016, from memory).
- **Type · shape · horizon:** momentum · time series · days (entry intraday, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks; borrow cost matters.
- **Inputs and timing:** Story in `short sellers` at T; LLM asks whether a new report or position is being disclosed (against commentary on short interest); minute bars.
- **Rule:** if "new report" and AR(T−1, T+15) ≤ −4%, short by E2; cover MOC 3 sessions later. Sector hedge. If the firm issues a rebuttal Story or 8-K, reassess: cover (variant: flip long if the price recovers half the drop within the day).
- **Variants:** cover MOC / 3 / 10 sessions; first report by that author on the name only; names with short interest already high (squeeze risk: exclude or flip). Expect first reports in names with low prior short interest strongest.
- **Costs:** a few a month in our universe before 2021, more in 2022-2023; needs 30 bp.
- **Predictions:** −100 to −300 bp over 3 sessions; doubt it if most targets recover by the next close.
- **Closest known effect:** short-campaign returns.
- **Priority:** B — large effect per event, few events.

#### EV42 · `management_departure_news` — sudden executive departures
- **Thesis:** An abrupt CEO or CFO exit (effective at once, no successor) signals trouble that has not surfaced yet. The first drop is followed by more as investors wait for the other shoe.
- **Origin:** new as an intraday rule; turnover literature (Weisbach 1988 and later, from memory).
- **Type · shape · horizon:** event · time series · days (entry intraday or open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** Story in `management` or an 8-K item 5.02 at T (see EV83 for the filing version); LLM classifies: role, planned retirement or abrupt, successor named, stated reason.
- **Rule:** abrupt CEO or CFO exit without a successor: short by E2 at T+5 (MOO if overnight) when the first reaction is negative; cover MOC 3 sessions later. Sector hedge. Activist-driven ousters at under-performers (price down ≥ 30% in a year) are the opposite case: long.
- **Variants:** CFO only (the accounting signal); cover MOC / 3 / 10 sessions; without LLM: 5.02 filed alone, intraday, with a negative first 5 minutes. Expect abrupt CFO exits strongest.
- **Costs:** 1-2 a day; needs 15 bp.
- **Predictions:** −50 to −150 bp over 3 sessions; doubt it if the classification does not separate the groups.
- **Closest known effect:** forced-turnover announcement returns.
- **Priority:** B — needs the LLM class to separate routine from abrupt.

#### EV43 · `tv_mention_fade` — television picks
- **Thesis:** A recommendation on a popular TV show sends viewers to buy overnight and at the open; the opening price overshoots and reverses.
- **Origin:** Engelberg, Sosyura and Tookes (2012, Market madness? The case of Mad Money, from memory); Busse and Green (2002, from memory).
- **Type · shape · horizon:** reversal · time series · days (next open to close, up to 5 sessions)
- **Instruments and universe:** single stocks, all ranks; 2012-2018 only (channels `jim cramer`, `fast money`, `cnbc` end in 2018).
- **Inputs and timing:** articles in those channels at T (recaps published in the evening or early morning); single-ticker or ≤ 5 tickers; LLM or keywords give buy or sell.
- **Rule:** for positive mentions published between 16:00 and 09:00 with a positive gap of ≥ 0.5%, short MOO, cover MOC. Sector hedge.
- **Variants:** cover 10:30 / MOC / 5 sessions; small names only; intraday mentions (`cnbc` channel during the session): fade after 15 minutes. Expect small names, cover at MOC, strongest.
- **Costs:** 2-5 a day in those years; auctions: needs 5 bp.
- **Predictions:** +15 to +40 bp open to close; doubt it if the gap is absent (no viewers left by the mid-2010s).
- **Closest known effect:** the Mad Money effect. New: nothing but the auction timing; a short-history thesis.
- **Priority:** C — the data ends in 2018.

#### EV44 · `premarket_movers_list_fade` — names on the pre-market gainers list
- **Thesis:** Pre-market movers lists are read by retail traders minutes before the open. Listed gainers attract market-on-open buying that pushes the opening print above fair value; the price falls back in the first hours.
- **Origin:** adapted from Barber and Odean (2008) and Berkman et al. (2012), from memory; the list trigger is new.
- **Type · shape · horizon:** reversal · cross-sectional · intraday (open to 11:00 or close)
- **Instruments and universe:** universe names tagged in list articles (`pre-market outlook`, `movers` with T in 04:00-09:25); sector-hedged short basket of gainers, long basket of losers.
- **Inputs and timing:** list articles before 09:25 (latest-version tickers: a caveat, since lists are sometimes updated; measure with `last_updated`); pre-market return to 09:25 to sign each name (gainer or loser), since the list itself does not say.
- **Rule:** at 09:25 names on a list with a pre-market return ≥ +3% are gainers, ≤ −3% losers. Short gainers and buy losers MOO; exit 11:00 by E2 (main) or MOC. Equal weight; sector hedge. Names with their own substantive event (earnings, 8-K, first Story) are tested separately from names listed with no event.
- **Variants:** exit 10:00 / 11:00 / MOC; gainers only; no-event names only (pure attention). Expect no-event gainers strongest.
- **Costs:** 5-20 names a day; MOO in and one crossing out: about 5 bp in L1000, more below; needs 12 bp.
- **Predictions:** +15 to +40 bp for no-event gainers; near zero for losers; doubt it if event gainers also fade strongly (that would contradict EV12 and EV54).
- **Closest known effect:** attention-driven opening overpricing. New: the list as the attention shock.
- **Priority:** A — daily, well-defined attention shock with a cheap entry.

#### EV45 · `intraday_movers_list_attention` — mid-session movers lists
- **Thesis:** A mid-day list of the session's biggest movers redirects attention to names that have already moved. Late arrivals extend the move briefly, then it reverses into the afternoon.
- **Origin:** new.
- **Type · shape · horizon:** reversal · cross-sectional · intraday (list time + 20 min to close)
- **Instruments and universe:** universe names on list articles (`movers`, `intraday update`, `movers & shakers`) with T in 10:00-14:30 and `n_tickers` ≥ 5.
- **Inputs and timing:** the list at T; each name's return from the open to T; whether the name has its own event.
- **Rule:** at T+20, for listed names with no event of their own and |open-to-T return| ≥ 4%: enter E2 against the open-to-T move if AR(T, T+20) continued it (the chase), else no trade. Exit MOC. Sector hedge.
- **Variants:** enter at T+5 with the move and exit at T+20 (the chase itself, a momentum scalp); exit T+90 / MOC; gainers only. Expect the gainers' fade to MOC strongest.
- **Costs:** 5-15 names a day; needs 12-15 bp (many are small).
- **Predictions:** +10 to +30 bp; doubt it if listed and unlisted names with the same return behave alike (the placebo: similar movers the list left out).
- **Closest known effect:** attention-grabbing stocks. New: the list publication time as an instrument for attention.
- **Priority:** B — the listed-against-unlisted comparison is a clean test of attention.

#### EV46 · `after_hours_movers_next_open` — names on the after-hours movers list
- **Thesis:** After-hours lists advertise moves made on thin volume. Listed names with no substantive news mean-revert by the next open; names with real news gap further.
- **Origin:** new.
- **Type · shape · horizon:** reversal · cross-sectional · overnight (after-hours to next open or 10:30)
- **Instruments and universe:** universe names on `after-hours center` articles (T in 16:00-20:00).
- **Inputs and timing:** after-hours return at 20:00 (last after-hours bar against the official close); the name's own events after the close.
- **Rule:** no-event names with |after-hours return| ≥ 2%: if the opening gap still has the after-hours sign and is ≥ 1%, fade it MOO (using the 09:25 pre-market price as the gap estimate), exit 10:30. Event names: follow EV11.
- **Variants:** enter in the after-hours session with limit orders at the last price (fill if a later after-hours trade prints through), exit next MOO; exit 10:30 / MOC. Expect the after-hours limit entry best gross, least certain to fill.
- **Costs:** 3-10 names a day; needs 10 bp.
- **Predictions:** +10 to +30 bp; doubt it if no-event after-hours moves persist (then they reflect news we do not see, e.g. a wire release the newsroom covered late).
- **Closest known effect:** after-hours price discovery. New: the list and the event split.
- **Priority:** C — "no event" is least reliable after hours.

#### EV47 · `editorial_ideas_pop_fade` — published trade ideas
- **Thesis:** "Idea" articles (long ideas, short ideas, trading ideas, technicals) contain no new facts but move small names for minutes as readers act. The move reverses within the day.
- **Origin:** adapted from the stock-recommendation-column literature (Liang 1999 on the Dartboard column; Barber and Loeffler 1993, from memory).
- **Type · shape · horizon:** reversal · time series · intraday (15 min to close)
- **Instruments and universe:** single stocks, ranks 300-2,000.
- **Inputs and timing:** articles in `long ideas`, `short ideas`, `trading ideas`, `technicals` with `n_tickers` ≤ 2, T in session, no other event on the name that day.
- **Rule:** at T+15, if |z-move of AR(T−1, T+15)| ≥ 2, enter E2 against it. Exit MOC. Sector hedge.
- **Variants:** with the move from T+1 to T+15 (the pop) if we can be early: test from minute bars whether the pop is tradeable after a 1-minute delay; exits T+60 / MOC / next MOO. Expect the fade to MOC.
- **Costs:** 3-8 a day; needs 15 bp.
- **Predictions:** +10 to +25 bp; doubt it if there is no pop to fade.
- **Closest known effect:** column price pressure.
- **Priority:** C — small effect expected in a small-audience outlet.

#### EV48 · `unusual_options_articles` — reported option activity as a stand-in for option flow
- **Thesis:** We lack option data, but the newsroom reports unusual option trades (large call or put sweeps) with a timestamp. If informed traders use options first (Easley, O'Hara and Srinivas 1998; Pan and Poteshman 2006), the stock follows the reported direction over hours to days.
- **Origin:** new use of the data; the option-flow literature is from memory.
- **Type · shape · horizon:** flow · time series · days (entry intraday, exit 1-3 sessions)
- **Instruments and universe:** single stocks, L1000 (names with listed options and liquid stock).
- **Inputs and timing:** articles in channel `options` with `n_tickers` = 1 at T; a fixed regex or LLM extracts: calls or puts, bought or sold, expiry (weeks out), premium or size if stated.
- **Rule:** bullish (calls bought, puts sold): long; bearish: short. Enter E2 at T+2; exit MOC of the next session. SPY hedge. Skip names with earnings within 2 sessions (those trades are volatility bets).
- **Variants:** short-dated (≤ 2 weeks) only; several reports on one name in a day; fade variant (retail followers overshoot, reverse by the close); exits MOC / next MOC / 3 sessions. Expect several same-direction reports in one day strongest.
- **Costs:** 5-15 a day in years when the channel is active; needs 8 bp.
- **Predictions:** +10 to +30 bp to the next close; doubt it if the direction field has no sign value (then the reports are noise).
- **Closest known effect:** option volume predicting stock returns. New: a news-derived proxy with a public timestamp.
- **Priority:** B — an inventive patch for a data gap; channel coverage by year must be checked.

#### EV49 · `social_media_attention` — retail crowd stories
- **Thesis:** Stories about a stock trending on social platforms mark a retail attention peak. In heavily shorted names the crowd can force a squeeze for days; elsewhere the spike fades by the close.
- **Origin:** new; consistent with the attention literature (Da, Engelberg and Gao 2011, from memory).
- **Type · shape · horizon:** reversal · time series · intraday (to the close; variant days)
- **Instruments and universe:** single stocks, all ranks; 2020-2023 only (channel `social media`, plus `penny stocks`, `small cap`).
- **Inputs and timing:** article at T; short interest ÷ float (from 2018, as known); sub-penny retail imbalance by 5-minute bucket (new feature).
- **Rule:** low short interest (< 10% of float): at T+15, if AR(T−1, T+15) ≥ +2%, short by E2, cover MOC. High short interest (≥ 20%): no short; variant long with the move to the next close. Sector hedge.
- **Variants:** require retail buy imbalance in the top decile as confirmation of a crowd; cover T+60 / MOC / next MOO. Expect low-short-interest fades to MOC strongest.
- **Costs:** 2-6 a day; needs 20 bp; squeeze risk capped by position size.
- **Predictions:** +20 to +50 bp for the fade; doubt it if 2021 alone drives the result.
- **Closest known effect:** retail attention reversal. Short history.
- **Priority:** C — short history, regime-dependent.

#### EV50 · `exclusives_scoop` — the newsroom's own scoops
- **Thesis:** For an exclusive, the article's timestamp is the first public time (no earlier wire). These are the cleanest "news at T" events we have, so the pure reaction-and-drift can be measured and traded without the late-timestamp problem.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · intraday (2 min to close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** articles in `exclusives` or `market-moving exclusives` (2014-2023) with `n_tickers` ≤ 2 at T; minute bars.
- **Rule:** at T+2, direction = sign of AR(T−1, T+2) if |z| ≥ 1.5; enter E2; exit T+30 (main) or MOC. SPY hedge.
- **Variants:** exits T+15 / T+30 / MOC; LLM direction instead of the tape; interviews (`interview`) excluded. Expect T+30 strongest (small audience, fast decay).
- **Costs:** about 1-3 a day; needs 10 bp.
- **Predictions:** +10 to +30 bp; also a calibration: the share of the T−30 to T+30 move that comes after T should be far higher here than for ordinary Stories; doubt the channel if it is not.
- **Closest known effect:** none.
- **Priority:** B — as much a measuring stick for news timing as a strategy.

#### EV51 · `filing_recap_second_kick` — the story about a filing that is already public
- **Thesis:** An insider purchase or a 13D is public on EDGAR at acceptance, but most investors learn of it when a story is written, hours or a day later. The price moves a second time at the story.
- **Origin:** adapted from Huberman and Regev (2001, Contagious speculation, from memory) and Li, Ramesh and Shen (2011, newswires and SEC reports, from memory).
- **Type · shape · horizon:** momentum · time series · intraday (5 min to close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** articles in `insider trades`, `hedge funds`, `sec` at T; a matching Form 4 (code P), 13D or stake filing for the same name accepted in the previous 3 sessions.
- **Rule:** at T+2, if a matching bullish filing exists (insider purchase, new 13D), long by E2; exit MOC. Bearish filings (large sales): short. SPY hedge. The reverse use: between the filing's acceptance and the story we are early (EV110, EV99).
- **Variants:** exits T+30 / MOC / next MOC; stories within 2 hours of the filing against the next day; fade variant from T+30. Expect long to MOC on next-day stories strongest.
- **Costs:** 2-5 a day; needs 10 bp.
- **Predictions:** +10 to +30 bp; doubt it if there is no reaction at the story (then the filing was fully priced, which is itself useful to know).
- **Closest known effect:** reaction to republished information.
- **Priority:** B — measures how much of a filing's content the market misses.

#### EV52 · `policy_news_sector` — policy and political news mapped to sectors
- **Thesis:** A policy headline (a tariff, a drug-pricing proposal, a defence budget, a bank rule) moves the obvious large names in seconds and the rest of the exposed group over the next hour.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (10 min to close)
- **Instruments and universe:** sector and industry ETFs first (XLV, XBI, IBB, XLI, XLF, KRE, XLE, SMH, XHB), then stock baskets by SIC.
- **Inputs and timing:** articles in `politics`, `government`, `regulations` at T; LLM assigns affected industries and a sign, with confidence; ETF minute bars.
- **Rule:** when the model gives an industry with confidence ≥ 2 of 3 and the mapped ETF's AR(T−1, T+10) agrees in sign with |z| ≥ 2, go with the ETF by E2 and, in the stock variant, with the half of its SIC-mapped members that have moved least. Exit MOC. SPY hedge.
- **Variants:** ETF only; laggard stocks only; exits T+60 / MOC / next MOO. Expect laggard stocks to T+60 strongest.
- **Costs:** under 1-2 a day; ETFs are nearly free to trade; needs 5 bp (ETF) or 10 bp (stocks).
- **Predictions:** +10 to +30 bp; doubt it if ETF moves on such news revert.
- **Closest known effect:** industry information diffusion (Hong, Torous and Valkanov 2007, monthly, from memory).
- **Priority:** C — LLM-heavy and few events, but large when it hits.

#### EV53 · `legal_news_llm` — litigation and investigations
- **Thesis:** The `legal` channel is mostly noise (law-firm solicitations) around a few material items: a government investigation, an adverse or favourable ruling, a settlement. The noise hides the material items, which are therefore priced slowly.
- **Origin:** new.
- **Type · shape · horizon:** event · time series · days (entry intraday, exit 1-3 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** articles in `legal` at T; LLM classes: solicitation (drop), new investigation or subpoena, ruling for or against, settlement with amount; amount ÷ market cap.
- **Rule:** new investigation or adverse ruling: short; favourable ruling or a settlement below 1% of market cap that ends a known overhang: long. Enter E2 at T+5 with first-reaction agreement; exit next MOC. Sector hedge.
- **Variants:** exits MOC / next MOC / 3 sessions; negative only; solicitation-count spikes as a conditioner (they follow big drops). Expect negative items strongest.
- **Costs:** 1-3 a day; needs 12 bp.
- **Predictions:** −30 to −80 bp over 2 sessions for new investigations; doubt it if the classifier's groups do not differ on first reaction.
- **Closest known effect:** litigation announcement returns.
- **Priority:** C — the channel is noisy; value depends on the classifier.

---

## C. Earnings

Timing used throughout: a release is **pre-open** if its public time (8-K item 2.02 `accepted` + 1 minute, or Benzinga's calendar time from 2015, whichever the earnings card's `known_best` logic trusts) is between the previous 16:00 and 09:25; **after-close** if between 16:00 and 20:00; **intraday** if 09:30-16:00. Surprise measures: `eps_sue` and `revenue_sue` (seasonal, from SEC first-reported numbers) are the main ones; the Benzinga consensus surprise is a variant and must pass decision 2's checks (records edited within 30 days; 2019-2023 alone). See the open question on whether the first-reported numbers are available at the minute of release.

#### EV54 · `earn_preopen_first30_continuation` — the first half hour sets the earnings day
- **Thesis:** After a pre-open release, the opening auction and first 30 minutes are when institutions that read the release and heard the call set their orders. They then work those orders all day, so the first half hour's direction continues to the close.
- **Origin:** adapted from Gao, Han, Li and Zhou (2018, market intraday momentum, from memory); applied to single names on their earnings day, which is new.
- **Type · shape · horizon:** momentum · time series · intraday (10:00 to close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** pre-open release; the opening print; bars 09:30-10:00; `ofi_tick_first30` (known at 10:00).
- **Rule:** at 10:00, r30 = AR(open, 10:00). If |r30| ≥ 1 own-σ for that window and sign(r30) = sign(`ofi_tick_first30`), enter E2 with r30; exit MOC. Sector hedge.
- **Variants:** r30 measured from the previous close (gap + first 30); no order-flow condition; exit 12:00 / 15:30 / MOC; entry 10:00 / 10:30. Expect open-based r30 with order-flow agreement, exit MOC, strongest.
- **Costs:** 20-80 a day in season; about 5-6 bp round trip (10:00 entry, MOC exit); needs 10 bp.
- **Predictions:** +15 to +40 bp; stronger when r30 opposes the gap (the market changed its mind after the call); doubt it if r30 reverses on average.
- **Closest known effect:** intraday momentum; post-earnings drift. New: the single-name, earnings-day version with flow confirmation.
- **Priority:** A — many events, clear mechanism, reasonable cost.

#### EV55 · `earn_gap_vs_surprise_disagreement` — the gap and the numbers disagree
- **Thesis:** When the stock gaps down on a clear beat (or up on a miss), either guidance overrode the numbers or the open overshot. Which one it is shows in the first minutes: if the gap holds through 10:00, guidance was the story and the move continues for days.
- **Origin:** new; related to Kinney, Burgstahler and Martin (2002, earnings surprise "materiality", from memory).
- **Type · shape · horizon:** momentum · time series · days (10:00 entry, exit close or 1-3 sessions)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** pre-open release; `eps_sue` and `revenue_sue` signs; gap; AR(open, 10:00).
- **Rule:** disagreement = sign(gap) ≠ sign(SUE composite) with |gap z| ≥ 1.5 and |SUE| in its top or bottom tercile. At 10:00: if AR(open, 10:00) has the gap's sign or is within ±0.25 σ, enter E2 with the gap; exit next MOC. If the first 30 minutes retraced more than half the gap, enter against the gap; exit MOC. Sector hedge.
- **Variants:** consensus surprise instead of SUE (decision 2 checks); exit MOC / next MOC / 3 sessions; MOO entry against the gap without waiting. Expect "gap holds, follow the gap" to 3 sessions strongest.
- **Costs:** 5-20 a day in season; needs 10 bp.
- **Predictions:** +30 to +80 bp over 2 sessions for held gaps; doubt it if held gaps revert.
- **Closest known effect:** drift conditional on the price reaction rather than the surprise (Brandt et al. 2008, earnings announcement return, from memory).
- **Priority:** A — the price tells us what the numbers cannot (guidance), and we wait for it.

#### EV56 · `earn_gap_underreaction_rank` — big surprise, small gap
- **Thesis:** Across the morning's reporters, the opening gap should line up with the surprise. Names whose gap is small for their surprise have not been fully priced by the thin pre-market; they catch up during the day.
- **Origin:** adapted from Bernard and Thomas (1989, from memory); the same-morning cross-section at the open is new.
- **Type · shape · horizon:** relative value · cross-sectional · intraday (open to close)
- **Instruments and universe:** long-short among the day's pre-open reporters (need ≥ 10 names: earnings season), all ranks, sector hedge.
- **Inputs and timing:** `eps_sue`, `revenue_sue` ranks; opening gap (auction print, or the 09:25 pre-market price for a MOO decision).
- **Rule:** each morning regress gap rank on surprise rank across that day's reporters (or use a pooled slope from prior quarters). Residual = gap minus fitted. Long the most negative residual third, short the most positive; enter at 09:35 by E2 (variant MOO); exit MOC. Equal weight.
- **Variants:** revenue surprise only; add the pre-market volume participation of EV12 (low participation → larger catch-up); exit 11:00 / MOC / next MOC. Expect low-participation names strongest.
- **Costs:** 10-40 names a day in season; needs 10 bp.
- **Predictions:** +10 to +30 bp per name; doubt it if residuals predict nothing or the reverse (then the gap knows more than the surprise: EV55's world).
- **Closest known effect:** post-earnings drift. New: residual of gap on surprise, traded the same day.
- **Priority:** B — competes with EV55; the two together say whether gap or surprise is the better guide.

#### EV57 · `earn_opening_range_breakout` — earnings-day range break
- **Thesis:** On an earnings day opinion is split until one side is exhausted. The break of the first 30 minutes' range marks that point, and trend-following is better founded on a day with real information than on an ordinary day.
- **Origin:** adapted from opening-range breakout practice (Crabel 1990, from memory); conditioning on earnings is new.
- **Type · shape · horizon:** momentum · time series · intraday (break to close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** release after the previous close or pre-open; high and low of 09:30-10:00; minute bars after.
- **Rule:** from 10:00 to 14:00, the first 5-minute close above the 09:30-10:00 high (below the low) with 5-minute RVOL ≥ 1.5 triggers a long (short) by E2; stop at the range midpoint; exit MOC. One trade per name per day. Sector hedge.
- **Variants:** 15- / 30- / 60-minute ranges; no stop; breaks in the gap's direction only, or against it only. Expect breaks against the gap strongest (a full change of mind).
- **Costs:** 20-60 a day in season; needs 10 bp.
- **Predictions:** +10 to +30 bp; the same rule on non-earnings days should do worse (the control); doubt it if it does not.
- **Closest known effect:** opening-range breakout.
- **Priority:** B — a simple, testable interaction of a technical rule with an event.

#### EV58 · `earn_premarket_path` — where the stock opens relative to its pre-market trading
- **Thesis:** The pre-market after a release is a long price-discovery session with the conference call in the middle. An open far from the pre-market VWAP, in the direction away from the first reaction, says the call changed minds late; that late information keeps being priced after the open.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · intraday (open to 11:00 or close)
- **Instruments and universe:** single stocks, L1000 (enough pre-market trades).
- **Inputs and timing:** pre-open release at T; pre-market bars from T to 09:25: first-30-minute reaction r_first, volume-weighted average price P_vw, last price P_925.
- **Rule:** late move = P_925 ÷ P_vw − 1. If |late move| ≥ 1% and its sign opposes r_first (a reversal during the pre-market), enter MOO with the late move; exit 11:00 by E2. If the late move extends r_first, no trade (variant: fade the extension). Sector hedge.
- **Variants:** exit 10:00 / 11:00 / MOC; require ≥ $1M of pre-market volume; the last 30 minutes before the open instead of the VWAP comparison. Expect the reversal case to 11:00 strongest.
- **Costs:** 5-20 a day in season; MOO in, one crossing out: about 5 bp; needs 10 bp.
- **Predictions:** +15 to +40 bp; doubt it if late pre-market moves revert after the open (thin-market noise).
- **Closest known effect:** after-hours and pre-market price discovery (Barclay and Hendershott 2003; Jiang, Likitapiwat and McInish 2012, from memory).
- **Priority:** B — uses the pre-market bars, which few studies have at this breadth.

#### EV59 · `earn_afterhours_path_next_day` — the after-hours path and the next session
- **Thesis:** After an after-close release, the headline reaction (first 30 minutes) and the conference-call reaction (roughly 17:00-18:30) can differ. The call carries guidance and tone, read by fewer, better-informed traders; its direction is the better predictor of the next day.
- **Origin:** new; conference-call literature (Matsumoto, Pronk and Roelofsen 2011, from memory).
- **Type · shape · horizon:** momentum · time series · intraday (next open to close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** after-close release at T (16:00-16:30); after-hours bars: r_head = official close to T+30; r_call = T+30 to the last after-hours trade (≥ 30 trades in that span); next open.
- **Rule:** if sign(r_call) ≠ sign(r_head) and |r_call| ≥ 1.5%, enter MOO with r_call; exit MOC. If the signs agree, enter MOO with them only when the opening gap is smaller than the after-hours move (the open gave some back for no reason); exit MOC. Sector hedge.
- **Variants:** exit 10:30 / MOC / next MOC; call window fixed at 17:00-18:30; require after-hours volume ≥ 2% of median daily volume. Expect the disagreement case strongest.
- **Costs:** 20-60 a day in season; auctions both sides: 2-3 bp; needs 6 bp.
- **Predictions:** +15 to +40 bp for the disagreement case; doubt it if r_head predicts better than r_call.
- **Closest known effect:** post-earnings drift from the next open. New: decomposing the after-hours reaction.
- **Priority:** A — auction execution and an under-used data segment.

#### EV60 · `earn_afterhours_thin_extreme_fade` — extreme after-hours prints on little volume
- **Thesis:** In the first minutes after a release, after-hours liquidity is so thin that prices overshoot the level where real size will trade. Extreme early prints on small volume are partly reversed by the next open.
- **Origin:** new.
- **Type · shape · horizon:** liquidity provision · time series · overnight (after-hours to next open)
- **Instruments and universe:** single stocks, all ranks with after-hours bars.
- **Inputs and timing:** after-close release at T; after-hours minute bars; extreme = the after-hours high or low within T to T+10.
- **Rule:** place a limit order to buy (sell) at a price 2 daily-σ below (above) the first post-release 1-minute VWAP, valid T+1 to T+15; filled if a later bar's low (high) trades through the limit by one tick. Exit next MOO. Size small ($5-10k per name) because after-hours depth is thin. No hedge overnight (variant: SPY).
- **Variants:** limit distance 1.5 / 2 / 3 σ; exit at T+60 after-hours by limit at the T+30 VWAP, or next MOO; only names with ≥ 50 after-hours trades by T+15. Expect 3σ limits with MOO exit best per fill, rarest.
- **Costs:** 5-20 fills a day in season; no spread paid on entry, 1 bp on exit; adverse selection is the cost (fills come when news is truly extreme); needs positive mean after it.
- **Predictions:** +30 to +100 bp per fill; doubt it if filled trades continue against us on average.
- **Closest known effect:** liquidity provision after shocks (Nagel 2012, from memory). New: the after-hours earnings window.
- **Priority:** C — fill assumptions in after-hours data are hard to trust.

#### EV61 · `earn_day1_close_to_day2` — the first days of post-earnings drift, entered at the close
- **Thesis:** Post-earnings drift is strongest in its first days, and the earnings-day close is the cheapest and most liquid point to join it. A reaction that held or grew through the day is more likely to continue than one that faded.
- **Origin:** Bernard and Thomas (1989) and Brandt, Kishore, Santa-Clara and Venkatachalam (2008), from memory; intraday shape as the filter is new.
- **Type · shape · horizon:** momentum · cross-sectional · days (MOC day 1, exit 1-5 sessions)
- **Instruments and universe:** long-short among the day's reporters (pre-open today, or after-close yesterday), L1000, sector-neutral.
- **Inputs and timing:** at 15:30: reaction R = AR(previous close, 15:30); intraday shape S = AR(open, 15:30) ÷ |gap| (positive if the day extended the gap).
- **Rule:** at 15:30 rank reporters by R; long the top third, short the bottom third, only names with S ≥ 0 (the day confirmed the gap). Enter MOC; exit MOC 2 sessions later. Equal weight, sector-neutral.
- **Variants:** exits next MOO / next MOC / 2 / 5 sessions; no shape filter; fade variant for S very negative (gap fully reversed by 15:30). Expect confirmed-gap names to 2-5 sessions strongest.
- **Costs:** 20-80 names a day in season; auctions: 2-3 bp; needs 5 bp.
- **Predictions:** +15 to +40 bp over 2 sessions; stronger in smaller names and for negative reactions; doubt it if S adds nothing to R.
- **Closest known effect:** drift sorted on the announcement return. New: the confirmation filter and the 15:30 decision.
- **Priority:** A — the best-documented anomaly in the lens, executed at auctions.

#### EV62 · `earn_intraday_release` — the rare release during the session
- **Thesis:** A release during trading hours gives no pre-market or after-hours session for price discovery; continuous trading must absorb it at once, with algorithms reacting to the headline numbers and humans to the text. The second wave continues the first.
- **Origin:** new; related to Patell and Wolfson (1984, intraday speed of adjustment, from memory).
- **Type · shape · horizon:** momentum · time series · intraday (5 min to close)
- **Instruments and universe:** single stocks, all ranks; about 7.5% of item 2.02 8-Ks are accepted in session (about 800 a year), fewer for members.
- **Inputs and timing:** T = the earliest of: an `earnings`-channel Story on the name in session, and the item 2.02 `accepted` + 1 minute; minute bars. (The press release usually precedes the 8-K by minutes, so the Story or a volume burst may come first.)
- **Rule:** burst time B = first minute from T−30 on with 1-minute RVOL ≥ 10 and |1-minute return| ≥ 3 own-σ (the market's own timestamp). At max(B, T) + 5, direction = sign of AR(B−1, B+5); enter E2 if |z| ≥ 2; exit MOC. Sector hedge.
- **Variants:** exit B+30 / B+60 / MOC / next MOC; fade variant when the 8-K arrives more than 30 minutes after the burst (late paperwork, no news); banks reporting mid-morning as a subset. Expect MOC exit strongest.
- **Costs:** 1-5 a day in season; needs 12 bp.
- **Predictions:** +20 to +50 bp; doubt it if the move is complete within 5 minutes of the burst.
- **Closest known effect:** intraday adjustment to earnings. New: self-timed by the volume burst.
- **Priority:** B — few events, clean setting.

#### EV63 · `earn_preannouncement_8k` — results disclosed early
- **Thesis:** An item 2.02 8-K well before the firm's usual release date is a pre-announcement. Firms pre-announce mostly bad news; the surprise is in the timing itself, and analysts cut estimates over the following days.
- **Origin:** adapted from Skinner (1994) and Kasznik and Lev (1995), from memory.
- **Type · shape · horizon:** momentum · time series · days (entry intraday or open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** item 2.02 8-K at T; the firm's expected release date = same quarter last year + 364 days (past releases only); early if T is ≥ 10 sessions before it and ≥ 20 sessions after the previous release.
- **Rule:** at T+10 (or 09:45 for overnight filings), direction = sign of AR since T−1 (or the gap); require |z| ≥ 1.5; enter E2; exit MOC 3 sessions later. Sector hedge.
- **Variants:** negative only; exits MOC / 3 / 5 sessions; require an accompanying `guidance` Story; test the "second 2.02 in a quarter" definition from the earnings card. Expect negative, 3-5 sessions, strongest.
- **Costs:** about 1 a day; needs 10 bp.
- **Predictions:** −40 to −120 bp over 3 sessions after entry for negatives; doubt it if early 8-Ks are mostly routine (investor days), which the first-reaction filter should screen.
- **Closest known effect:** pre-announcement returns.
- **Priority:** B — overlaps EV39 but is defined from filings alone.

#### EV64 · `earn_peer_transfer_open` — early reporters move peers that have not reported
- **Thesis:** A reporter's surprise is information about its industry. Peers that report later should move at the same time, but their reaction is partial at the open and continues through the day as analysts connect the two.
- **Origin:** Foster (1981) and Ramnath (2002), from memory; intraday timing is new.
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (open or 10:00 to close)
- **Instruments and universe:** baskets of non-reporting peers (same 4-digit SIC or top-5 by 10-K text similarity or competitor graph), L1000, hedged with the sector ETF.
- **Inputs and timing:** reporter's reaction by 10:00: AR(previous close, 10:00), |z| ≥ 3; peers with no release in the last 20 sessions and none expected in the next 2 (expected dates built from past releases only).
- **Rule:** at 10:00, for each strong reporter, peer signal = reporter's z × link weight, summed over reporters. Peers whose own AR(previous close, 10:00) is less than a third of the signal-implied move (pooled slope from prior quarters) are entered with the signal by E2; exit MOC. Sector hedge.
- **Variants:** enter MOO using the reporter's pre-market move; exit MOC / next MOC / until the peer's own release; reporter larger than peer only. Expect large reporter → smaller peer, exit next MOC, strongest.
- **Costs:** 20-60 names a day in season; needs 8 bp.
- **Predictions:** +8 to +25 bp per peer; doubt it if peers have fully moved by the open.
- **Closest known effect:** intra-industry information transfer. New: within-day lag and the laggard filter.
- **Priority:** A — broad, repeatable every season, and the leadlag lens will not time it to releases.

#### EV65 · `earn_peer_reversal_at_own_release` — peers over-react to others' earnings and correct at their own
- **Thesis:** Investors over-read early reporters' news for later reporters. The late reporter's price move during peers' announcements is partly reversed when it reports itself.
- **Origin:** Thomas and Zhang (2008, Overreaction to intra-industry information transfers?, from memory).
- **Type · shape · horizon:** reversal · time series · overnight (MOC before own release to next open or close)
- **Instruments and universe:** single stocks, L1000, late reporters in an industry.
- **Inputs and timing:** peer-driven move PM = the stock's cumulative AR over the sessions on which its top-5 peers reported this season (daily data, known the day before); the stock's own expected release (see EV76 for building a point-in-time schedule).
- **Rule:** on the session before the stock's own release (after-close reporters: the release day itself), at 15:30 rank scheduled reporters by PM; short the top quintile and buy the bottom quintile MOC; exit at the next MOC (after the reaction). Sector hedge, small size (earnings gap risk, many names).
- **Variants:** exit next MOO; PM measured only on peers' release days against the whole season; expected dates from last year + 364 days against the news-derived schedule. Expect the news-derived schedule and exit at next MOC strongest.
- **Costs:** 10-40 names a day in season; auctions: 2-3 bp; needs 10 bp given the variance.
- **Predictions:** +20 to +50 bp per name; doubt it if PM predicts the own-release reaction with a positive sign (then transfer is under-, not over-reaction, and EV77 is the trade).
- **Closest known effect:** Thomas and Zhang. New: only the schedule construction and the auction timing.
- **Priority:** B — depends on knowing the release date in advance, which our data makes hard.

#### EV66 · `earn_supply_chain_transfer` — a customer's or supplier's earnings day
- **Thesis:** A customer's surprise is news about its suppliers' demand, yet supplier prices respond with a lag because the link is not obvious to most holders.
- **Origin:** Cohen and Frazzini (2008, Economic links and predictable returns, from memory); intraday version is new.
- **Type · shape · horizon:** lead-lag · cross-sectional · days (10:00 entry, exit close to 3 sessions)
- **Instruments and universe:** suppliers (and customers) of the day's reporters from the filing-based supply-chain and major-customer graphs; all ranks; sector hedge.
- **Inputs and timing:** reporter's reaction at 10:00 (as EV64); links known the month before, weight = the customer's share of the supplier's sales where stated.
- **Rule:** at 10:00, for reporters with |z| ≥ 2: linked names with a sales share ≥ 10% (or top-3 link rank) that have moved less than a third of reporter's z × share are entered with the reporter's sign by E2; exit next MOC. Sector hedge.
- **Variants:** customer → supplier only; supplier → customer; exit MOC / next MOC / 3 sessions; links from news co-mentions instead. Expect customer → supplier, 3 sessions, strongest.
- **Costs:** 5-20 names a day in season; needs 10 bp.
- **Predictions:** +15 to +40 bp over 2 sessions; doubt it if the lag is gone within the first half hour.
- **Closest known effect:** customer momentum (monthly). New: event-timed and intraday.
- **Priority:** B — good story; link coverage decides the count.

#### EV67 · `earn_bellwether_sector_etf` — a bellwether's report and its sector ETF
- **Thesis:** When a top-weight name in a sector reports, the sector ETF moves mechanically by the name's weight, but the read-through to the other members is priced more slowly. The ETF excluding the reporter continues in the reporter's direction.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · time series · intraday (open or 10:00 to close)
- **Instruments and universe:** the 16 sector and industry ETFs with intraday data, against SPY; reporters = the 5 largest universe members mapped to each ETF by market cap (no holdings data: mapping by SIC and return correlation).
- **Inputs and timing:** bellwether's reaction z at 10:00 (pre-open or prior after-close release); ETF AR(previous close, 10:00).
- **Rule:** at 10:00, if a bellwether's |z| ≥ 3, expected direct effect on the ETF = weight proxy × move. If the ETF's excess over SPY is no more than the direct effect (no read-through priced), enter the ETF against SPY in the reporter's direction by E2; exit MOC.
- **Variants:** trade the basket of other members instead of the ETF; exit MOC / next MOC; SMH, KRE, XBI, XRT, XHB (concentrated industries) only. Expect industry ETFs strongest.
- **Costs:** 1-3 a day in season; ETF spreads under 1 bp: needs 3-4 bp.
- **Predictions:** +5 to +15 bp; doubt it if the ETF has already over-shot the direct effect by 10:00 in most cases.
- **Closest known effect:** information transfer. New: the ETF as the cheap vehicle.
- **Priority:** B — tiny costs make even a small edge worth having.

#### EV68 · `earn_busy_day_inattention` — releases on crowded days
- **Thesis:** On mornings with a hundred releases, analysts and investors cannot read them all. The reaction to each is more muted and the drift afterwards larger, especially for smaller names competing with large ones.
- **Origin:** Hirshleifer, Lim and Teoh (2009, Driven to distraction, from memory).
- **Type · shape · horizon:** momentum · cross-sectional · days (10:00 or MOC entry, exit 1-5 sessions)
- **Instruments and universe:** the day's reporters, all ranks; long-short by reaction, sector-neutral.
- **Inputs and timing:** N = the number of universe releases public between the previous 16:00 and 09:25 (known at the open); each name's reaction at 10:00.
- **Rule:** on days with N in the top quartile of the trailing year, at 10:00 rank reporters outside the day's 20 largest by AR(previous close, 10:00); long the top third, short the bottom third by E2; exit next MOC. On quiet days (bottom quartile N) run the same rule as the control.
- **Variants:** entry MOC instead of 10:00; exits MOC / next MOC / 5 sessions; competing-news measure = sum of market caps reporting. Expect entry at 10:00 with exit after 5 sessions strongest.
- **Costs:** 30-80 names on busy days; needs 8 bp.
- **Predictions:** drift on busy days 1.5-2 times that on quiet days; doubt it if the ratio is one.
- **Closest known effect:** distraction effect (daily). New: within-day entry.
- **Priority:** B — also a conditioner for every earnings thesis.

#### EV69 · `earn_friday_inattention` — Friday and pre-holiday releases
- **Thesis:** Releases on Fridays (and before holidays, and after the close on Fridays above all) meet less attention; the reaction is delayed to the next week.
- **Origin:** DellaVigna and Pollet (2009, from memory); disputed by Michaely, Rubin and Vedrashko (2016, from memory), who attribute it to which firms report on Fridays.
- **Type · shape · horizon:** momentum · time series · days (Friday MOC or Monday MOO entry, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** release pre-open Friday (reaction at 15:30) or after Friday's close (Monday's gap).
- **Rule:** Friday pre-open reporters: at 15:30 enter MOC with AR(previous close, 15:30) if |z| ≥ 1.5; exit Tuesday MOC. Friday after-close reporters: enter Monday MOO with the gap; exit Monday MOC. Sector hedge. Control: the same rule Tuesday-Thursday.
- **Variants:** within-firm control (firms that sometimes report on Friday) to answer the selection critique; pre-holiday sessions; negative news only. Expect Friday after-close negatives strongest.
- **Costs:** 5-20 a week in season; auctions: needs 5 bp.
- **Predictions:** +10 to +30 bp over the control; doubt it if the within-firm version shows nothing.
- **Closest known effect:** the Friday effect.
- **Priority:** C — the literature is split; cheap to test.

#### EV70 · `earn_unusual_release_time` — a firm changes when it reports
- **Thesis:** Firms keep a habitual release slot. A switch (from pre-open to after-close, to a Friday, or to a later date than usual) more often accompanies bad news, and a release at an unaccustomed time catches fewer watchers.
- **Origin:** deHaan, Shevlin and Thornock (2015) and Johnson and So (2018, Time will tell), from memory.
- **Type · shape · horizon:** event · time series · days (entry at first tradeable point, exit 1-3 sessions)
- **Instruments and universe:** single stocks, all ranks; from 2015 (reliable times) with ≥ 6 past releases.
- **Inputs and timing:** the firm's modal slot (pre-open or after-close) and usual day lag from its past releases; the current release's slot and date, known at T.
- **Rule:** if the slot differs from a ≥ 80% habit, or the date is ≥ 5 sessions later than last year's + 364 days: at the first 10:00 after T, enter E2 with the reaction if it is negative (z ≤ −1); exit next MOC. Positive reactions: no trade (variant: half size). Sector hedge. Lateness alone is tradeable before the release: once the expected date has passed by 5 sessions with no release, short at MOC and hold to the release (variant, B-).
- **Variants:** slot switch only; date delay only; the pre-release "lateness" short; exits MOC / next MOC / 3 sessions. Expect the delay-plus-negative-reaction combination strongest.
- **Costs:** 1-5 a day in season; needs 10 bp.
- **Predictions:** −20 to −60 bp over 2 sessions; doubt it if switches are mostly scheduling noise (the reaction filter then finds nothing extra against ordinary negative reactions).
- **Closest known effect:** strategic timing of earnings news. New: the reaction-conditioned intraday entry.
- **Priority:** B — a documented signal, sharpened by waiting for the price.

#### EV71 · `earn_beat_but_down_cross_check` — consensus beat, revenue miss, and other mixed signals
- **Thesis:** Headline readers trade the EPS beat; the revenue line and guidance drive the lasting move. When EPS and revenue surprises disagree, the first print follows EPS and the day follows revenue.
- **Origin:** adapted from Jegadeesh and Livnat (2006, Revenue surprises and stock returns, from memory) and Ertimur, Livnat and Martikainen (2003, from memory).
- **Type · shape · horizon:** relative value · cross-sectional · intraday (open or 10:00 to close, next close)
- **Instruments and universe:** the day's reporters with both surprises available, L1000.
- **Inputs and timing:** `eps_sue`, `revenue_sue` (and consensus versions under decision 2); the gap.
- **Rule:** mixed = EPS surprise in the top tercile and revenue surprise in the bottom tercile, or the reverse. At 09:35 by E2, trade in the direction of the revenue surprise when the gap followed EPS (sign(gap) = sign(EPS surprise)); exit MOC. Sector hedge.
- **Variants:** entry MOO / 09:35 / 10:00; exit MOC / next MOC; agreeing surprises (both top or both bottom) as the pure-drift comparison. Expect 10:00 entry, next-MOC exit, strongest.
- **Costs:** 5-20 a day in season; needs 10 bp.
- **Predictions:** +15 to +40 bp; doubt it if the gap already follows revenue in most mixed cases.
- **Closest known effect:** revenue-surprise drift. New: the intraday handover from EPS to revenue.
- **Priority:** B — concrete and cheap; depends on surprise data quality in the first minutes.

#### EV72 · `earn_retail_flow_first30` — who is buying the earnings gap
- **Thesis:** After an earnings gap, retail traders tend to trade against it (buying dips, selling pops) while institutions trade with it. A gap that retail fades heavily in the first half hour has more drift left; a gap retail chases is closer to done.
- **Origin:** adapted from Kaniel, Liu, Saar and Titman (2012) and Hirshleifer, Myers, Myers and Teoh (2008, do individual investors cause post-earnings drift?), from memory.
- **Type · shape · horizon:** flow · cross-sectional · days (10:00 entry, exit close or 1-3 sessions)
- **Instruments and universe:** the day's reporters, L1000.
- **Inputs and timing:** sub-penny retail buy and sell volume 09:30-10:00 (a new same-day cut of the existing retail feature, analogous to `ofi_tick_first30`), known at 10:00; the gap.
- **Rule:** contrarian intensity = −sign(gap) × retail imbalance over 09:30-10:00. At 10:00, among reporters with |gap z| ≥ 1.5, enter with the gap the top half by contrarian intensity (E2); exit next MOC. The bottom half (retail chasing) is the comparison; variant fades it.
- **Variants:** exits MOC / next MOC / 3 sessions; retail share of volume as an extra filter; negative gaps only (dip-buying is the stronger habit). Expect negative gaps with heavy retail buying strongest.
- **Costs:** 10-40 a day in season; needs 10 bp.
- **Predictions:** +15 to +40 bp difference between halves over 2 sessions; doubt it if retail flow has the same sign as later returns.
- **Closest known effect:** retail trading and drift. New: measured in the first 30 minutes and acted on at 10:00.
- **Priority:** B — needs one new same-day retail field.

#### EV73 · `earn_guidance_llm_release` — a model reads the press release for guidance
- **Thesis:** The numbers are machine-readable within milliseconds; the guidance paragraph is not standardised, and the move it deserves arrives more slowly. A model that compares the new guidance range with the previous one scores what the headline bots miss.
- **Origin:** new; guidance literature (Anilowski, Feng and Skinner 2007, from memory).
- **Type · shape · horizon:** event · time series · intraday (open or T+5 to close, next close)
- **Instruments and universe:** single stocks; needs the release text (EX-99 sections exist for the old top 1,000 now; the whole universe after the text extension).
- **Inputs and timing:** EX-99 text, public at `accepted` + 1 minute (often later than the wire: a caveat; see open questions); the firm's previous release text (for the prior range), known a quarter earlier.
- **Rule:** ask the model: is forward guidance given; for which period and metric; the range; and, shown the previous release's guidance passage, is it raised, lowered, narrowed or unchanged, by how much relative to the midpoint. Raised ≥ 2%: long; lowered ≥ 2%: short. Enter MOO for overnight releases (10:00 by E2 as a variant), exit next MOC. Trade only when the gap is under half of what the pooled history implies for that guidance change. Sector hedge.
- **Variants:** direction from the model with no size; guidance initiated or withdrawn as separate classes; interaction with EV55 (guidance explains "beat but down"). Expect lowered guidance with a small gap strongest.
- **Costs:** 10-40 a day in season; needs 8 bp; LLM cost about 10-15k releases a year.
- **Predictions:** +20 to +60 bp over 2 sessions on the under-reacted subset; doubt it if the gap already orders perfectly with the model's score.
- **Closest known effect:** guidance surprise returns. New: text-derived guidance change at the release.
- **Priority:** A — guidance is what moves stocks on earnings days and it is absent from our structured data.

#### EV74 · `periodic_filing_intraday_text_change` — the 10-Q or 10-K lands during the session
- **Thesis:** The periodic report arrives after the earnings release and is assumed to hold nothing new, so few read it promptly. When its text changed a lot from the previous one (new risks, new legal language), the news is priced over days.
- **Origin:** Cohen, Malloy and Nguyen (2020, Lazy prices, from memory); the intraday, filing-time entry is new.
- **Type · shape · horizon:** event · time series · days (entry at T+5 or next open, exit 3-10 sessions)
- **Instruments and universe:** single stocks; text coverage: ranks 1-1,000 now, the rest after the extension.
- **Inputs and timing:** 10-Q or 10-K at T (20-24% are accepted in session); `cos_prev` for MD&A and risk factors, `d_headings`, `lm_negative` change: computable within minutes of acceptance.
- **Rule:** change score = 1 − `cos_prev` (risk factors and MD&A averaged), ranked against the firm's own history. Top decile of change plus a rise in negative-word share: short by E2 at T+5 (MOO next day if after the close); cover MOC 5 sessions later. Sector hedge. Bottom decile (no change): no trade.
- **Variants:** the first-hour reaction as a filter (trade only if |AR(T, T+60)| < 0.5 σ: nobody noticed); year-ago comparison for 10-Qs; LLM summary of what changed with a materiality score; exits 3 / 5 / 10 sessions. Expect LLM-scored material changes with no first-hour reaction strongest.
- **Costs:** 5-20 a day around filing deadlines; needs 10 bp over 5 sessions.
- **Predictions:** −20 to −60 bp over 5 sessions; doubt it if the first-hour reaction already captures it or there is none at any horizon inside two weeks (the paper's effect is slow).
- **Closest known effect:** Lazy prices (monthly). New: timed to the filing minute, with a reaction filter.
- **Priority:** B — strong paper, slow effect; intraday entry adds little cost.

#### EV75 · `earn_results_without_release` — results that arrive only in the 10-Q or 10-K
- **Thesis:** Some smaller firms issue no earnings press release: the first sight of the quarter is the periodic report itself. With no headline and no call, the numbers are priced slowly.
- **Origin:** new; related to Li, Ramesh and Shen (2011) and You and Zhang (2009, 10-K under-reaction), from memory.
- **Type · shape · horizon:** momentum · time series · days (entry T+15 or next open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, mostly S1000.
- **Inputs and timing:** a 10-Q or 10-K at T with no item 2.02 8-K and no `earnings`-channel Story for that quarter in the previous 30 sessions; XBRL first-reported EPS and revenue from that filing (available once the filing is parsed: assume T+15); SUE against the year-ago quarter.
- **Rule:** at T+15 (in session) or the next MOO: long if `eps_sue` and `revenue_sue` are both in the top tercile of the firm's history, short if both in the bottom. Exit MOC 3 sessions later. Sector hedge.
- **Variants:** direction from AR(T, T+60) instead of SUE; exits MOC / 3 / 10 sessions; filings accepted after 16:00 only. Expect SUE-signed, 3-10 sessions, strongest.
- **Costs:** 1-5 a day near deadlines; needs 20 bp.
- **Predictions:** +40 to +120 bp over 5 sessions; doubt it if these firms show a full reaction in the first hour.
- **Closest known effect:** post-earnings drift in neglected firms.
- **Priority:** B — a pocket where our filing clock beats attention.

#### EV76 · `earn_announcement_premium_window` — holding scheduled reporters through the release
- **Thesis:** Stocks earn a premium around scheduled earnings releases (attention-driven buying and compensation for announcement risk). Most of it accrues from the close before to the close after.
- **Origin:** Frazzini and Lamont (2007) and Savor and Wilson (2016), from memory.
- **Type · shape · horizon:** calendar · cross-sectional · overnight (MOC before release to next MOC)
- **Instruments and universe:** a long basket of names expected to report after today's close or before tomorrow's open, hedged with SPY or sector ETFs; L1000.
- **Inputs and timing:** a point-in-time schedule. Our calendar has no announcement history, so build it two ways: (a) last year's same-quarter date + 364 days, snapped to the same weekday; (b) from news: an LLM or regex reads `earnings`- and `previews`-channel articles and item 7.01 / 8.01 8-Ks dated before the release for a stated date and time ("will report on …"), public at the article's T.
- **Rule:** at 15:30 buy MOC every name scheduled (by b, else a) to release before the next open; sell at the next MOC. Equal weight, beta-hedged. Weight up names with high historical announcement volume (the premium's known correlate).
- **Variants:** exit next MOO (the overnight premium alone); schedule (a) only against (b) only; small names only; tilt long by EV77's peer signal. Expect schedule (b) with next-MOC exit strongest.
- **Costs:** 20-100 names a day in season; auctions: 2-3 bp; needs 5 bp on average with large variance per name.
- **Predictions:** +5 to +15 bp per name-event on average; doubt it if the premium is absent in 2012-2023 for L1000.
- **Closest known effect:** the earnings announcement premium. New: the news-built schedule, which also unlocks EV65 and EV77.
- **Priority:** B — a known premium; the schedule build is the real contribution.

#### EV77 · `earn_late_reporter_positioning` — positioning in late reporters from peers' reactions
- **Thesis:** By the time a late reporter announces, most of its industry has reported. If the market under-reads those peers (EV64), the late reporter's own surprise is predictable from the peers' average reaction, and a position taken before the release earns it.
- **Origin:** adapted from Ramnath (2002) and from industry earnings momentum (Hou 2007), from memory.
- **Type · shape · horizon:** lead-lag · cross-sectional · overnight (MOC before release to next MOC)
- **Instruments and universe:** late reporters with ≥ 3 linked peers already reported this season; L1000; long-short, sector hedge.
- **Inputs and timing:** peers' announcement-day reactions (previous-close-to-close AR on their release days, daily data known by the day before); the schedule from EV76.
- **Rule:** at 15:30 on the session before the release, signal = link-weighted mean of peers' reaction z minus the stock's own AR over the same days (what it has already priced). Long the top third, short the bottom third of scheduled names, MOC; exit next MOC. Equal weight, sector hedge.
- **Variants:** signal from peers' SUE instead of their returns; exit next MOO / next MOC / 3 sessions; customers and suppliers as the peers. Expect returns-based signal, exit at next MOC, strongest.
- **Costs:** 10-40 names a day in the second half of each season; auctions; needs 10 bp given the variance.
- **Predictions:** +15 to +40 bp per name; this and EV65 predict opposite signs, so one of them fails: that is the point of running both.
- **Closest known effect:** information transfer predicting later surprises.
- **Priority:** B — strong if the transfer is under-reaction; the pair EV65/EV77 settles it.

#### EV78 · `earn_day_close_momentum` — the earnings day's last half hour and the night after
- **Thesis:** Funds that must act on the day (risk limits, mandates to hold or drop on results) finish in the closing auction; overnight, international and retail investors react. The direction of the day up to 15:30 continues into the close and the next open.
- **Origin:** adapted from Gao, Han, Li and Zhou (2018, from memory) and from the closing-auction growth literature (Bogousslavsky and Muravyev 2023, from memory).
- **Type · shape · horizon:** momentum · time series · overnight (15:30 to close and next open)
- **Instruments and universe:** the day's reporters, L1000.
- **Inputs and timing:** AR(previous close, 15:30); AR(13:00, 15:30); `ofi_tick_1500_1530`.
- **Rule:** at 15:30, if AR(13:00, 15:30) and AR(previous close, 15:30) share a sign with |day z| ≥ 2, enter by E2 at 15:30 with the move; exit half MOC and half next MOO. Sector hedge.
- **Variants:** enter MOC and exit next MOO (overnight only); exit all MOC (last half hour only); require `ofi_tick_1500_1530` agreement. Expect the overnight leg stronger than the last half hour.
- **Costs:** 20-80 a day in season; about 3 bp round trip (cheapest half hour plus auctions); needs 5 bp.
- **Predictions:** +5 to +15 bp; doubt it if the last half hour reverses the day on earnings days.
- **Closest known effect:** intraday momentum, closing-price pressure.
- **Priority:** B — cheap; partly overlaps EV61.

#### EV79 · `earn_sympathy_fade` — weak-link peers that moved too much
- **Thesis:** When a reporter moves a lot, its whole group gaps in sympathy, including names with little real link. For those, the sympathy move is a liquidity event and it reverses.
- **Origin:** new; the mirror of EV64.
- **Type · shape · horizon:** reversal · cross-sectional · intraday (open or 10:00 to close)
- **Instruments and universe:** names in the reporter's 2-digit SIC or sector ETF but outside its top-10 links on every graph (competitor, text similarity, supply chain, co-mention, return correlation); L1000.
- **Inputs and timing:** reporter's |z| ≥ 4 by the open; the candidate's own gap with no event of its own.
- **Rule:** at 09:35, candidates whose gap z ≥ 1.5 in the reporter's direction and whose trailing 250-day correlation of residual returns with the reporter is below the sector median: enter E2 against the gap; exit MOC. Hedge with the sector ETF (so the trade is the name against its sector).
- **Variants:** exit 10:30 / MOC; MOO entry; require the sector ETF itself to have gapped less than the candidate. Expect exit at 10:30-11:00 strongest.
- **Costs:** 10-30 a day in season; needs 10 bp.
- **Predictions:** +10 to +25 bp; doubt it if weak-link names continue (then the link graphs miss real links).
- **Closest known effect:** contagion and excess co-movement.
- **Priority:** C — depends on link graphs being complete enough to define "weak".

#### EV80 · `earn_pt_echo_contrarian` — the analyst notes after the release
- **Thesis:** The day after a release brings a flood of target changes that mostly restate the price move. The informative ones go against it: an upgrade or target raise after a gap down, a downgrade after a gap up. Those mark an overreaction called by someone who just spoke to management.
- **Origin:** adapted from Altinkilic and Hansen (2009) and from "contrarian recommendation" results (Jegadeesh and Kim 2010 on herding, from memory).
- **Type · shape · horizon:** reversal · time series · days (entry at T+5 or open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, L1000 (analyst coverage).
- **Inputs and timing:** parsed analyst items within 24 hours after a release; `action` and `pt_dir`; the earnings reaction so far.
- **Rule:** if the earnings reaction z ≤ −2 and an upgrade (action +1) appears, or ≥ 2 brokers raise targets: long by E2 at T+5 (09:35 if pre-open); exit MOC 3 sessions later. Mirror for downgrades after z ≥ +2. Sector hedge.
- **Variants:** upgrades only; exits MOC / 3 / 5 sessions; echo items (same direction as the reaction) as the control, expected to add nothing. Expect upgrades after drops strongest.
- **Costs:** 2-8 a day in season; needs 10 bp.
- **Predictions:** +30 to +80 bp over 3 sessions; echo items: zero; doubt it if contrarian items also fail.
- **Closest known effect:** informative recommendations are those that go against the news.
- **Priority:** B — turns the noisiest analyst flow into a filter.

---

## D. SEC filings

For every block here T = `accepted` + 1 minute. In-session filings are those with T in 09:30-15:30; "overnight" filings (T after 16:00 or before 09:25) are traded from the next open. A filing is **silent** if no Story on the name appears from 60 minutes before to 15 minutes after T (checked at the decision time, so only the part before the decision is used; the 15-minute wait is part of the rule where stated).

#### EV81 · `silent_8k_drift` — an 8-K nobody wrote about
- **Thesis:** Thousands of non-earnings 8-Ks reach EDGAR in session with no press release and no story. Machines parse the item numbers; the content needs a reader. Those that move the price at all keep moving as more holders find them.
- **Origin:** adapted from Lerman and Livnat (2010, The new Form 8-K disclosures) and Ben-Rephael, Da and Israelsen (2017, institutional attention), from memory.
- **Type · shape · horizon:** momentum · time series · intraday (15 min to close, next close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** non-2.02 8-K at T in session (about 13% of 8-Ks); silence check to T+15; minute bars.
- **Rule:** at T+15, if silent and |z-move of AR(T−1, T+15)| ≥ 2 with RVOL(T, T+15) ≥ 2, enter E2 with the move; exit MOC. Sector hedge.
- **Variants:** exit T+60 / MOC / next MOC; by item group (EV108); non-silent 8-Ks as the control; z 1.5 / 2 / 3. Expect silent, next-MOC exit, strongest in S1000.
- **Costs:** 5-15 a day; needs 10 bp (L1000), 25 bp (S1000).
- **Predictions:** +20 to +50 bp to the close; silent > non-silent; doubt it if the two groups drift alike.
- **Closest known effect:** under-reaction to 8-K information. New: the silence condition and the exact clock.
- **Priority:** A — exact timestamps (no newsroom lag), thousands of events, attention gap built in.

#### EV82 · `llm_8k_read` — a model reads the 8-K at acceptance
- **Thesis:** Item numbers say what kind of event occurred, not whether it is good or bad. A model reading the item text and the attached release can sign and size it within a minute of acceptance, before the human readers.
- **Origin:** new.
- **Type · shape · horizon:** event · time series · intraday (2 min to close, next close)
- **Instruments and universe:** single stocks; text on disk for the old top 1,000 in 2012-2021 (about 24k in-session and 77k overnight non-earnings 8-Ks); the rest needs fetching.
- **Inputs and timing:** 8-K item text and EX-99 at T.
- **Rule:** ask the model: direction for the equity (−2…+2), materiality (0-3), whether the event was already disclosed (and when), and a one-word class. If |direction| = 2, materiality ≥ 2 and "not already disclosed": enter E2 at T+2; exit MOC (next MOO for overnight filings entered MOO → exit MOC). Sector hedge. Sub-test: only when |AR(T−1, T+2)| < 0.5 σ (unpriced).
- **Variants:** in-session only; overnight filings entered MOO; exits T+60 / MOC / next MOC; agreement with the tape at T+5 required. Expect unpriced in-session filings to next MOC strongest.
- **Costs:** 3-10 a day in session, 10-30 overnight; needs 10 bp; LLM cost about 8-10k filings a year.
- **Predictions:** +25 to +60 bp on the unpriced subset; doubt it if the model's direction does not beat the sign of the first 5 minutes.
- **Closest known effect:** none published before 2024 at this granularity that we know of.
- **Priority:** A — the most direct use of the exact EDGAR clock plus a reader.

#### EV83 · `8k_502_departure` — officer and director changes
- **Thesis:** Item 5.02 covers routine board refreshes and abrupt executive exits alike. An abrupt CFO or CEO departure, filed alone and without a successor, is bad news that is easy to miss among 4,800 such filings a year.
- **Origin:** new as a filing-timed rule (see EV42 for the news version).
- **Type · shape · horizon:** event · time series · days (entry T+5 or open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** 8-K with item 5.02 at T; co-items; lag between `report` and `filed`; LLM class (role; resignation, termination or retirement; effective date; successor; any stated disagreement).
- **Rule:** without LLM: 5.02 as the only substantive item (9.01 allowed), in session or overnight, first reaction AR(T−1, T+5) or the gap ≤ −1 z → short by E2 (MOO if overnight); cover MOC 3 sessions later. With LLM: the abrupt CEO or CFO class regardless of first reaction. Sector hedge.
- **Variants:** CFO only; cover MOC / 3 / 10 sessions; a 5.02 within 30 days before the expected earnings date (worse); director resignations with disagreement. Expect abrupt CFO exits near earnings strongest.
- **Costs:** 2-5 a day; needs 12 bp.
- **Predictions:** −40 to −120 bp over 3 sessions for the abrupt class; doubt it if the first-reaction filter alone does as well as the LLM class.
- **Closest known effect:** turnover announcement returns.
- **Priority:** B — common item, needs a classifier to find the few that matter.

#### EV84 · `8k_401_402_audit_trouble` — auditor changes and non-reliance on past financials
- **Thesis:** A restatement notice (item 4.02) or an auditor's resignation (4.01) attacks trust in every reported number. Institutions with mandate limits sell over days, and more bad news usually follows.
- **Origin:** Palmrose, Richardson and Scholz (2004, restatement announcements) and Shu (2000, auditor resignations), from memory.
- **Type · shape · horizon:** momentum · time series · days (entry T+5 or open, exit 3-10 sessions)
- **Instruments and universe:** single stocks, all ranks; borrowable.
- **Inputs and timing:** 8-K with item 4.02 (about 23 a year on members) or 4.01 (about 60) at T.
- **Rule:** 4.02: short by E2 at T+5 (MOO if overnight) unless the first reaction is positive; cover MOC 5 sessions later. 4.01: short only if the first reaction z ≤ −1 or the LLM class is "auditor resigned or declined to stand" (dismissals after a tender are routine). Sector hedge.
- **Variants:** cover MOC / 5 / 10 sessions; 4.02 with a first drop below 5% (under-reaction) against above 10%; with NT filings in the same month. Expect 4.02 with a small first drop strongest.
- **Costs:** 1-2 a week; needs 20 bp.
- **Predictions:** −100 to −300 bp over 5 sessions; doubt it if most of it occurs before any entry is possible.
- **Closest known effect:** restatement drift.
- **Priority:** B — rare, large, well-founded.

#### EV85 · `8k_101_material_agreement` — material agreements at small firms
- **Thesis:** A material definitive agreement (a supply deal, a licence, a credit facility, a merger) is filed as item 1.01. For a small firm a commercial agreement with a large counterparty is good news that arrives without a headline.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · days (entry T+15 or open, exit 1-3 sessions)
- **Instruments and universe:** single stocks, ranks 500-2,000.
- **Inputs and timing:** 8-K with item 1.01 at T, without 2.03 (pure debt deals) and without merger forms the same day; silence check; LLM class (commercial, licence, financing, M&A, settlement) and counterparty.
- **Rule:** without LLM: silent 1.01 with AR(T−1, T+15) ≥ +1 z and RVOL ≥ 2 → long by E2; exit next MOC. With LLM: commercial or licence class with a named counterparty at least 10 times larger → long at T+2. Sector hedge.
- **Variants:** exits MOC / next MOC / 3 sessions; 1.01 with 2.03 and 3.02 (financing: negative for weak firms); overnight filings entered MOO. Expect LLM-classed commercial deals strongest.
- **Costs:** 3-8 a day; needs 20 bp.
- **Predictions:** +30 to +80 bp over 2 sessions; doubt it if silent 1.01s do not differ from other silent 8-Ks.
- **Closest known effect:** none specific.
- **Priority:** B — plentiful filings; the class decides the sign.

#### EV86 · `8k_205_206_restructuring_impairment` — exit costs and impairments
- **Thesis:** Restructuring charges (2.05) and impairments (2.06) confirm that a business is worth less than carried, yet "kitchen-sink" charges at already-depressed firms are often read as a turning point. The sign depends on prior performance.
- **Origin:** adapted from the write-off literature (Elliott and Hanna 1996; Bartov, Lindahl and Ricks 1998), from memory.
- **Type · shape · horizon:** event · time series · days (entry T+10 or open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** 8-K with 2.05 or 2.06 at T, not co-filed with 2.02; trailing 6-month sector-adjusted return (daily).
- **Rule:** prior return above −10%: short by E2 at T+10 if the first reaction is ≤ 0; prior return below −30%: long if the first reaction is ≥ 0. Exit MOC 3 sessions later. Sector hedge.
- **Variants:** 2.06 only; exits MOC / 3 / 10 sessions; charge size ÷ market cap from an LLM read. Expect impairments at previously stable firms strongest (short).
- **Costs:** 2-4 a week; needs 12 bp.
- **Predictions:** ±30 to ±80 bp over 3 sessions; doubt it if prior return does not flip the sign.
- **Closest known effect:** write-off announcement drift.
- **Priority:** C — sign is conditional and events are few.

#### EV87 · `8k_301_delisting_notice` — listing-standard notices
- **Thesis:** A notice of failure to meet a listing standard (3.01) is a distress flag; funds that require a listing in good standing sell. A voluntary transfer between exchanges under the same item is neutral.
- **Origin:** adapted from Macey, O'Hara and Pompilio (2008, Down and out in the stock market, from memory).
- **Type · shape · horizon:** momentum · time series · days (entry T+10 or open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, mostly S1000 (price ≥ $5 at universe entry, so cases are few).
- **Inputs and timing:** 8-K with 3.01 at T; LLM or keyword class: deficiency notice against voluntary transfer; price and trend.
- **Rule:** deficiency notices with a first reaction ≤ 0: short by E2 at T+10 (MOO if overnight); cover MOC 5 sessions later. Sector hedge. Borrow check.
- **Variants:** late-filing deficiencies (with NT forms: see EV102) against price or equity deficiencies; cover 3 / 5 / 10 sessions. Expect late-filing deficiencies strongest.
- **Costs:** 1-2 a week; needs 30 bp.
- **Predictions:** −50 to −150 bp over 5 sessions; doubt it if notices are already implied by a prior NT filing in most cases.
- **Closest known effect:** delisting returns.
- **Priority:** C — few events at tradable names.

#### EV88 · `8k_102_termination` — a material agreement ends
- **Thesis:** Termination of a material agreement (1.02) can be a lost customer or licence, a failed merger, or a refinanced loan. Lost commercial agreements and failed deals are negative surprises with little coverage.
- **Origin:** new.
- **Type · shape · horizon:** event · time series · days (entry T+10 or open, exit 1-3 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** 8-K with 1.02 at T, without a new 1.01 and 2.03 the same day (that pattern is a refinancing); first reaction.
- **Rule:** 1.02 without a same-day 1.01: enter E2 at T+10 with the first reaction if |z| ≥ 1.5; exit next MOC. Sector hedge. For terminated mergers where our name was the target (prior `merger_proxy` or `tender_offer_response`): no fade; where it was the acquirer: long (relief), exit MOC 3 sessions later.
- **Variants:** exits MOC / next MOC / 3 sessions; LLM class (commercial, merger, financing). Expect commercial terminations (short) strongest.
- **Costs:** about 1 a day; needs 15 bp.
- **Predictions:** −30 to −80 bp over 2 sessions for commercial terminations; doubt it if first reactions do not persist.
- **Closest known effect:** deal-termination returns.
- **Priority:** C — heterogeneous item.

#### EV89 · `8k_302_unregistered_sale` — private placements
- **Thesis:** An unregistered sale of equity (3.02) is a PIPE or a share-based payment. Discounted PIPEs to hedge funds at weak firms are followed by selling as buyers hedge or resell; strategic placements at a premium are endorsements.
- **Origin:** adapted from Hertzel, Lemmon, Linck and Rees (2002) and Brophy, Ouimet and Sialm (2009), from memory.
- **Type · shape · horizon:** event · time series · days (entry T+10 or open, exit 3-10 sessions)
- **Instruments and universe:** single stocks, ranks 500-2,000.
- **Inputs and timing:** 8-K with 3.02 at T; co-item 1.01; LLM read: buyer type, price against market, registration rights, warrants.
- **Rule:** without LLM: 3.02 + 1.01 with a first reaction ≤ −1 z → short by E2; cover MOC 5 sessions later. With LLM: discounted placements with warrants → short; premium placements to a strategic buyer → long. Sector hedge.
- **Variants:** exits 3 / 5 / 10 sessions; size of placement ÷ market cap ≥ 5%; firms with negative operating cash flow only. Expect discounted placements at cash-burning firms strongest.
- **Costs:** 2-5 a week; needs 25 bp.
- **Predictions:** −50 to −150 bp over 5 sessions (discounted); doubt it if the first-day move is not followed by more.
- **Closest known effect:** PIPE long-run under-performance, here on a short clock.
- **Priority:** C — small-cap, costly shorts.

#### EV90 · `8k_701_regfd_midquarter` — Regulation FD disclosures in session
- **Thesis:** Item 7.01 is where firms post investor presentations, monthly operating data and unscheduled updates. Most are empty; a few carry updated outlooks ahead of a conference. They are filed to satisfy the rule, not to be noticed.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · intraday (15 min to close, next close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** 8-K with 7.01 (not with 2.02) at T in session, about 5,800 a year in all; minute bars; variant LLM read: "does this contain new quantitative information about current-period performance or outlook?".
- **Rule:** at T+15, if |z-move of AR(T−1, T+15)| ≥ 2 with RVOL ≥ 2 and the filing is silent, enter E2 with the move; exit MOC. LLM variant: enter at T+2 on "new outlook" filings in the model's direction. Sector hedge.
- **Variants:** monthly-metric filers (airlines' traffic, retailers' sales, asset managers' assets under management, brokers' volumes) as a separate recurring class, with direction from the change in the metric against its own trend; exits T+60 / MOC / next MOC. Expect monthly-metric filings strongest: recurring, numeric, and thinly followed.
- **Costs:** 3-8 a day; needs 10 bp.
- **Predictions:** +15 to +40 bp; doubt it if 7.01 filings never move prices absent a story.
- **Closest known effect:** under-reaction to operating metrics.
- **Priority:** B — the monthly-metric subset is a concrete, repeatable source of intraday information.

#### EV91 · `8k_delayed_disclosure` — events reported late
- **Thesis:** The 8-K deadline is four business days. Firms that take all of them, or more, are not eager to tell; the content is on average worse, and the market has had no hint.
- **Origin:** adapted from the disclosure-timing literature (Kothari, Shu and Wysocki 2009, managers withhold bad news; Niessner 2015), from memory.
- **Type · shape · horizon:** event · time series · days (entry T+10 or open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** event-item 8-Ks (1.01, 1.02, 2.05, 2.06, 4.01, 4.02, 5.02) with `filed` − `report` ≥ 4 business days (20-28% of them); the firm's own usual lag for that item, from its past filings.
- **Rule:** lag surprise = this filing's lag minus the firm's median lag for the item, in business days. If ≥ 2 and the first reaction (to T+10 or the gap) is ≤ 0, short by E2; cover MOC 3 sessions later. Sector hedge.
- **Variants:** lag ≥ 4 business days outright; filings late past the deadline (> 4 business days); combined with after-16:00-Friday acceptance (EV92). Expect late and Friday-evening combined strongest.
- **Costs:** 3-8 a day; needs 12 bp.
- **Predictions:** −20 to −60 bp over 3 sessions against on-time filings of the same item; doubt it if the lag has no relation to the first reaction's sign.
- **Closest known effect:** strategic delay of bad news.
- **Priority:** B — a free, structured signal of management's reluctance.

#### EV92 · `friday_evening_filings` — filings slipped in after Friday's close
- **Thesis:** Bad news is disproportionately filed late on Fridays and before holidays, when attention is lowest. Monday's open reflects part of it; the rest comes as holders return.
- **Origin:** adapted from DellaVigna and Pollet (2009) and Niessner (2015), from memory.
- **Type · shape · horizon:** momentum · time series · days (Monday MOO entry, exit close to 3 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** non-2.02 8-Ks, NT forms, 10-K/As and 13D/As accepted from Friday 16:00 to 22:00 (or on the eve of a holiday); Monday's 09:25 pre-market price for the gap.
- **Rule:** if the gap estimate at 09:25 is ≤ −0.5 z, short MOO; cover Monday MOC. If there is no pre-market trade (nobody has reacted), short MOO only for the item classes of EV83, EV84, EV87, EV91. Sector hedge.
- **Variants:** accepted after 17:30 only (EDGAR dates these the next business day and they are disseminated then: the quietest slot); cover 10:30 / MOC / Wednesday MOC; all weekdays after 17:30 as the control (EV93). Expect Friday after 17:30, Wednesday exit, strongest.
- **Costs:** 5-15 each Monday; auctions; needs 6 bp.
- **Predictions:** −15 to −40 bp Monday open to close; doubt it if Friday-evening filings behave like other evenings'.
- **Closest known effect:** Friday inattention. New: applied to all filing types with exact acceptance times.
- **Priority:** B — one of the few places where timing itself is the signal.

#### EV93 · `late_evening_acceptance` — the 17:30-22:00 slot on any day
- **Thesis:** EDGAR accepts filings until 22:00, but those after 17:30 carry the next day's filing date and reach fewer readers that evening. Events in this slot show a smaller overnight reaction and a larger one after the open.
- **Origin:** new; consistent with deHaan, Shevlin and Thornock (2015, from memory).
- **Type · shape · horizon:** momentum · time series · intraday (next open to close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** non-2.02 8-Ks accepted 17:30-22:00 against 16:00-17:30 (the control); the gap; pre-market volume after T (EV12's participation).
- **Rule:** at 09:45 the next session, for late-slot filings with |AR(previous close, 09:45)| ≥ 1.5 z, enter E2 with the move; exit MOC. Sector hedge. Same rule for the early-evening control.
- **Variants:** MOO entry with the 09:25 gap; exit 11:00 / MOC / next MOC; item subsets. Expect the late slot to beat the control by a visible margin, exit MOC.
- **Costs:** 5-15 a day; needs 12 bp at 09:45; lever: MOO entry.
- **Predictions:** +10 to +30 bp; doubt it if the slot makes no difference.
- **Closest known effect:** after-hours inattention.
- **Priority:** C — small expected difference; nearly free once EV81 is built.

#### EV94 · `pre_filing_drift_sign` — the minutes before the filing tell its sign
- **Thesis:** People who know an event (counterparties, advisers, employees, or simply readers of an earlier wire release) trade before the 8-K is accepted. The abnormal move and signed flow in the hour before T is a cheap, text-free estimate of the filing's direction; public readers then continue it.
- **Origin:** new; informed trading before 8-Ks (Cohen, Jackson and Mitts 2015, the 8-K trading gap, from memory).
- **Type · shape · horizon:** momentum · time series · intraday (T+2 to close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** in-session event-item 8-K at T; AR(T−60, T−1); tick-rule imbalance over the same hour (new per-5-minute feature), both known before T.
- **Rule:** at T+2, if |z-move of AR(T−60, T−1)| ≥ 1.5 and the order-flow imbalance has the same sign, enter E2 in that direction; exit MOC. Sector hedge.
- **Variants:** window 30 / 60 / 120 minutes or since the `report` date (days of leakage, using daily returns); exit T+60 / MOC / next MOC; only silent filings. Expect silent filings with the 60-minute window strongest.
- **Costs:** 3-8 a day; needs 8 bp.
- **Predictions:** +10 to +30 bp; doubt it if pre-filing drift reverses after T (then the filing is "sell the news").
- **Closest known effect:** pre-announcement run-up. New: used as the sign for a post-filing trade.
- **Priority:** B — signs events without any text.

#### EV95 · `filing_burst` — several filings from one company within hours
- **Thesis:** A burst of different forms from one filer (an 8-K, then an S-3 or 424B, a 13D/A from a holder, a Form 4) means a transaction is under way. The first filing moves the price; the later ones complete the picture and extend the move.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · overnight (entry at the 2nd or 3rd filing, exit close or next close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** all filings by or about the security's CIK, by `accepted`; exclude routine batches (several Form 4s on a grant date, 424B2 note programmes, proxies).
- **Rule:** trigger when ≥ 3 filings of ≥ 2 distinct non-routine form families are accepted within 6 hours (count filings by accession, not rows). At the trigger + 2 minutes, direction = sign of AR(first filing − 1 minute, now); require |z| ≥ 1.5; enter E2; exit next MOC. Sector hedge.
- **Variants:** bursts that include an offering form (direction forced negative); bursts with a 13D (positive); exit MOC / next MOC. Expect offering bursts strongest.
- **Costs:** 2-5 a day; needs 12 bp.
- **Predictions:** +20 to +50 bp in the direction of the first move; doubt it if bursts are mostly administrative.
- **Closest known effect:** none.
- **Priority:** C — exploratory.

#### EV96 · `shelf_effect_overhang` — a shelf goes effective
- **Thesis:** A new shelf registration (S-3) or the SEC's notice of effectiveness (EFFECT) means the firm can sell stock at any moment. For firms that need cash, an offering usually follows within weeks; the price is capped until then and drops when it comes.
- **Origin:** adapted from the SEO-timing literature (Loughran and Ritter 1995; Autore, Kumar and Shome 2008 on shelf offerings), from memory.
- **Type · shape · horizon:** event · time series · days (entry T+10 or next open, exit 5-20 sessions or at the offering)
- **Instruments and universe:** single stocks, ranks 500-2,000, with negative free cash flow or a recent run-up (≥ 30% in 60 sessions).
- **Inputs and timing:** `shelf_registration` or form EFFECT at T; cash-burn and run-up from data known the session before.
- **Rule:** if the firm burns cash (trailing operating cash flow negative) and has run up, short by E2 at T+10 (MOO if overnight); cover at the first of: an `offering` filing + 1 session (then consider EV31), or MOC 15 sessions later. Sector hedge.
- **Variants:** S-3ASR (automatic, large firms: no signal, the control); EFFECT only; run-up only; intraday tactic: add to the short on days the stock is up ≥ 3% by 15:30 (offerings follow strength). Expect EFFECT at cash-burners after a run-up strongest.
- **Costs:** 1-3 a day; needs 30 bp over weeks; borrow costs matter.
- **Predictions:** −50 to −200 bp over 15 sessions; an offering within 15 sessions in a third or more of cases; doubt it if the offering rate is no higher than for other cash-burners.
- **Closest known effect:** equity issuance and returns.
- **Priority:** C — slow for an intraday book, but the trigger is timestamped and feeds EV31/EV32.

#### EV97 · `prospectus_in_session` — a prospectus supplement accepted during trading
- **Thesis:** A 424B5 in session with no price drop and no story is usually an at-the-market programme or a small registered direct: the company will be selling into the tape. That is a persistent seller for days.
- **Origin:** new; ATM literature (Billett, Floros and Garfinkel 2019, from memory).
- **Type · shape · horizon:** flow · time series · days (entry T+15, exit 3-10 sessions)
- **Instruments and universe:** single stocks, all ranks; exclude `note_program` rows and firms with ≥ 12 such filings a year (banks, utilities with dividend plans).
- **Inputs and timing:** `offering` row (424B5, 424B2 non-programme, 424B3) at T in session; first reaction; silence.
- **Rule:** if |AR(T−1, T+15)| < 1 z (no shock: not an overnight-style deal) → short by E2 at T+15; cover MOC 5 sessions later; tactic variant: short only on intraday strength (name up ≥ 1.5 z from the open at any 5-minute mark over the next 5 sessions), cover MOC each day. If AR ≤ −2 z → EV32. Sector hedge.
- **Variants:** exits 3 / 5 / 10 sessions; size of programme ÷ market cap from an LLM read of the cover page (cover pages are on disk for about 13,000 prospectuses); small caps only. Expect large programmes at small caps, short-on-strength, strongest.
- **Costs:** 2-6 a day; needs 20 bp over a week.
- **Predictions:** −30 to −100 bp over 5 sessions; doubt it if the firms' returns match their sector.
- **Closest known effect:** ATM offering announcement and usage effects.
- **Priority:** B — a seller we can see coming.

#### EV98 · `resale_424b7_secondary` — selling holders' offerings
- **Thesis:** A secondary by existing holders (private-equity sponsors, founders) adds no cash to the firm; the stock gaps down on supply and on the signal that insiders are selling. Supply effects recover; the signal does not. Sponsor sell-downs come in series, so the first predicts more.
- **Origin:** adapted from the secondary-offering literature (Clarke, Dunbar and Kahle 2004, from memory).
- **Type · shape · horizon:** reversal · time series · intraday (open to close; variant days)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** `resale_offering` (424B7) accepted overnight; the gap.
- **Rule:** gap ≤ −2%: long MOO, exit MOC (supply rebound, as EV31). Second and later 424B7s within 12 months by the same issuer: same trade, compared with the first. Sector hedge.
- **Variants:** exit MOC / 3 sessions; 5-session short after the rebound day (the signal part); block size ÷ median daily volume. Expect first-day rebound strongest for the largest blocks.
- **Costs:** about 2 a week; auctions; needs 6 bp.
- **Predictions:** +20 to +60 bp open to close; doubt it if secondaries keep falling on day one.
- **Closest known effect:** secondary offering returns.
- **Priority:** B — few events, auction execution, clear supply story.

#### EV99 · `stake_13d_new` — a new activist stake
- **Thesis:** A first 13D reveals that someone bought more than 5% intending to influence the company. The announcement jump is followed by drift for weeks as the campaign is assessed, and the filer may still be buying.
- **Origin:** Brav, Jiang, Partnoy and Thomas (2008) and Klein and Zur (2009), from memory.
- **Type · shape · horizon:** momentum · time series · days (entry T+2 or next open, exit 1-10 sessions)
- **Instruments and universe:** single stocks (the subject company), all ranks.
- **Inputs and timing:** `stakes_filings` rows with `schedule` = 13D, not an amendment, at T (`accepted` + 1 minute; most arrive after 16:00); `percent`; intent flags; the filer's history of past 13Ds (count and the subjects' past 20-session returns, known before T; never `known_activist`).
- **Rule:** in session: enter long by E2 at T+2; overnight: long MOO. Exit MOC 5 sessions later. Sector hedge. Skip filers that are the company's own insiders or parents (10% owners with Form 4 history on the name).
- **Variants:** exits MOC / 5 / 20 sessions; filers with ≥ 3 past 13Ds; any intent flag set; first reaction below 3% only (under-noticed). Expect experienced filers with intent flags strongest.
- **Costs:** about 2-4 a week; needs 10 bp over 5 sessions.
- **Predictions:** +100 to +300 bp over 5 sessions including part of the jump if entered within minutes; +30 to +100 bp from the next open; doubt it if there is nothing left after the first minute for in-session filings.
- **Closest known effect:** activism announcement returns. New: entry by the EDGAR clock, minutes after acceptance.
- **Priority:** A — large, well-documented, and timestamped to the second.

#### EV100 · `stake_13d_switch_and_demands` — a holder turns active, or escalates
- **Thesis:** A passive holder switching from 13G to 13D, or a 13D/A that adds a demand (board seats, a sale, a strategic review), is the start or escalation of a campaign. Amendments are numerous and mostly routine, so the meaningful ones are under-noticed.
- **Origin:** adapted from Brav et al. (2008) and Gantchev (2013), from memory.
- **Type · shape · horizon:** momentum · time series · days (entry T+2 or next open, exit 1-10 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** `switch` = `G_to_D` at T; 13D/A rows whose intent flags include one that was not set on the holder's previous filing for this company (flags from Item 4 text, public at T).
- **Rule:** long by E2 at T+2 (MOO if overnight); exit MOC 5 sessions later. Sector hedge. For `flag_sale` or `flag_strategic` newly set: hold 10 sessions.
- **Variants:** by flag; with a stake increase ≥ 1 percentage point in the same amendment; `D_to_G` (turning passive) as a short. Expect newly set sale or board flags strongest.
- **Costs:** 1-3 a week; needs 10 bp.
- **Predictions:** +50 to +150 bp over 5 sessions; doubt it if amendments with new flags do not differ from routine ones.
- **Closest known effect:** activism escalation.
- **Priority:** B — rarer than EV99, less noticed.

#### EV101 · `stake_exit_below5` — a large holder leaves
- **Thesis:** A 13D/A or 13G/A reporting a fall below 5% says an activist or a long-time blockholder has sold out. The sale is done, but the signal (the informed holder sees no more upside) and the loss of a catalyst weigh for days.
- **Origin:** new; block-sale literature (Scholes 1972 onward; Collin-Dufresne and Fos 2015 on activist trading, from memory).
- **Type · shape · horizon:** event · time series · days (entry T+2 or next open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** `below5` true on a 13D/A at T (13G/A exits are mostly index and quant funds: the control).
- **Rule:** short by E2 at T+2 (MOO if overnight); cover MOC 3 sessions later. Sector hedge. Skip if the name is up more than 30% since the holder's first 13D and a merger is pending (exit by sale of the company).
- **Variants:** the opposite sign if the stock fell ≥ 5% over the previous 5 sessions on heavy volume (the block's price pressure is over: rebound); cover 3 / 10 sessions. Expect the short after a calm run-in, the long after a visible pressure dip.
- **Costs:** about 1 a week; needs 12 bp.
- **Predictions:** ±30 to ±80 bp; doubt it if 13D exits behave like 13G exits.
- **Closest known effect:** activist exit returns.
- **Priority:** C — two-signed and rare.

#### EV102 · `nt_late_filing` — notices of late periodic reports
- **Thesis:** An NT 10-K or NT 10-Q admits the report will be late, often for accounting reasons. It is a small form with no press release, filed at the deadline, usually after the close. The market reacts, but slowly, and worse news often follows.
- **Origin:** Bartov and Konchitchki (2017, SEC filings, regulatory deadlines and capital market consequences, from memory); Alford, Jones and Zmijewski (1994, from memory).
- **Type · shape · horizon:** momentum · time series · days (entry T+5 or next open, exit 3-10 sessions)
- **Instruments and universe:** single stocks, all ranks; about 65 events a year on members.
- **Inputs and timing:** `late_filing` row at T; first-ever NT for the firm against repeat filers; NT cover text on disk for about 550 (LLM: is the stated reason accounting-related?).
- **Rule:** short by E2 at T+5 in session, or MOO if overnight; cover MOC 5 sessions later. Sector hedge. Borrow check.
- **Variants:** first-time only; accounting reasons only (LLM); NT 10-K against NT 10-Q; cover 3 / 5 / 10 sessions. Expect first-time NT 10-Ks with accounting reasons strongest.
- **Costs:** 1-2 a week, clustered at deadlines; needs 20 bp.
- **Predictions:** −100 to −300 bp over 5 sessions; doubt it if the gap takes it all.
- **Closest known effect:** late-filing drift.
- **Priority:** B — strong documented effect, tiny count.

#### EV103 · `periodic_amendment` — amended 10-Ks and 10-Qs
- **Thesis:** A 10-K/A or 10-Q/A can be a routine Part III addition or a correction of the financial statements. Corrections that are not preceded by an item 4.02 are quiet restatements, priced slowly.
- **Origin:** adapted from the "stealth restatement" literature (Files, Swanson and Tse 2009, from memory).
- **Type · shape · horizon:** event · time series · days (entry T+10 or next open, exit 3-10 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** `periodic_amendment` at T; exclude 10-K/As filed 90-130 days after fiscal year-end (Part III proxies); LLM or keyword read of the explanatory note where text exists.
- **Rule:** non-Part-III amendments with first reaction ≤ 0: short by E2 at T+10 (MOO if overnight); cover MOC 5 sessions later. Sector hedge.
- **Variants:** amendments to 10-Qs only (never Part III); with an NT form or auditor change in the prior 90 days; cover 3 / 10 sessions. Expect 10-Q/As with a prior NT strongest.
- **Costs:** 1-3 a week; needs 20 bp.
- **Predictions:** −30 to −100 bp over 5 sessions; doubt it if most are clerical.
- **Closest known effect:** restatement drift.
- **Priority:** C — the classification is the hard part.

#### EV104 · `self_tender` — issuer tender offers
- **Thesis:** A company offering to buy back its own shares at a premium (SC TO-I) signals undervaluation more credibly than an open-market programme, and sets a floor near the tender price for the offer period.
- **Origin:** Comment and Jarrell (1991) and Lakonishok and Vermaelen (1990), from memory.
- **Type · shape · horizon:** event · time series · days (entry T+2 or next open, exit 1-10 sessions)
- **Instruments and universe:** single stocks, all ranks; about 90 a year across mapped securities, fewer on members.
- **Inputs and timing:** `tender_offer_issuer` (first SC TO-I, not amendments) at T; LLM or regex for the price or range and size where text is available; otherwise the first reaction.
- **Rule:** long by E2 at T+2 (MOO if overnight) when the price after entry would be below the tender price (or the low end of a Dutch-auction range); exit MOC 5 sessions later. Sector hedge. Without terms: long if the first reaction is ≥ +1 z.
- **Variants:** Dutch auctions against fixed price; size ≥ 5% of shares; exits 5 / 10 sessions / expiry. Expect fixed-price offers at a premium strongest.
- **Costs:** under 1 a week; needs 10 bp.
- **Predictions:** +30 to +100 bp over 5 sessions; doubt it if the price sits at the tender price from the first print.
- **Closest known effect:** self-tender announcement returns.
- **Priority:** C — rare.

#### EV105 · `merger_announce_spread_settle` — the target's first hours after a deal
- **Thesis:** On a deal announcement the target jumps toward the offer price, but the first prints are set by index and quant holders selling to arbitrageurs who have not yet sized the risk. The spread to the deal price is widest early and narrows over the first days for deals that are plainly friendly and cash.
- **Origin:** adapted from Mitchell and Pulvino (2001) and Baker and Savasoglu (2002), from memory.
- **Type · shape · horizon:** relative value · time series · days (entry T+30 or open + 30 min, exit 3-10 sessions)
- **Instruments and universe:** targets among universe members; `merger_terms` rows (2012-2021, old top 1,000: *short history, small sample*), extended by LLM reads of `m&a` Stories for the offer price.
- **Inputs and timing:** cash price per share at T; stock price 30 minutes after the first regular-session trading following T.
- **Rule:** spread = cash price ÷ price − 1. For all-cash deals with spread between 2% and 8% at that time: long by E2; exit MOC 5 sessions later. No hedge (deal risk is idiosyncratic); variant SPY hedge. Stock deals: long target, short acquirer at the exchange ratio (pairs), same clock.
- **Variants:** spread bands; exit 3 / 5 / 10 sessions; exclude deals where the acquirer's first reaction is below −5% (risk of a vote-down); negative spreads (price above offer: a bidding contest is expected) as a separate long. Expect cash deals with 3-6% spreads strongest.
- **Costs:** 1-2 a week; needs 10 bp; tail risk from breaks is the real cost.
- **Predictions:** +30 to +80 bp over 5 sessions; doubt it if early spreads are no wider than day-5 spreads.
- **Closest known effect:** merger arbitrage. New: only the first days, when holders are in transition.
- **Priority:** C — thin data, fat tails.

#### EV106 · `proxy_fight_filing` — a contest becomes public
- **Thesis:** The first contested-proxy filing (a dissident's preliminary proxy or soliciting material) makes a fight official. Targets of contests earn positive returns through the campaign; the first filing is the start of the clock.
- **Origin:** Dodd and Warner (1983) and Fos (2017, The disciplinary effects of proxy contests), from memory.
- **Type · shape · horizon:** momentum · time series · days (entry T+2 or next open, exit 1-10 sessions)
- **Instruments and universe:** single stocks (subject companies), all ranks.
- **Inputs and timing:** first `proxy_fight` row for a subject in 12 months at T, `side` = dissident's filing about our company.
- **Rule:** long by E2 at T+2 (MOO if overnight); exit MOC 5 sessions later. Sector hedge.
- **Variants:** exits 1 / 5 / 20 sessions; only when no 13D by the same party preceded it in the last 60 days (a true surprise); company's own defensive filings (DEFA14A after a dissident filing) as a second trigger. Expect surprise contests strongest.
- **Costs:** about 1 a week; needs 10 bp.
- **Predictions:** +50 to +150 bp over 5 sessions; doubt it if all of it precedes the filing (the 13D came first).
- **Closest known effect:** proxy-contest announcement returns.
- **Priority:** C — usually preceded by a 13D, so much is priced.

#### EV107 · `sp500_add_after_hours_path` — index additions, from the 17:15 announcement to the next close
- **Thesis:** S&P announces additions at about 17:15. The after-hours jump is made by fast traders front-running index funds that will buy days later at the effective close. The jump overshoots in thin trading, gives some back the next morning, then drifts up into the effective date.
- **Origin:** Shleifer (1986), Harris and Gurel (1986), Beneish and Whaley (1996), from memory; intraday path is new. Overlaps the `flows` lens, which owns the effective-date trade.
- **Type · shape · horizon:** reversal · time series · intraday (next open to 11:00; then days)
- **Instruments and universe:** added names (about 20 a year with a citation date).
- **Inputs and timing:** `announced` date (public after the close, about 17:15, so tradeable in the after-hours session of that date and from the next open); after-hours bars from 17:15; the next open.
- **Rule:** if the opening gap is ≥ +3%: short MOO, cover 11:00 by E2 (the morning give-back). Then long from 11:00 to the MOC of the session before `effective` (the drift), for additions with ≥ 3 sessions of lead. Hedge with SPY.
- **Variants:** give-back leg only; drift leg only; deletions mirrored (weaker); additions from outside the S&P 400 (unknown to us: all additions pooled). Expect the drift leg stronger in 2012-2016 and weak later; the give-back leg uncertain.
- **Costs:** about 20 events a year; needs 15 bp.
- **Predictions:** give-back +20 to +60 bp; drift +50 to +150 bp before 2017, less after; doubt it if neither leg has a stable sign.
- **Closest known effect:** the index inclusion effect, known to have shrunk.
- **Priority:** C — small sample and a fading effect; kept for the after-hours path.

#### EV108 · `8k_item_panel` — every other 8-K item, one rule
- **Thesis:** The remaining items (2.01 completed acquisitions, 2.03 new debt, 2.04 triggering events, 3.03 holders' rights, 5.01 change in control, 5.03 bylaw changes, 5.07 vote results, 8.01 other events) differ in content but share a structure: exact time, little coverage. A uniform rule across them shows where reactions are incomplete, without our guessing in advance.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · intraday (15 min to close, next close)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** in-session 8-Ks by item at T; overnight ones from the next open.
- **Rule:** the EV81 rule, run per item: at T+15, |z| ≥ 2 and RVOL ≥ 2 → enter with the move; exit MOC and, as a variant, next MOC. Report per item: count, continuation, and silent against covered. Overnight filings: 09:45 entry with the move since the previous close.
- **Variants:** poison pills (3.03 with 1.01: positive for a target, a sign of an approaching bidder); failed votes under 5.07 (LLM); 2.04 triggering events (short at T+2 without waiting); 8.01 filed alone and silent. Expect 2.04 and silent 8.01 strongest.
- **Costs:** 10-25 a day in all; needs 10-20 bp by rank.
- **Predictions:** continuation in most items, largest where the filing is the only source; doubt the whole family if item-level results are indistinguishable from a no-event placebo of equal moves (EV6's control).
- **Closest known effect:** 8-K information content by item (Lerman and Livnat 2010, from memory).
- **Priority:** B — a map of the 8-K space at almost no extra build cost.

#### EV109 · `form_144_notice` — notices of proposed insider sales (2023 only)
- **Thesis:** Form 144 announces an intended sale before the Form 4 reports it. From 2023 it is filed electronically, so the notice has an exact time. A large notice warns of selling to come over the next sessions.
- **Origin:** new for the electronic era; older paper-form studies (Osborne 1982 onward, from memory).
- **Type · shape · horizon:** flow · time series · days (entry T+2 or next open, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks; 2023 only (about 21,000 rows): *one year of history*.
- **Inputs and timing:** `form_144` rows at T; proposed sale size is not in our table (needs parsing the form) → size by count of notices in 5 sessions as a proxy.
- **Rule:** ≥ 3 notices on a name within 5 sessions, or one notice parsed at ≥ 0.1% of shares outstanding: short by E2 at T+2; cover MOC 3 sessions later. Sector hedge.
- **Variants:** officers only (needs parsing); after a 20-session run-up; cover 1 / 3 / 5 sessions. Expect clustered notices after a run-up strongest.
- **Costs:** several a day in 2023; needs 10 bp.
- **Predictions:** −10 to −30 bp; doubt it on principle until more history exists.
- **Closest known effect:** insider-sale signals, which are weak.
- **Priority:** C — one year of data.

---

## E. Insider trades (Form 4)

T = `accepted` + 1 minute. A **purchase filing** is a Form 4 (not an amendment) with at least one non-derivative line of code `P`, `acq_disp` = A, with a price within ±20% of that day's trading range (filters typing errors and private placements), no `plan_fn`, and total value ≥ $50k. Count filings and sum value, never lines. 21% of Form 4s are accepted in session, 3% before the open, 73% after 16:00.

#### EV110 · `form4_buy_in_session` — an insider purchase filed during trading
- **Thesis:** Insider purchases predict returns for months. Fast traders react to the filing within seconds, but the bulk of the abnormal return accrues over the following days as slower investors and screens pick it up. At our size, entering a minute or two late still catches most of it.
- **Origin:** Lakonishok and Lee (2001, from memory); Rogers, Skinner and Zechman (2017, *checked*) for the speed of the first reaction.
- **Type · shape · horizon:** momentum · time series · days (entry T+1, exit close to 5 sessions)
- **Instruments and universe:** single stocks, all ranks (purchases are concentrated in smaller names).
- **Inputs and timing:** purchase filing at T in session; filing value ÷ market cap; role flags; the name's price path since `trans_date`.
- **Rule:** enter long by E2 at T+1; exit MOC 3 sessions later. Sector hedge. Size by value tier ($50-250k, $250k-1M, above $1M).
- **Variants:** exits T+60 / MOC / 3 / 10 sessions; value ≥ $250k; officers and directors only (drop 10% owners: see EV116); wait for T+15 and require AR(T, T+15) ≥ 0. Expect ≥ $250k by officers, 3-10 sessions, strongest.
- **Costs:** about 5-6 qualifying filings a day in session; needs 15 bp (smaller names) over 3 sessions.
- **Predictions:** +30 to +80 bp over 3 sessions from a T+1 entry; stronger for ranks 1,001-2,000 and larger value; doubt it if the return from T+1 is zero and all of it sits in the first minute.
- **Closest known effect:** insider-purchase drift. New: entry by the acceptance clock inside the session.
- **Priority:** A — exact timestamps, a long-documented signal, and room for a small trader.

#### EV111 · `form4_buy_next_open` — purchases filed after the close
- **Thesis:** Three quarters of Form 4s arrive after 16:00, when few can trade. The opening auction next morning is the first liquid chance; the gap takes part of the effect and the day takes more.
- **Origin:** as EV110.
- **Type · shape · horizon:** momentum · time series · days (next MOO, exit close to 5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** purchase filings accepted from 16:00 to 09:25; the gap estimate at 09:25.
- **Rule:** long MOO; exit MOC 3 sessions later. Sector hedge. Skip if the gap estimate exceeds +3% (already chased; test separately).
- **Variants:** exit MOC same day / 3 / 10 sessions; enter in the after-hours session by limit at the last price when accepted before 18:00; cross-sectional version: each morning long all names with purchase filings in the last 24 hours, weight by value ÷ cap. Expect the 3-10 session holds strongest; open-to-close alone small.
- **Costs:** about 15-20 a day; auctions: needs 5 bp.
- **Predictions:** +5 to +15 bp open to close on day one; +30 to +70 bp over 3 sessions; doubt it if the gap is followed by reversal.
- **Closest known effect:** insider-purchase drift.
- **Priority:** A — the bulk of insider information arrives this way and auctions make it cheap.

#### EV112 · `form4_cluster_buy` — the second and third insider
- **Thesis:** Several insiders buying within days is a stronger signal than one, and the cluster becomes visible at a precise moment: when the second or third filing is accepted.
- **Origin:** Jeng, Metrick and Zeckhauser (2003) and Alldredge and Cicero (2015) on clusters, from memory.
- **Type · shape · horizon:** momentum · time series · days (entry T+1 or next MOO, exit 3-10 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** purchase filings by distinct `owner_cik` on one issuer; the trigger is the filing that makes it ≥ 2 (main) or ≥ 3 distinct buyers within 10 sessions.
- **Rule:** at the trigger filing's T+1 (in session) or the next MOO: long; exit MOC 5 sessions later. Sector hedge.
- **Variants:** ≥ 2 / ≥ 3 buyers; at least one officer among them; total value ≥ $500k; exits 3 / 5 / 20 sessions. Expect three buyers including an officer strongest.
- **Costs:** 1-3 a day; needs 12 bp over 5 sessions.
- **Predictions:** +50 to +120 bp over 5 sessions; doubt it if clusters do no better than single filings.
- **Closest known effect:** cluster purchases.
- **Priority:** A — stronger signal, same clock.

#### EV113 · `form4_buy_after_drop` — insiders buying into a fall
- **Thesis:** A purchase after a sharp drop (a bad earnings reaction, a sell-off) says those who know most think the market overshot. Buyers have been scared off, so the correction is slow.
- **Origin:** adapted from Lakonishok and Lee (2001) and from "contrarian insiders" results (Rozeff and Zaman 1998), from memory.
- **Type · shape · horizon:** reversal · time series · days (entry T+1 or next MOO, exit 3-10 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** purchase filing at T; sector-adjusted return over the 10 sessions before `trans_date` ≤ −10% (daily), or an earnings reaction z ≤ −2 within the last 10 sessions.
- **Rule:** long at T+1 by E2 (MOO if overnight); exit MOC 5 sessions later. Sector hedge.
- **Variants:** drop 10% / 20%; CEO or CFO only; price at T still below the insider's average purchase price (EV118); exits 3 / 5 / 20 sessions. Expect CEO or CFO buys after earnings drops strongest.
- **Costs:** 2-4 a day; needs 15 bp.
- **Predictions:** +60 to +150 bp over 5 sessions; doubt it if these names keep falling (insiders early, as they often are).
- **Closest known effect:** contrarian insider purchases.
- **Priority:** A — two independent signals pointing the same way.

#### EV114 · `form4_nonroutine_csuite` — opportunistic buyers and top officers
- **Thesis:** Insiders who trade in the same month every year are routine; those without a pattern trade on views. The first purchase in years by a CEO or CFO is the purest case.
- **Origin:** Cohen, Malloy and Pomorski (2012, Decoding inside information, from memory).
- **Type · shape · horizon:** momentum · time series · days (entry T+1 or next MOO, exit 3-10 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** the owner's history from 2006 (trades known before T): routine if they bought in the same calendar month in each of the previous 3 years; first purchase = none in the previous 3 years; role from `officer_title` by a fixed keyword map (chief executive, CEO, chief financial, CFO, president, chair).
- **Rule:** non-routine purchase by a top officer: long at T+1 (MOO if overnight); exit MOC 5 sessions later. Sector hedge.
- **Variants:** first purchase in 3 / 5 years; value ≥ 10% of the officer's last reported direct holding (`shares_after` logic of the insider card); directors as the control. Expect first purchase by a CEO with a large increase in holding strongest.
- **Costs:** 1-3 a day; needs 12 bp.
- **Predictions:** +50 to +120 bp over 5 sessions; doubt it if routine and non-routine filings do not differ.
- **Closest known effect:** opportunistic insider trades.
- **Priority:** B — refines EV110-EV112; build is moderate.

#### EV115 · `form4_same_day_report` — the insider is buying right now
- **Thesis:** A Form 4 accepted on the transaction date itself, during the session, shows an insider who bought this morning and reported at once. Insiders with a programme to complete often keep buying that day and the next, adding demand in thin names.
- **Origin:** new.
- **Type · shape · horizon:** flow · time series · overnight (T+1 to close, next close)
- **Instruments and universe:** single stocks, ranks 500-2,000 (the insider's buying matters against volume).
- **Inputs and timing:** purchase filing with `trans_date` = the acceptance date (or the previous session) at T in session; shares bought ÷ the name's median daily volume.
- **Rule:** if shares bought ≥ 1% of median daily volume: long by E2 at T+1; exit MOC of the next session. Sector hedge.
- **Variants:** exit MOC same day / next MOC; a second same-day-report filing by the same owner within 5 sessions (a programme confirmed): hold 3 more sessions; buys ≥ 5% of daily volume. Expect confirmed programmes strongest.
- **Costs:** 1-2 a day; needs 20 bp.
- **Predictions:** +30 to +80 bp to the next close; doubt it if speed of reporting is unrelated to continued buying (check: frequency of another filing within 5 sessions).
- **Closest known effect:** none.
- **Priority:** B — a flow reading of a signal usually treated as information.

#### EV116 · `form4_ten_pct_accumulation` — a large holder keeps buying
- **Thesis:** Funds above 10% must report every purchase within two days. A string of such filings is a live record of an accumulation programme by a holder with conviction and size; each new filing says the programme is still running.
- **Origin:** new; related to Collin-Dufresne and Fos (2015, from memory).
- **Type · shape · horizon:** flow · time series · days (entry T+1 or next MOO, exit when filings stop or 10 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** purchase filings with `is_ten_pct` and not officer or director, by `owner_cik`; a programme = ≥ 2 such filings on one issuer within 10 sessions; shares bought ÷ median daily volume.
- **Rule:** at the second filing's T+1 (or next MOO): long; stay long while a new filing by the same owner arrives at least every 5 sessions; exit MOC 5 sessions after the last. Sector hedge.
- **Variants:** intensity ≥ 5% of daily volume per reported day; closed-end-fund and SPAC issuers excluded by SIC; mirror for 10% holders' sales programmes (short). Expect high-intensity purchase programmes strongest.
- **Costs:** about 1 new programme a day; needs 10 bp over a multi-day hold.
- **Predictions:** +50 to +150 bp over the programme; doubt it if returns during programmes equal the sector's.
- **Closest known effect:** blockholder accumulation.
- **Priority:** B — persistent, visible demand.

#### EV117 · `form4_large_sale` — large discretionary sales
- **Thesis:** Sales are mostly liquidity- and plan-driven and predict little. The exception: large sales outside a plan, by several top officers, after a run-up or shortly before a scheduled release. Their filing is a small negative shock that is under-weighted because sales are usually ignored.
- **Origin:** adapted from Cohen, Malloy and Pomorski (2012) and Jagolinzer (2009, on 10b5-1 plans), from memory.
- **Type · shape · horizon:** event · time series · days (entry T+1 or next MOO, exit 3-10 sessions)
- **Instruments and universe:** single stocks, L1000 (borrow).
- **Inputs and timing:** Form 4 with code `S`, no `plan_fn` (and `aff10b5one` false from April 2023), value ≥ $1M and ≥ 20% of the owner's direct holding before the sale; cluster = ≥ 2 such officers within 10 sessions.
- **Rule:** at the cluster's trigger filing T+1 (or next MOO): short; cover MOC 5 sessions later. Sector hedge.
- **Variants:** single sale ≥ 50% of holding; after a ≥ 30% run-up in 60 sessions; within 30 sessions before the expected earnings date; plan sales as the control. Expect clusters after a run-up strongest.
- **Costs:** 2-5 a day; needs 10 bp.
- **Predictions:** −20 to −50 bp over 5 sessions; doubt it if indistinguishable from plan sales.
- **Closest known effect:** opportunistic insider sales.
- **Priority:** C — sales are a weak signal; the filters may rescue a part.

#### EV118 · `form4_buy_below_cost` — the market offers a better price than the insider paid
- **Thesis:** When the filing arrives and the stock trades below the insider's own purchase price, a follower can buy more cheaply than the informed buyer did. That gap closes quickly.
- **Origin:** new.
- **Type · shape · horizon:** reversal · time series · days (entry T+1 or next MOO, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** purchase filing at T with a share-weighted `price` P_in (as traded; check no split between `trans_date` and T); the stock's last price at T.
- **Rule:** discount = price at T ÷ P_in − 1. If discount ≤ −2%: long by E2 at T+1 (MOO if overnight); exit when the price reaches P_in or MOC 5 sessions later. Sector hedge.
- **Variants:** discount −2% / −5% / −10%; premium group (price ≥ +5% above P_in: already chased) as the comparison; exits 3 / 5 / 10 sessions. Expect −5% or deeper strongest.
- **Costs:** 2-4 a day; needs 12 bp.
- **Predictions:** +50 to +120 bp over 5 sessions; ordered by discount; doubt it if the discount group does worse (the fall after the purchase was information).
- **Closest known effect:** none specific.
- **Priority:** B — simple, new conditioning of a known signal.

#### EV119 · `form4_late_filed` — purchases reported late
- **Thesis:** A purchase reported weeks late was made when the price was different; the market treats the filing as news although part of its content is old. Where the stock has risen a lot since the trade, a follower is late and the pop fades; where it has not, the signal is as good as new and less noticed.
- **Origin:** new; filing-delay literature (Brochet 2010 on post-SOX filings, from memory).
- **Type · shape · horizon:** event · time series · days (entry T+15 or next MOO, exit 1-5 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** purchase filings with `filed` − `trans_date` > 4 business days (about 5%); return since `trans_date`; first reaction at T+15.
- **Rule:** return since the trade ≥ +10% and first reaction ≥ +1 z: short the pop by E2 at T+15; cover MOC next session. Return since the trade within ±5%: long at T+1 as EV110. Sector hedge.
- **Variants:** lag > 4 / > 10 / > 30 business days; Form 5 purchases (annual catch-up); exits MOC / next MOC / 5 sessions. Expect the "not yet moved" long strongest.
- **Costs:** under 1 a day; needs 15 bp.
- **Predictions:** ±20 to ±60 bp; doubt it if late filings carry no reaction at all.
- **Closest known effect:** stale-information reactions.
- **Priority:** C — few events.

#### EV120 · `form4_industry_cluster` — insiders buying across an industry
- **Thesis:** When insiders at many firms in one industry buy in the same week, the signal is about the industry (they all see the same order books). Peers without insider buying share the news but not the attention.
- **Origin:** adapted from Seyhun (1988, aggregate insider trading) and from industry-level versions, from memory.
- **Type · shape · horizon:** lead-lag · cross-sectional · days (15:30 decision, MOC entry, exit 5-10 sessions)
- **Instruments and universe:** industry baskets (2-digit SIC with ≥ 15 members) or the mapped sector ETF against SPY.
- **Inputs and timing:** purchase filings public by 15:30, trailing 5 sessions, per industry: the share of member firms with a purchase filing, against the industry's own 2-year history.
- **Rule:** at 15:30, industries whose share is above their 95th percentile: long the industry's members without insider buying (equal weight) or the mapped ETF, MOC; exit MOC 10 sessions later. Hedge SPY.
- **Variants:** ETF only (KRE and KBE for banks, XBI for biotech, XOP and OIH for energy are natural); exits 5 / 10 / 20 sessions; market-wide version on SPY and IWM. Expect industry ETFs after sector sell-offs strongest.
- **Costs:** a few signals a month; ETFs nearly free; needs 5 bp.
- **Predictions:** +50 to +150 bp over 10 sessions; doubt it if industry clusters only follow sell-offs and add nothing to a plain reversal signal.
- **Closest known effect:** aggregate insider buying predicts market returns.
- **Priority:** C — slow; included because the trigger is ours and the ETF trade is cheap.

---

## F. Analyst actions

Parsed from Benzinga headlines (`action`, `pt_dir`, `pt_new`, `broker`, publication time). 61% of items are published before 09:30 and 35% in session. Notes reach brokers' clients before the newsroom writes them up, so T is late by construction; every block states how it copes. Deduplicate on (security, broker, session). All of this assumes the rebuild of the parsed table through 2023.

#### EV121 · `analyst_change_in_session` — rating changes published during trading
- **Thesis:** A rating change is news to most investors when it is reported, even if clients had it earlier. For changes that appear in session, the price continues in the direction of the change for hours as non-clients react.
- **Origin:** Kim, Lin and Slovin (1997) and Bradley, Clarke, Lee and Ornthanalai (2014, intraday evidence and time-stamp delays), from memory.
- **Type · shape · horizon:** momentum · time series · intraday (5 min to close, next close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** upgrades and downgrades (`action` ±1) with `ny` in 09:35-15:30; AR(open, T) as the staleness check.
- **Rule:** at T+5: if the stock's AR(previous close, T) already exceeds 2 z in the item's direction, mark stale (see EV134). Otherwise, if AR(T−1, T+5) has the item's sign, enter E2 with it; exit MOC. Sector hedge.
- **Variants:** no confirmation; exits T+60 / MOC / next MOC; downgrades only; brokers of EV126. Expect fresh downgrades to next MOC strongest.
- **Costs:** 5-15 a day; needs 8 bp.
- **Predictions:** +15 to +40 bp; doubt it if fresh and stale items look alike (then T is too late to matter).
- **Closest known effect:** intraday reaction to recommendations.
- **Priority:** B — sound, but the timestamp is the weak point.

#### EV122 · `analyst_change_preopen_continuation` — pre-open changes, from the open onward
- **Thesis:** Most rating changes are known before the open and gap the stock. Womack-style drift says the gap is not the end: the change keeps working for days, and within the first day the open-to-close move continues the gap.
- **Origin:** Womack (1996) and Green (2006, The value of client access to analyst recommendations), from memory.
- **Type · shape · horizon:** momentum · cross-sectional · intraday (open or 09:45 to close)
- **Instruments and universe:** long upgrades, short downgrades, L1000, sector-neutral.
- **Inputs and timing:** `action` ±1 items published from the previous 16:00 to 09:25; the gap.
- **Rule:** enter MOO: long upgrades, short downgrades, where the gap agrees in sign with the item (the market accepts it); exit MOC. Equal weight; sector hedge. Earnings-day items excluded (EV80 handles them).
- **Variants:** 09:45 entry by E2 after the opening chase; exit 11:00 / MOC / 3 sessions (see EV131); gap disagreeing with the item as a separate group. Expect downgrades, MOC exit, strongest.
- **Costs:** 10-25 names a day; auctions: needs 5 bp.
- **Predictions:** +10 to +25 bp open to close for downgrades; upgrades less (see EV132); doubt it if open-to-close is zero or negative for both.
- **Closest known effect:** recommendation drift.
- **Priority:** A — frequent, auction-traded, long-documented.

#### EV123 · `analyst_small_gap_underreaction` — a rating change the open ignored
- **Thesis:** Across a morning's rating changes, some gap 5% and some not at all. Where the gap is small for the kind of change (a top broker, a two-notch move, a large target change), the open has not priced it and the day does.
- **Origin:** adapted from Loh and Stulz (2011, influential recommendation changes, from memory).
- **Type · shape · horizon:** relative value · cross-sectional · intraday (open to close)
- **Instruments and universe:** the morning's `action` ±1 names, L1000.
- **Inputs and timing:** pre-open items; expected gap from a pooled model fitted on prior years only: broker influence (EV126), target change in %, firm size, number of brokers acting; the actual gap at 09:25 or the open.
- **Rule:** shortfall = expected gap − actual gap, signed by the item. Top half by shortfall: enter MOO (or 09:35 by E2) with the item; exit MOC. Bottom half (gap overshot): the comparison; variant fades it. Sector hedge.
- **Variants:** exit 11:00 / MOC / next MOC; without a model: |gap| below 0.5% against above 3%; pre-market participation of EV12 as an extra condition. Expect low-participation, small-gap downgrades strongest.
- **Costs:** 5-15 a day; needs 6-8 bp.
- **Predictions:** +15 to +35 bp for the shortfall half; doubt it if small gaps simply mean uninformative changes.
- **Closest known effect:** influential recommendations.
- **Priority:** B — the question "is it priced?" asked of analyst news.

#### EV124 · `analyst_action_vs_recent_move` — piling on, and standing against
- **Thesis:** A downgrade after the stock has already fallen hard is a confession, not news; its extra move is retail and stop-driven and tends to bounce. An upgrade into a fall, or a downgrade into a rally, takes conviction and is informative.
- **Origin:** adapted from Altinkilic and Hansen (2009) and Jegadeesh, Kim, Krische and Lee (2004), from memory.
- **Type · shape · horizon:** reversal · time series · days (open or T+5 entry, exit close to 3 sessions)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** `action` ±1 at T; prior 5-session sector-adjusted return R5 (daily, through the previous close).
- **Rule:** piling on (downgrade with R5 ≤ −8%, or upgrade with R5 ≥ +8%): at 09:45 (pre-open items) or T+15, enter E2 **against** the item if the stock has moved a further 1 z in the item's direction; exit MOC. Standing against (upgrade with R5 ≤ −8%, downgrade with R5 ≥ +8%): enter **with** the item at MOO or T+5; exit MOC 3 sessions later. Sector hedge.
- **Variants:** R5 thresholds 5% / 8% / 15%; R1 (yesterday alone) instead; exits MOC / 3 sessions; several brokers piling on the same morning. Expect "standing against" over 3 sessions strongest; the piling-on bounce is the riskier half.
- **Costs:** 5-15 a day; needs 8 bp.
- **Predictions:** standing against: +30 to +70 bp over 3 sessions; piling on bounce: +10 to +30 bp intraday; doubt it if piled-on names keep falling.
- **Closest known effect:** recommendations that piggyback on news carry no information.
- **Priority:** A — separates informative from redundant analyst news with data we have.

#### EV125 · `analyst_multi_broker_cluster` — several brokers act the same morning
- **Thesis:** When three brokers change ratings or targets on a name the same morning without an earnings release, something happened (an investor day, a pre-announcement, a sector call). The agreement is a strong signal, and it is assembled only by someone watching all brokers at once.
- **Origin:** new.
- **Type · shape · horizon:** momentum · time series · days (open or trigger + 5 min, exit close to 3 sessions)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** parsed items by distinct `broker` on one name since the previous close; net direction = Σ sign(`action` ±1, else `pt_dir`).
- **Rule:** trigger when the third distinct broker's same-direction item is published (often pre-open → MOO; in session → trigger + 5 minutes). Enter with the net direction; exit next MOC. Sector hedge. Exclude the 2 sessions after an earnings release.
- **Variants:** 2 / 3 / 4 brokers; rating changes only against target changes included; exits MOC / next MOC / 3 sessions. Expect ≥ 3 brokers with at least one rating change strongest.
- **Costs:** 3-8 a day; needs 8 bp.
- **Predictions:** +20 to +50 bp to the next close; doubt it if clusters outside earnings windows are rare enough to be noise.
- **Closest known effect:** consensus revisions and returns (Stickel 1991; Gleason and Lee 2003, from memory).
- **Priority:** B — clean idea; count depends on Benzinga's coverage.

#### EV126 · `analyst_broker_influence` — brokers whose calls have moved prices before
- **Thesis:** Brokers differ: some move stocks and their calls stick; others are ignored or fade. A broker's past record of day-0 impact and day-1-to-3 continuation predicts how its next call will behave.
- **Origin:** adapted from Loh and Stulz (2011) and Mikhail, Walther and Willis (2004), from memory.
- **Type · shape · horizon:** momentum · cross-sectional · days (open or T+5 entry, exit close to 3 sessions)
- **Instruments and universe:** single stocks, L1000; from 2014 (two years of broker history from 2012; 2010-2011 items extend it).
- **Inputs and timing:** for each `broker` key, over its `action` ±1 items known before T in the trailing 3 years (≥ 30 items): mean signed day-0 AR (impact) and mean signed AR from the day-0 close to day 3 (stickiness). Broker keys are approximate (8-letter collisions): a caveat.
- **Rule:** for a new `action` ±1 item by a broker in the top tercile of stickiness: enter with the item at MOO or T+5; exit MOC 3 sessions later. Bottom tercile: no trade, or the fade variant at the day-0 close. Sector hedge.
- **Variants:** rank brokers on impact instead; broker × sector records; exits MOC / 3 / 5 sessions. Expect stickiness ranking with 3-session exit strongest.
- **Costs:** 5-10 a day; needs 8 bp.
- **Predictions:** +20 to +50 bp spread between top and bottom terciles over 3 sessions; doubt it if broker records do not persist out of sample.
- **Closest known effect:** analyst and broker reputation effects.
- **Priority:** B — persistent skill differences are plausible; the key collisions add noise.

#### EV127 · `analyst_target_change_rank` — the day's price-target changes, ranked
- **Thesis:** Target changes are the most frequent analyst item (maintain-with-new-target is 57-80% of items in 2020-2023). Each is small, but a daily cross-section of the largest raises against the largest cuts is a broad, diversified revision signal.
- **Origin:** Brav and Lehavy (2003) and Asquith, Mikhail and Au (2005), from memory.
- **Type · shape · horizon:** relative value · cross-sectional · days (09:35 or MOC entry, exit close to 3 sessions)
- **Instruments and universe:** long-short, L1000, sector-neutral; outside the 2 sessions after earnings (echo).
- **Inputs and timing:** items since the previous 15:30 with `pt_new`; change = `pt_new` ÷ the same broker's previous split-adjusted `pt_new` on the name − 1 (the broker-history method of the analyst card; the teaser parse is a variant from 2022).
- **Rule:** at 09:30 average the change across brokers per name; rank; long the top quintile, short the bottom at 09:35 by E2 (or MOO); exit MOC. Equal weight; sector-neutral. Second book at 15:30 including in-session items: MOC entry, exit next MOC.
- **Variants:** change against the stock's own return since the broker's previous target (a target that merely follows the price is no news): revision surprise = target change − price change; exits MOC / next MOC / 3 sessions. Expect revision surprise over 3 sessions strongest.
- **Costs:** 20-60 names a day in 2020-2023, fewer before; auction variants: needs 5 bp.
- **Predictions:** +5 to +15 bp per name-day; doubt it if raw target changes only mirror past returns (then only the surprise variant can work).
- **Closest known effect:** target-price revision drift.
- **Priority:** B — broad and frequent; thin before 2018.

#### EV128 · `analyst_target_crosses_price` — a "buy" with a target below the price
- **Thesis:** A broker that keeps its rating but sets a target below the current price has downgraded in all but name; a target raised far above a price that has not moved is an upgrade in all but name. The label hides the content from screens that read ratings.
- **Origin:** new.
- **Type · shape · horizon:** event · time series · days (open or T+5 entry, exit close to 3 sessions)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** items with `action` 0 or null and a `pt_new` at T; the previous close; the broker's previous target (split-adjusted).
- **Rule:** implied upside = `pt_new` ÷ previous close − 1. Hidden downgrade: upside ≤ −5% after having been ≥ 0 at the broker's previous target → short. Hidden upgrade: upside ≥ +40% and the target raised ≥ 15% → long. Enter MOO or T+5; exit MOC 3 sessions later. Sector hedge.
- **Variants:** thresholds; rating level from the rebuilt parser (a buy with negative upside is the sharpest case); exits MOC / 3 sessions. Expect buy-rated negative-upside cases strongest.
- **Costs:** 2-6 a day; needs 8 bp.
- **Predictions:** −20 to −50 bp (hidden downgrades), +10 to +30 bp (hidden upgrades) over 3 sessions; doubt it if negative-upside targets simply lag a rally and mean nothing.
- **Closest known effect:** target-implied return signals (Da and Schaumburg 2011, from memory).
- **Priority:** B — easy to compute, likely under-used.

#### EV129 · `analyst_initiation` — coverage begins
- **Thesis:** An initiation widens the investor base (Merton's recognition effect) and is usually positive. For names with few brokers, a new one matters more; batch initiations across a sector matter less per name.
- **Origin:** Irvine (2003) and Demiroglu and Ryngaert (2010, the first analyst coverage of neglected stocks), from memory.
- **Type · shape · horizon:** momentum · time series · days (open or T+5 entry, exit close to 5 sessions)
- **Instruments and universe:** single stocks, ranks 300-2,000.
- **Inputs and timing:** `action` = 2 items at T; the name's distinct-broker count over the past year; the broker's initiations that day (batch size); rating level after the rebuild.
- **Rule:** names with ≤ 3 brokers in the past year and batch size ≤ 3: long at MOO or T+5 (if the rating level is known: buy → long, sell → short, hold → none); exit MOC 3 sessions later. Sector hedge.
- **Variants:** exits MOC / 3 / 5 sessions; batches ≥ 5 as the control; resumptions after an offering quiet period excluded (they cluster 25 days after deals). Expect buy initiations on thinly covered names strongest.
- **Costs:** 3-8 a day; needs 15 bp.
- **Predictions:** +20 to +60 bp over 3 sessions; doubt it if initiations on thin names do not beat batches.
- **Closest known effect:** initiation returns.
- **Priority:** B — fits the small half of the universe.

#### EV130 · `analyst_bellwether_peer_spill` — a call on one name moves its closest peers
- **Thesis:** A downgrade of an industry leader usually rests on an industry argument. Peers move with a lag because the note is about someone else.
- **Origin:** adapted from Kadan, Madureira, Wang and Zach (2012, analysts' industry expertise, from memory).
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (open or T+10 to close)
- **Instruments and universe:** the 3-5 closest peers (competitor graph, text similarity) of a top-3-by-cap name in its 4-digit SIC; L1000.
- **Inputs and timing:** `action` ±1 on the leader at T with the leader's reaction |z| ≥ 2; peers with no item of their own.
- **Rule:** at 09:35 (pre-open items) or T+10: peers that have moved less than a third of the leader's z are entered by E2 in the item's direction; exit MOC. Sector hedge.
- **Variants:** downgrades only; exit T+90 / MOC / next MOC; the same broker covers the peer (it will likely follow with a change: hold 3 sessions). Expect downgrades with shared-broker peers strongest.
- **Costs:** 5-15 a day; needs 8 bp.
- **Predictions:** +10 to +25 bp; doubt it if peers have fully moved by the open.
- **Closest known effect:** shared-analyst momentum (Ali and Hirshleifer 2020, monthly, from memory). New: the event-day lag.
- **Priority:** B — overlaps the `leadlag` lens but is triggered by a timestamped event.

#### EV131 · `analyst_multi_day_drift` — rating changes, held for days from the first close
- **Thesis:** Recommendation drift lasts weeks. The first day's close is a liquid, cheap entry, and the first day's price action says whether the market agrees.
- **Origin:** Womack (1996) and Barber, Lehavy, McNichols and Trueman (2001), from memory.
- **Type · shape · horizon:** momentum · cross-sectional · days (MOC day 0, exit 3-10 sessions)
- **Instruments and universe:** long-short, L1000, sector-neutral.
- **Inputs and timing:** `action` ±1 items public by 15:30; day-0 AR(previous close, 15:30).
- **Rule:** at 15:30: long upgrades and short downgrades whose day-0 AR agrees with the item and has not been more than half reversed from the day's extreme; MOC; exit MOC 5 sessions later. Equal weight.
- **Variants:** exits next MOO / 3 / 5 / 10 sessions; all items regardless of day-0 behaviour; weight by broker stickiness (EV126). Expect confirmed downgrades over 5 sessions strongest.
- **Costs:** 10-25 a day; auctions: needs 5 bp over 5 sessions.
- **Predictions:** +20 to +50 bp over 5 sessions; doubt it if the drift is confined to the small half or to 2012-2015.
- **Closest known effect:** recommendation drift. New: the 15:30 confirmation.
- **Priority:** B — reliable literature, auction execution; a daily-horizon cousin.

#### EV132 · `analyst_upgrade_open_overshoot` — upgrades of popular names open too high
- **Thesis:** An upgrade of a well-followed stock is headline news for retail traders, who buy at the open; the auction clears above where institutions are willing to pay, and the price slips back through the morning.
- **Origin:** adapted from Berkman et al. (2012) and Busse and Green (2002), from memory; opposite in sign to EV122 for this subset.
- **Type · shape · horizon:** reversal · time series · intraday (open to 11:00)
- **Instruments and universe:** single stocks in the top third of retail volume share and of news count, L1000.
- **Inputs and timing:** pre-open upgrades or initiations with a gap ≥ +2% at 09:25.
- **Rule:** short MOO; cover 11:00 by E2. Sector hedge. The mirror (downgrade, gap ≤ −2%, long MOO) is run as a test of symmetry and is expected to be weaker.
- **Variants:** cover 10:00 / 11:00 / MOC; gap +2% / +4%; all names against retail-heavy only. Expect retail-heavy names with a gap above 4%, cover at 11:00, strongest.
- **Costs:** 2-6 a day; MOO in, one crossing out: about 5 bp; needs 10 bp.
- **Predictions:** +10 to +30 bp; in direct conflict with EV122 on this subset, which is the reason to run both; doubt it if retail-heavy upgrades continue up.
- **Closest known effect:** attention-driven opening price pressure.
- **Priority:** B — a well-defined disagreement with EV122 worth settling.

#### EV133 · `analyst_sell_rating` — rare negative ratings
- **Thesis:** Sell and underweight ratings are rare because they cost the broker access. When one appears, by a downgrade to sell or an initiation at sell, the analyst is sure. The information content is higher than for the common hold-to-buy shuffle.
- **Origin:** Barber, Lehavy, McNichols and Trueman (2006) on rating distributions, from memory.
- **Type · shape · horizon:** event · time series · days (open or T+5 entry, exit 3-10 sessions)
- **Instruments and universe:** single stocks, L1000 (borrow).
- **Inputs and timing:** the rating level from the rebuilt parser (buy, hold, sell) at T; `action` −1 to sell, or `action` 2 at sell.
- **Rule:** short at MOO or T+5; cover MOC 5 sessions later. Sector hedge. Mirror: upgrades from sell (the analyst gives up a bearish view) → long.
- **Variants:** exits 3 / 5 / 10 sessions; brokers whose share of sell ratings is below 5% (the rarest); after a run-up. Expect downgrades to sell by brokers that rarely do it strongest.
- **Costs:** 1-3 a day; needs 8 bp.
- **Predictions:** −40 to −100 bp over 5 sessions; doubt it if no different from ordinary downgrades.
- **Closest known effect:** asymmetric information in sell ratings.
- **Priority:** B — waits on the rebuilt parser's rating level.

#### EV134 · `analyst_stale_stamp_fade` — the report of a call the market already traded
- **Thesis:** When a rating change is written up at 11:00 but the stock gapped on it at 09:30, the article is a recap. Readers who take it for news push the price a little further; that last push reverses.
- **Origin:** new; the analyst counterpart of EV3, motivated by Bradley et al. (2014, from memory).
- **Type · shape · horizon:** reversal · time series · intraday (T+10 to close)
- **Instruments and universe:** single stocks, all ranks; retail-heavy names main.
- **Inputs and timing:** `action` ±1 items in session at T with AR(previous close, T) ≥ 2 z in the item's direction and no earlier item on the name that day (the first report, but late).
- **Rule:** at T+10, if AR(T, T+10) extended the move by ≥ 0.5 z, enter E2 against; exit MOC. Sector hedge.
- **Variants:** exit T+60 / MOC; no extension required; T after 11:00 only (latest reports). Expect the extension-then-fade in retail-heavy names strongest.
- **Costs:** 3-8 a day; needs 10 bp.
- **Predictions:** +5 to +20 bp; doubt it if nothing happens at T (the cleanest evidence that analyst timestamps in session are mostly stale, which would also demote EV121).
- **Closest known effect:** stale news.
- **Priority:** C — mainly a diagnostic for the analyst timestamps.

---

## G. Macro releases

Release times come from `releases.parquet` and `fomc.parquet`. Headline days must be told apart from FRED's extra publication rows (the macro card's caveat): use the monthly schedule pattern, or require a pre-market TLT or SPY volume burst at 08:30 as confirmation. We have no consensus forecasts, so a "surprise" is the market's own first reaction (TLT, SPY in the first minutes), which is known within minutes and is what the rules below use. SPY, QQQ, IWM and TLT trade pre-market, so 08:30 reactions are observable in their bars.

#### EV135 · `fomc_pre_announcement_drift` — the hours before the FOMC statement
- **Thesis:** Equities have earned unusually high returns in the 24 hours before scheduled FOMC statements, with no reversal after.
- **Origin:** Lucca and Moench (2015, *checked*).
- **Type · shape · horizon:** calendar · time series · overnight (previous MOC to 13:55 on the statement day)
- **Instruments and universe:** SPY (main), QQQ, IWM; a high-beta stock basket against a low-beta basket as a variant.
- **Inputs and timing:** scheduled meetings from `fomc.parquet` (dates known months ahead; drop unscheduled statements, which have no advance date); statement time (14:00; 12:30 or 14:15 in 2012).
- **Rule:** buy SPY at the MOC of the session before the statement; sell by a 3-minute VWAP ending 5 minutes before the statement. No hedge.
- **Variants:** enter at the statement day's MOO (intraday leg only); enter at 14:00 the day before (the paper's 24 hours); meetings with a press conference only (`sep` before 2019, all from 2019); condition on VIX above its 1-year median. Expect the close-to-13:55 window strongest; the effect is known to have weakened after 2015.
- **Costs:** 8 trades a year; under 1 bp; needs 2 bp.
- **Predictions:** +10 to +30 bp per event over 2012-2023 (the paper's sample gave more); doubt it if the 2016-2023 mean is zero.
- **Closest known effect:** itself.
- **Priority:** B — famous, cheap, eight events a year, possibly decayed.

#### EV136 · `fomc_statement_presser_reversal` — the statement move and the press conference
- **Thesis:** The first move after the statement is made by algorithms parsing the text; the press conference at 14:30 is where the Chair explains it, and markets often undo the first reading. The larger the first move, the more there is to undo.
- **Origin:** new as a rule; press-conference attention and price effects in Boguth, Grégoire and Martineau (2019, from memory).
- **Type · shape · horizon:** reversal · time series · intraday (14:30 to close)
- **Instruments and universe:** SPY, QQQ, IWM, TLT, GLD, KRE, XLU.
- **Inputs and timing:** statement at 14:00; bars 13:55-14:30; press-conference meetings (quarterly with `sep` 2012-2018, every meeting from 2019).
- **Rule:** r1 = SPY return 13:59 → 14:28. If |r1| ≥ 1.5 of SPY's own 30-minute σ: at 14:30 enter by E2 against r1; exit MOC. Same for TLT on its own r1.
- **Variants:** with r1 instead (continuation); exit 15:15 / MOC / next MOO; non-press-conference meetings as the control; entry 14:45 after the opening remarks. Expect fade to 15:15 in press-conference meetings; treat the sign as open.
- **Costs:** 4-8 trades a year; needs 3 bp.
- **Predictions:** +10 to +40 bp per event; doubt it if signs are random by year (only about 70 events in the window).
- **Closest known effect:** none firmly published before 2024 that we know of.
- **Priority:** C — small sample; kept because the mechanism is specific and the trade nearly free.

#### EV137 · `fomc_close_and_next_day` — the last half hour and the day after
- **Thesis:** After the press conference, slower money (asset allocators, overseas investors) acts on the decision into the close and overnight; the direction from 14:00 to 15:30 continues.
- **Origin:** adapted from Gao, Han, Li and Zhou (2018), who find intraday momentum stronger on macro-news days (from memory).
- **Type · shape · horizon:** momentum · time series · overnight (15:30 to close, next open, next close)
- **Instruments and universe:** SPY, QQQ, IWM, TLT, sector ETFs.
- **Inputs and timing:** return from 13:59 to 15:30 on statement days.
- **Rule:** at 15:30, if |r(13:59, 15:30)| ≥ 1 own-σ for that window, enter by E2 with it; exit half MOC, half next MOC.
- **Variants:** exit MOC / next MOO / next MOC; cross-section of the 16 sector ETFs ranked on the same window (long top 4, short bottom 4, to the next MOC); minutes days. Expect the sector cross-section to the next close strongest.
- **Costs:** 8 a year; needs 3 bp.
- **Predictions:** +10 to +30 bp; doubt it if the day after FOMC reverses on average (a known alternative reading).
- **Closest known effect:** market intraday momentum.
- **Priority:** C — small sample; cheap.

#### EV138 · `fomc_rate_sensitive_lag` — rate-sensitive stocks catch up with the bond move
- **Thesis:** TLT and the index reprice within seconds of the statement. Individual rate-sensitive stocks (banks, utilities, homebuilders, real-estate-linked names, gold miners, long-duration growth) are repriced by slower relative-value traders over the next hour.
- **Origin:** new; event-timed version of rate-beta lead-lag.
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (14:10 to close)
- **Instruments and universe:** stocks in the top and bottom deciles of TLT beta (from 120 daily returns, market-adjusted, known the previous session), L1000; and KRE, XLU, IYR, XHB, ITB, GDX against SPY.
- **Inputs and timing:** TLT's return 13:59 → 14:10 (z ≥ 2); each stock's AR over the same minutes.
- **Rule:** at 14:10, expected move = stock's TLT beta × TLT move. Gap = expected − actual AR. Long the top quintile of gap, short the bottom, within the high-|beta| set, by E2; exit MOC. Beta-neutral to SPY and TLT.
- **Variants:** exit 15:00 / MOC / next MOC; entry 14:05 / 14:10 / 14:35 (after the press conference starts); the same rule at 08:30 releases with a 09:35 entry (EV139). Expect entry at 14:10 with MOC exit strongest in L300-1000.
- **Costs:** about 100 names, 8 times a year; needs 8 bp.
- **Predictions:** +10 to +30 bp per name; doubt it if the gap is unrelated to later returns.
- **Closest known effect:** cross-asset lead-lag. New: at the moment the bond market is shocked.
- **Priority:** B — few days, many names per day.

#### EV139 · `macro_0830_open_digest` — stocks at the open after an 08:30 release
- **Thesis:** CPI, payrolls and similar releases move index futures and bonds an hour before the open. Single stocks open by auction, where each price is set with little cross-asset arbitrage. The auction under-adjusts for each stock's exposure to the rate and index moves, and the correction comes in the first hour.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (09:35 to 10:30 or close)
- **Instruments and universe:** long-short, L1000, sector-neutral.
- **Inputs and timing:** headline 08:30 release days (CPI, Employment Situation, PPI, retail sales, GDP); SPY and TLT returns from 08:29 to 09:30 (pre-market bars); each stock's SPY and TLT betas (daily, prior session) and its opening gap; no firm event overnight.
- **Rule:** on days when the TLT or SPY pre-market move since 08:29 exceeds 1.5 of its own σ for that window: expected gap = β_SPY × SPY move + β_TLT × TLT move (measured from the previous close for all). Residual = actual gap − expected. At 09:35, short the top quintile of residual and buy the bottom by E2; exit 10:30. Equal weight, sector-neutral.
- **Variants:** exit 10:00 / 10:30 / MOC; MOO entry using 09:25 prices; all days as the control (is this special to macro days?); add a GLD beta. Expect macro days to beat ordinary days, exit 10:30.
- **Costs:** about 400 names on 40-60 days a year; early-session crossing: about 9 bp round trip in L300; needs 15 bp; lever: MOO entry and L300 only.
- **Predictions:** +10 to +25 bp per name; doubt it if the residual gap continues (then it is stock-specific news, not under-adjustment).
- **Closest known effect:** opening-gap reversal. New: the gap is split into a macro-implied part and a residual on days when the macro part is large.
- **Priority:** B — expensive time of day, but many names per day.

#### EV140 · `macro_0830_premarket_overshoot` — the index's pre-market reaction and the first half hour
- **Thesis:** The first reaction to a data release is made in thin pre-market trading. When the cash session opens, real money either endorses it or fades it. Large pre-market moves on data tend to be partly reversed in the first 30-60 minutes, and the afternoon then follows the morning's net direction.
- **Origin:** new; related to "price drift before and after macro news" studies (Kurov, Sancetta, Strasser and Wolfe 2019, from memory).
- **Type · shape · horizon:** reversal · time series · intraday (open to 10:30)
- **Instruments and universe:** SPY, QQQ, IWM, TLT, GLD.
- **Inputs and timing:** headline 08:30 release days; r_pre = return 08:29 → 09:29 from pre-market bars.
- **Rule:** if |r_pre| ≥ 2 of the instrument's own σ for that window on release days: enter MOO against r_pre; exit 10:30 by a 3-minute VWAP. Second leg (EV142): at 15:30 follow the sign of the return from the previous close to 15:30.
- **Variants:** with r_pre (continuation); exit 10:00 / 10:30 / 12:00; CPI and payrolls only; 2022-2023 against earlier years (data mattered more). Expect payrolls days, fade to 10:30; sign uncertain.
- **Costs:** 20-40 trades a year per instrument; under 1.5 bp; needs 3 bp.
- **Predictions:** +5 to +20 bp; doubt it if the sign differs between CPI and payrolls with no story.
- **Closest known effect:** opening reversal of overnight index moves.
- **Priority:** C — sign unclear in advance; very cheap to run.

#### EV141 · `macro_day_beta_premium` — high-beta stocks on announcement days
- **Thesis:** On scheduled macro announcement days the market's premium is much higher than on other days, and beta is priced: high-beta stocks earn more than low-beta ones, which is not true on ordinary days.
- **Origin:** Savor and Wilson (2013, 2014, Asset pricing: a tale of two days), from memory.
- **Type · shape · horizon:** calendar · cross-sectional · overnight (previous MOC to announcement-day MOC)
- **Instruments and universe:** long top-quintile beta, short bottom-quintile, L1000, dollar-neutral (so net long beta); and SPY alone.
- **Inputs and timing:** scheduled days: Employment Situation, CPI, PPI, FOMC statement (dates known in advance); betas from daily returns.
- **Rule:** at 15:30 the session before: long high-beta, short low-beta, MOC; exit at the announcement day's MOC.
- **Variants:** MOO-to-MOC on the day (does the premium come overnight, through the 08:30 print, or in session?); SPY only; IWM against SPY; FOMC days only. Expect the overnight leg to hold most of it for 08:30 releases and the session leg for FOMC.
- **Costs:** about 40 days a year, about 400 names; auctions: 2-3 bp; needs 5 bp.
- **Predictions:** +10 to +30 bp per day for the beta spread; doubt it if the spread is flat in 2012-2023.
- **Closest known effect:** itself; the overnight-against-session split is the addition.
- **Priority:** B — strong published result; the within-day split is new information for other theses.

#### EV142 · `macro_day_intraday_momentum` — first half hour predicts the last, more so on release days
- **Thesis:** On days with macro news, the morning's move reflects information that late-informed and hedging traders act on near the close.
- **Origin:** Gao, Han, Li and Zhou (2018) and Baltussen, Da, Lammers and Martens (2021), from memory; the `timeseries` lens owns the general effect.
- **Type · shape · horizon:** momentum · time series · intraday (15:30 to close)
- **Instruments and universe:** SPY, QQQ, IWM, sector ETFs.
- **Inputs and timing:** release days (08:30 or 10:00 headline releases, FOMC); r_am = previous close → 10:00; r_mid = 10:00 → 15:30.
- **Rule:** at 15:30 enter with sign(r_am) if |r_am| ≥ 1 σ, by a 3-minute VWAP; exit MOC. Compare release days with other days.
- **Variants:** signal = previous close → 15:30; require sign(r_mid) = sign(r_am); exit next MOO. Expect release days about twice as strong as others.
- **Costs:** 60-80 days a year; needs 2 bp.
- **Predictions:** +3 to +10 bp per day; doubt it if release days are no different.
- **Closest known effect:** market intraday momentum.
- **Priority:** C — owned elsewhere; listed for the release-day conditioning.

#### EV143 · `macro_1000_release_sector` — 10:00 releases and the sectors they speak to
- **Thesis:** Housing data speaks to homebuilders, consumer sentiment to retailers, JOLTS to rates. The matched industry ETF reacts at 10:00; its member stocks follow over the next half hour because few traders watch a 10:00 housing print for each small builder.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (10:05 to 11:00 or close)
- **Instruments and universe:** pairs: new and existing home sales, housing starts and permits (08:30) → XHB, ITB and SIC 1500s builders and building products; retail sales (08:30) and consumer sentiment (10:00) → XRT, XLY and retailers; durable goods → XLI; all against SPY.
- **Inputs and timing:** the release at 10:00 (or 08:30, then the open is time zero); the matched ETF's AR(09:59, 10:05).
- **Rule:** if the matched ETF's |z| over 09:59 → 10:05 is ≥ 2.5: buy (sell) the member stocks whose AR over the same minutes is under a third of beta × ETF move, by E2 at 10:05; exit 11:00. Hedge with the ETF.
- **Variants:** trade the ETF itself against SPY to the close; exit 10:30 / 11:00 / MOC; 08:30 releases with a 09:35 entry. Expect laggard stocks to 11:00 strongest.
- **Costs:** 2-4 days a month, 10-30 names; needs 8 bp.
- **Predictions:** +10 to +25 bp; doubt it if the ETF itself shows no reaction at 10:00 on most release days (then the releases are not news for the sector).
- **Closest known effect:** industry lead-lag. New: tied to the sector's own data release.
- **Priority:** B — specific, testable, few have matched releases to industries intraday.

#### EV144 · `oil_inventory_energy_lag` — the weekly petroleum report
- **Thesis:** The EIA weekly petroleum status report (Wednesdays 10:30; a day later after a Monday holiday) moves crude at once. Energy equities, above all small producers and service firms, follow with a lag.
- **Origin:** new; inventory-announcement studies in futures (from memory).
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (10:35 to 12:00 or close)
- **Instruments and universe:** USO (the signal); XLE, XOP, OIH and energy stocks (SIC 1311, 1381-1389, 2911) with oil betas; refiners and airlines as negative-beta names.
- **Inputs and timing:** the report time by rule (a calendar we must build: Wednesday 10:30 ET, shifted by federal holidays; not in our release table as far as the card shows: see open questions); USO return 10:29 → 10:35.
- **Rule:** if USO's |z| over those minutes is ≥ 2.5: at 10:35 buy (sell) energy names whose AR is under a third of oil beta × USO move, by E2; exit 12:00. Hedge with XLE.
- **Variants:** XOP and OIH against XLE (ETF-only); exit 11:15 / 12:00 / MOC; airlines mirrored; OPEC meeting days as an extension (dates would need collecting). Expect small producers to 12:00 strongest.
- **Costs:** up to 52 days a year, about half with a large enough move; needs 8 bp.
- **Predictions:** +10 to +30 bp; doubt it if USO's own move reverses within the hour (then there is nothing to follow).
- **Closest known effect:** commodity-to-equity lead-lag.
- **Priority:** B — weekly, scheduled, clear transmission.

#### EV145 · `gold_miners_macro_lag` — miners behind gold on data and Fed days
- **Thesis:** Gold reprices instantly on real-rate news (CPI, payrolls, FOMC). GDX and individual miners are equities with operating leverage to gold; they adjust over the following minutes to hours.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · time series · intraday (5 min after the release to close)
- **Instruments and universe:** GLD (signal), GDX and gold-mining stocks (SIC 1040s) in the universe.
- **Inputs and timing:** 08:30 releases (signal window 08:29 → 09:30, entry at the open) and FOMC (13:59 → 14:10); GDX's and each miner's beta to GLD (daily).
- **Rule:** if GLD's |z| ≥ 2 over the signal window: gap = β × GLD move − own move. Enter GDX (or miners in the top third of |gap|) in the direction of the gap at 09:35 or 14:10 by E2; exit MOC. Hedge with GLD and SPY at fitted betas.
- **Variants:** exit +60 minutes / MOC / next MOC; all days with a GLD shock (no release) as the control; miners only. Expect release days to beat the control.
- **Costs:** 20-40 days a year; needs 6 bp for GDX, 12 bp for miners.
- **Predictions:** +10 to +30 bp; doubt it if GDX leads GLD instead.
- **Closest known effect:** ETF and underlying-asset lead-lag.
- **Priority:** C — narrow.

#### EV146 · `credit_lag_macro` — credit ETFs after an equity shock on data days
- **Thesis:** HYG and LQD hold bonds that trade by appointment. On a macro shock, their prices move less than fair value implies in the first minutes and keep adjusting; the equity move of the first minutes predicts HYG over the next hour, and HYG's eventual move predicts levered small caps.
- **Origin:** new; ETF price-discovery literature (from memory).
- **Type · shape · horizon:** lead-lag · time series · intraday (5-60 min after the release)
- **Instruments and universe:** HYG, LQD (traded); SPY, IWM, TLT (signals); variant: highly levered stocks (top decile net debt ÷ EBITDA) in S1000.
- **Inputs and timing:** release days (08:30, 10:00, 14:00); SPY and TLT moves over the first 5 minutes of regular-session trading after the release.
- **Rule:** expected HYG move = β_SPY × SPY move + β_TLT × TLT move (betas from 5-minute returns over the prior 60 sessions). If the shortfall exceeds 5 bp: enter HYG in the direction of the shortfall by a 3-minute VWAP; exit 60 minutes later. Hedge with SPY and TLT at the betas.
- **Variants:** LQD with TLT only; exit 30 / 60 minutes / MOC; ordinary days as the control. Expect HYG on FOMC and CPI days strongest.
- **Costs:** HYG's spread is about 1 bp of price but the edge is a few bp: needs 3 bp; 40-60 days a year.
- **Predictions:** +3 to +8 bp; doubt it if the shortfall persists (then the betas are wrong, not the price).
- **Closest known effect:** stale pricing in bond ETFs.
- **Priority:** C — small edge, small cost.

#### EV147 · `fomc_minutes_reaction` — minutes days
- **Thesis:** The minutes, released at 14:00 three weeks after each meeting, are long and nuanced. The first move comes from keyword parsing; a fuller reading follows over the next hour. With less attention than a statement day, continuation is more likely than reversal.
- **Origin:** new; minutes studies (Rosa 2013, from memory).
- **Type · shape · horizon:** momentum · time series · intraday (14:10 to close)
- **Instruments and universe:** TLT, SPY, KRE, XLU.
- **Inputs and timing:** `minutes_released` dates, 14:00; bars 13:59 → 14:10.
- **Rule:** if TLT's |z| over 13:59 → 14:10 is ≥ 2: enter TLT with the move at 14:10 by a 3-minute VWAP; exit MOC. The same for SPY on its own z.
- **Variants:** against the move; exit 15:00 / MOC; rate-sensitive stocks as EV138. Expect continuation in TLT.
- **Costs:** 8 a year; needs 2 bp.
- **Predictions:** +5 to +15 bp; doubt it on sample size alone (about 95 events, of which perhaps a third trigger).
- **Closest known effect:** none specific.
- **Priority:** C — tiny sample.

#### EV148 · `macro_distraction_firm_news` — company events on big macro days
- **Thesis:** On CPI, payrolls and FOMC days attention goes to the macro story. Company events the same day get a weaker first reaction and a longer drift.
- **Origin:** adapted from Hirshleifer, Lim and Teoh (2009, from memory).
- **Type · shape · horizon:** momentum · cross-sectional · days (15:30 decision, MOC entry, exit 1-3 sessions)
- **Instruments and universe:** names with a first Story, non-earnings 8-K or earnings release on a headline macro day; L1000.
- **Inputs and timing:** the event's reaction AR(T−1 or previous close, 15:30); the macro-day flag (known in advance); SPY's absolute move that day by 15:30 as an intensity measure.
- **Rule:** on macro days with |SPY return to 15:30| ≥ 1 daily σ: at 15:30 rank event names by reaction z; long the top third, short the bottom third, MOC; exit next MOC. Compare with EV19 and EV61 on non-macro days.
- **Variants:** FOMC days only (events before 14:00); exits next MOO / next MOC / 3 sessions; events in the two hours around the release. Expect FOMC-afternoon events strongest.
- **Costs:** 20-50 names on 40-60 days; auctions; needs 5 bp.
- **Predictions:** drift 1.5 times the non-macro-day figure; doubt it if the ratio is one.
- **Closest known effect:** distraction and under-reaction.
- **Priority:** B — mostly a conditioner, but testable as a standalone book.

#### EV149 · `macro_sector_rank_after_release` — which sectors the data favoured
- **Thesis:** A data surprise re-ranks sectors (rates up favours banks over utilities, and so on). The re-ranking in the first hour of trading is incomplete because sector rotation is executed by slow money through the day.
- **Origin:** new.
- **Type · shape · horizon:** momentum · cross-sectional · intraday (10:30 to close, next close)
- **Instruments and universe:** the 11 sector SPDRs plus KRE, XBI, SMH, XHB, XRT, XOP, GDX; long-short, dollar-neutral.
- **Inputs and timing:** headline release days at 08:30 or 10:00; each ETF's return from the previous close to 10:30 minus β × SPY.
- **Rule:** at 10:30 on release days with |TLT move since the previous close| ≥ 1.5 σ: long the 4 ETFs with the highest SPY-adjusted return, short the 4 lowest, by a 3-minute VWAP; exit MOC.
- **Variants:** rank on the TLT-beta-implied return only (the part explained by rates) against the residual; exit MOC / next MOC; FOMC days with a 14:30 ranking. Expect the rates-explained ranking to continue and the residual to revert.
- **Costs:** 30-50 days a year, 8 ETFs; needs 3 bp.
- **Predictions:** +5 to +15 bp per day; doubt it if sector moves revert by the close on release days.
- **Closest known effect:** intraday sector momentum.
- **Priority:** C — cheap; overlaps other lenses.

---

## H. Events that travel between firms

#### EV150 · `event_link_propagation` — any strong event, pushed through every link graph
- **Thesis:** A strong, signed event at one firm is information for its customers, suppliers, rivals and co-owned peers. Each link type transmits with its own sign and speed; the less obvious the link, the slower.
- **Origin:** Cohen and Frazzini (2008); Menzly and Ozbas (2010); Lee, Sun, Wang and Zhang (2019), all monthly, from memory. Event timing is ours.
- **Type · shape · horizon:** lead-lag · cross-sectional · intraday (T+10 to close, next close)
- **Instruments and universe:** linked names of the event firm, all ranks; sector hedge.
- **Inputs and timing:** source events: first Story, non-earnings 8-K, guidance, M&A, FDA, with the source's |z| ≥ 3 by T+10; link graphs known the month before: supply chain and major customers, 10-K competitors, text similarity, news co-mention, common ownership, return correlation.
- **Rule:** at T+10 (09:40 for overnight events): for each linked name with no event of its own and own |z| < 1 over the same window: expected sign = source sign × link sign (supplier, customer, similarity and co-mention positive; competitor to be estimated: see EV152). Enter E2; exit MOC. Weight by link rank. Report by link type.
- **Variants:** exit T+60 / MOC / next MOC; top-1 link only against top-5; links that appear in one graph only (obscure) against several (obvious). Expect obscure supplier links to the next close strongest.
- **Costs:** 20-60 names a day; needs 8 bp.
- **Predictions:** +8 to +25 bp per linked name; ordering by obscurity; doubt it if nothing survives once sector moves are removed.
- **Closest known effect:** link momentum (monthly). New: started by a timestamped event, measured in minutes.
- **Priority:** A — uses the project's link graphs at the moment they matter most.

#### EV151 · `comention_lag` — two tickers in one story, one has moved
- **Thesis:** When a story tags two firms and only one reacts, the other is either irrelevant or late. If the pair has a history of moving together after joint stories, it is late.
- **Origin:** adapted from Scherbina and Schlusche (2015, from memory).
- **Type · shape · horizon:** lead-lag · time series · intraday (T+10 to close)
- **Instruments and universe:** the non-moving ticker of 2- or 3-ticker Stories; L1000.
- **Inputs and timing:** Story with `n_tickers` 2-3 at T (ticker order carries no meaning); each ticker's z over T−1 → T+10; pair history: trailing 250-day correlation of sector-residual daily returns, known the previous session.
- **Rule:** if one ticker's |z| ≥ 3, the other's < 0.75, and their residual correlation is above the 80th percentile of pairs: enter the laggard by E2 with sign = mover's sign × sign(correlation); exit MOC. Sector hedge.
- **Variants:** exit T+60 / MOC / next MOC; LLM role of each firm in the story (subject, counterparty, comparison) in place of the correlation filter; pairs with negative correlation (rivals). Expect LLM-role "counterparty" strongest.
- **Costs:** 3-8 a day; needs 8 bp.
- **Predictions:** +10 to +30 bp; doubt it if tagged laggards never follow (tagging is noise).
- **Closest known effect:** news-implied links.
- **Priority:** B — a simpler cousin of EV26.

#### EV152 · `bad_event_rival_gain` — one firm's trouble, its rival's gain
- **Thesis:** Some bad events are firm-specific and hand business to rivals (a recall, a plant outage, a data breach, a lost approval, an accounting scandal); others are industry news that hurts all. Which it is can be read from the text, and the rival's reaction is slow because the story is not about the rival.
- **Origin:** adapted from Lang and Stulz (1992, contagion and competitive intra-industry effects of bankruptcy announcements, from memory).
- **Type · shape · horizon:** lead-lag · cross-sectional · days (T+10 entry, exit close to 3 sessions)
- **Instruments and universe:** the event firm's top-3 rivals (10-K competitor graph), L1000.
- **Inputs and timing:** negative event at T with the source's z ≤ −3; LLM question: "is the cause specific to this company, or does it apply to its industry?" and "would competitors plausibly gain customers?".
- **Rule:** firm-specific with competitor gain: long rivals by E2 at T+10; exit next MOC. Industry-wide: short rivals that have not yet moved; exit MOC. Sector hedge.
- **Variants:** without LLM: industry concentration as the proxy (concentrated industry → competitive effect; fragmented → contagion); exits MOC / next MOC / 3 sessions; positive events mirrored. Expect LLM-labelled firm-specific events in concentrated industries strongest.
- **Costs:** 2-5 a day; needs 8 bp.
- **Predictions:** +15 to +40 bp for rivals on firm-specific events; doubt it if the label does not split rival returns by sign.
- **Closest known effect:** contagion against competitive effects.
- **Priority:** B — sign of the cross-effect is exactly what a reader can add.

#### EV153 · `largecap_event_sector_etf` — a large member's event and the ETF's other members
- **Thesis:** When a heavyweight moves 5% on its own news, its sector ETF moves by weight, and index arbitrage then pushes the same percentage move into every other member through basket trades, although the news was not about them. That mechanical push reverses.
- **Origin:** adapted from Ben-David, Franzoni and Moussawi (2018, Do ETFs increase volatility?, from memory).
- **Type · shape · horizon:** reversal · cross-sectional · intraday (T+15 to close)
- **Instruments and universe:** members of a sector or industry ETF other than the event name (mapped by SIC and correlation: no holdings data), L1000; hedge with SPY.
- **Inputs and timing:** an event at a top-5-by-cap name of the mapped ETF with |z| ≥ 4 at T; the ETF's move; other members' moves, T−1 → T+15.
- **Rule:** at T+15, basket of other members with the lowest link to the event name (bottom half by residual correlation) whose AR has the event's sign and ≥ 0.5 z: enter against it by E2; exit MOC. Hedge SPY. (High-link members are EV64/EV150's continuation trade: the two are complements.)
- **Variants:** concentrated ETFs only (SMH, XLC, XLY, XLK, where one name can be 10-20% of the fund); exit T+60 / MOC; overnight events with a 09:45 entry. Expect concentrated ETFs strongest.
- **Costs:** 1-3 events a day, 10-20 names each; needs 8 bp.
- **Predictions:** +5 to +15 bp; doubt it if low-link members continue with the heavyweight.
- **Closest known effect:** ETF-driven co-movement.
- **Priority:** C — depends on a holdings proxy.

#### EV154 · `counterparty_named_in_8k` — the other party to a material agreement
- **Thesis:** An 8-K item 1.01 names a counterparty that files nothing itself if the deal is immaterial to it, or files later. Where the deal is material to both, the counterparty's price reacts late.
- **Origin:** new.
- **Type · shape · horizon:** lead-lag · time series · intraday (T+5 to close, next close)
- **Instruments and universe:** universe members named as counterparties in other firms' 8-Ks.
- **Inputs and timing:** 8-K item 1.01 (or 1.02, 2.01) text at T; an LLM or a point-in-time name dictionary extracts counterparties; the filer's reaction.
- **Rule:** if the filer's |z| ≥ 2 by T+5 and a counterparty in the universe has |z| < 0.75: enter the counterparty by E2 with the filer's sign for 1.01 commercial deals and for terminations (both sides lose a relationship); for acquisitions (2.01, merger agreements) use EV38's sign. Exit MOC. Sector hedge. Size down when the counterparty is more than 20 times the filer's market cap.
- **Variants:** exit T+60 / MOC / next MOC; counterparties of similar size only; cross-check against the supply-chain graph (new link against known link). Expect similar-size, previously unlinked counterparties strongest.
- **Costs:** 1-3 a day; needs 8 bp.
- **Predictions:** +10 to +30 bp; doubt it if counterparties show no reaction at any horizon.
- **Closest known effect:** none.
- **Priority:** B — a link that exists only in the filing's text.

#### EV155 · `biotech_readthrough` — a trial result or decision and the firms working on the same thing
- **Thesis:** A clinical or regulatory outcome is evidence about a mechanism or drug class. Firms with programmes in the same class should reprice (up on validation, down on a class failure; rivals may gain if the failure is drug-specific). Mapping the class takes expertise, so the read-through takes hours.
- **Origin:** new; related to biotech spillover studies (from memory).
- **Type · shape · horizon:** lead-lag · cross-sectional · days (T+15 entry, exit close to 3 sessions)
- **Instruments and universe:** biotech and pharma names (SIC 2833-2836, 8731), mostly S1000; XBI hedge.
- **Inputs and timing:** an EV29 event with |move| ≥ 15%; link = 10-K text similarity top 10 within the SIC group (known the month before), or LLM extraction of indication and mechanism from the Story matched against an LLM read of each candidate's 10-K business section (built annually, point in time).
- **Rule:** at T+15: linked names with own |z| < 1: enter by E2 with the source's sign (class read-through); exit next MOC. Variant with the LLM asking "class effect or drug-specific?" flips the sign for drug-specific failures. Hedge XBI.
- **Variants:** top 3 / top 10 links; exits MOC / next MOC / 3 sessions; XBI itself against IBB when the source is a top XBI weight (equal-weight against cap-weight). Expect LLM-matched mechanism links strongest.
- **Costs:** 1-3 events a week, 3-10 names each; needs 30 bp.
- **Predictions:** +50 to +150 bp per linked name; doubt it if text-similarity peers show nothing (then the link needs the LLM version).
- **Closest known effect:** technology-link momentum.
- **Priority:** B — large moves, expert knowledge needed, slow diffusion.

---

## I. Books and cross-event rules

#### EV156 · `event_day_overnight_book` — one 15:30 book over all of the day's events
- **Thesis:** Each event type has a small expected continuation overnight and into the next day. Pooled into one daily cross-section, traded only at auctions, the diversification makes a weak per-name edge into a steady one.
- **Origin:** new as a pooled design; rests on the under-reaction results cited above.
- **Type · shape · horizon:** momentum · cross-sectional · overnight (MOC to next MOO or MOC)
- **Instruments and universe:** long-short, L1000 main, sector- and beta-neutral.
- **Inputs and timing:** every event public between the previous 15:30 and today's 15:30, by type; each name's event-window return (from T−1, or from the previous close for overnight events, to 15:30).
- **Rule:** at 15:30, score = event-window z × a type weight (start equal; later fitted on past years only: earnings, guidance, 8-K, first Story, rating change, insider purchase, 13D, offering with their own signs). Long the top quintile and short the bottom among event names; MOC; exit next MOC. Risk-weighted.
- **Variants:** exit next MOO; event-window return against full-day return (the test that the event, not the day, carries the signal); exclude earnings; add the no-news reversal leg of EV8 as the other half of the book. Expect event-window sorting, next-MOC exit, strongest.
- **Costs:** 60-150 names a day; auctions: 2-3 bp; needs 5 bp.
- **Predictions:** +5 to +12 bp per name-day; doubt it if full-day returns sort as well.
- **Closest known effect:** news-driven return continuation (Jiang, Li and Wang 2021, *checked*).
- **Priority:** A — the natural portfolio form of this lens: cheap, broad, daily.

#### EV157 · `multi_event_agreement` — independent events that agree, or contradict
- **Thesis:** Two different kinds of informed party saying the same thing within days (insiders buy and a broker upgrades; a buyback and insider buying; a 13D and insider buying) are stronger than either. Contradictions are informative too: an offering days after an upgrade, insider sales after a buyback announcement.
- **Origin:** new; combinations studied at monthly horizons (e.g. insiders with buybacks: Bonaimé and Ryngaert 2013, from memory).
- **Type · shape · horizon:** event · time series · days (entry at the second event's T+2 or next MOO, exit 3-10 sessions)
- **Instruments and universe:** single stocks, all ranks.
- **Inputs and timing:** signed events from sections B-F within a rolling 10 sessions; the trigger is the second event's T.
- **Rule:** agreement (two events of different source families, same sign): enter with them at the second's T+2; exit MOC 5 sessions later. Contradiction (the company or insiders act against a recent positive event: offering, insider sale cluster): short at T+2; cover MOC 5 sessions later. Sector hedge.
- **Variants:** specific pairs (purchase + upgrade; buyback + purchase; 13D + purchase; upgrade then offering); window 5 / 10 / 20 sessions; exits 3 / 5 / 10 sessions. Expect insider purchase + buyback, and upgrade-then-offering, strongest.
- **Costs:** 3-8 a day; needs 10 bp.
- **Predictions:** agreement: 1.5 times the better single event; doubt it if no better than the single event.
- **Closest known effect:** combined corporate-signal studies.
- **Priority:** B — few assumptions, uses everything built above.

#### EV158 · `scheduled_event_no_surprise` — the event passes and nothing happened
- **Thesis:** Before a scheduled event, some holders stay out and hedgers hold protection. If the event passes with no move (an earnings release with a tiny reaction, an FOMC with no change in bond prices), that sidelined demand returns and hedges are unwound, lifting the price.
- **Origin:** new; uncertainty-resolution models (Ai and Bansal 2018, from memory).
- **Type · shape · horizon:** other · time series · intraday (confirmation time to close, next close)
- **Instruments and universe:** single stocks on earnings days (L1000); SPY on FOMC and CPI days.
- **Inputs and timing:** earnings: |AR(previous close, 10:30)| < 0.3 of the firm's median absolute earnings-day move over its past 8 releases, with RVOL ≥ 1.5 (the event was traded, and it was a non-event). Macro: |TLT move| and |SPY move| over the 30 minutes after the release < 0.3 of their release-day medians.
- **Rule:** at 10:30 (earnings) or 30 minutes after the macro release: long by E2; exit MOC. Stocks hedged with the sector ETF; SPY unhedged.
- **Variants:** exit MOC / next MOC; names with high pre-event run-up in volatility proxies (their own 5-day range expansion); the pre-event `put/call` level for the market version (to 2019). Expect the stock version to next MOC strongest.
- **Costs:** 10-40 a day in season; needs 6 bp.
- **Predictions:** +5 to +15 bp; doubt it if non-events are followed by nothing, which is the obvious null.
- **Closest known effect:** post-announcement volatility collapse; a price effect is the speculative part.
- **Priority:** C — speculative; answers the brief's "absence of surprise" question.

#### EV159 · `event_spread_normalisation` — enter when the spread says the uncertainty is over
- **Thesis:** After an event, market makers widen quotes until they know the new price. The moment the spread returns to normal, the adverse-selection phase is over: direction is established, crossing is cheap again, and the remaining drift is the slow-investor part we want.
- **Origin:** new; spread dynamics around announcements (Lee, Mucklow and Ready 1993; Krinsky and Lee 1996, from memory).
- **Type · shape · horizon:** momentum · time series · intraday (spread-normal time to close)
- **Instruments and universe:** single stocks, L1000.
- **Inputs and timing:** NBBO-derived quoted half-spread per minute around events (a new build from the quote files, for event names and windows only: T−30 to T+120, which keeps the job small); the name's same-clock median spread over 20 sessions.
- **Rule:** after an event with |z| ≥ 2 by T+5: wait until the 3-minute average quoted spread is back under 1.25 times its normal level (time S, at most T+90). At S, enter by E2 in the direction of AR(T−1, S); exit MOC. Sector hedge. Compare with EV1's fixed T+5 entry on the same events.
- **Variants:** threshold 1.1 / 1.25 / 1.5; enter with a limit at the midpoint (fill judged from trades at or through the limit); never-normalising events (spread stays wide to the close) as a no-trade class. Expect lower gross but higher net than EV1.
- **Costs:** as EV1 in count; lower cost per trade by construction; needs 6 bp.
- **Predictions:** net of costs above EV1 by 3-8 bp per trade; doubt it if most of the drift is over by S.
- **Closest known effect:** spread widening around news.
- **Priority:** B — needs a targeted quote build; improves every event trade if it works.

#### EV160 · `event_overshoot_limit_orders` — providing liquidity in the first minutes of a shock
- **Thesis:** In the first one to three minutes after an unscheduled event, order books are thin and marketable orders sweep prices beyond where they settle minutes later. Resting limit orders placed away from the market just after T are filled only on such sweeps and earn the snap-back.
- **Origin:** new; liquidity-provision returns after shocks (Nagel 2012; Hendershott and Menkveld 2014, from memory).
- **Type · shape · horizon:** liquidity provision · time series · minutes (fill to +5-15 min)
- **Instruments and universe:** single stocks, L1000; in-session first Stories and 8-Ks.
- **Inputs and timing:** event at T; the last price at the decision; the name's 1-minute σ; minute bars (highs and lows for fills; tick trades for a stricter test).
- **Rule:** at the decision, place a buy limit at price × (1 − k × 20-minute σ) and a sell limit at price × (1 + k × 20-minute σ), k = 2, valid for 10 minutes. A fill is counted if a later trade prints at least one tick through the limit (strict: by volume at or through the limit from the tick trades). Exit by E2 5 minutes after the fill, or at the opposite limit if touched. Sector hedge only if held more than 15 minutes.
- **Variants:** k 1.5 / 2 / 3; exit +5 / +15 / +30 minutes; only events with no pre-move (pure surprise); only when the first minute's volume is below 0.5% of daily volume (thin book). Expect k = 3 on thin names best per fill.
- **Costs:** fills on perhaps 10-20% of 20-40 events a day; spread paid once (exit); the cost is adverse selection on true jumps; needs a positive mean after one crossing (about 3-5 bp).
- **Predictions:** +10 to +30 bp per fill on average, with a fat left tail; doubt it if filled trades lose on average (fills happen only when the news is big).
- **Closest known effect:** reversal as compensation for liquidity provision.
- **Priority:** C — fill realism is the whole question; our trade data lets us test it strictly.

---

## 1. Conditioners

Variables that may not predict returns alone but should change how well the rules above work. All are known at the time stated.

| Conditioner | How it is computed, and when it is known | Rules it should strengthen or weaken |
|---|---|---|
| **Pre-move share** | AR(T−60, T−1) ÷ AR(T−60, T+10) around a news item; known at T+10 | High → the item is late or leaked: weakens EV1, EV22, EV121; strengthens EV3, EV134. The main guard against late Benzinga timestamps |
| **Silence** | No Story within −60/+15 minutes of an EDGAR acceptance; known at T+15 | Strengthens EV81, EV85, EV90, EV94, EV108, EV110 (slower diffusion) |
| **Pre-market participation** | Pre-market dollar volume after an overnight event ÷ median daily dollar volume; known at 09:25 | Low → more drift after the open: EV12, EV54, EV56, EV93, EV123 |
| **After-hours participation** | After-hours volume after T ÷ median daily volume; known at 20:00 | High → the after-hours move can be trusted: EV11, EV59; low → EV60, EV46 |
| **Attention to the name** | Articles in the trailing 30 days against the name's own history; brokers with an item in the past year; both known the previous session | Low → under-reaction: EV1, EV2, EV15, EV75, EV81, EV129; high → overreaction and fades: EV3, EV21, EV44, EV132 |
| **Retail share** | `retail_volume_share`, 20-session mean, known the previous session; intraday retail imbalance once built | High → attention fades work (EV3, EV21, EV43-EV49, EV132); splits EV18, EV72 |
| **Competing events** | Number of universe names with events since the previous close (earnings, 8-Ks, Stories); known at the open and updated through the day | High → more drift per event (EV68, EV148), weaker first reactions |
| **Macro-day flag and intensity** | Scheduled CPI, payrolls, FOMC days (known in advance); SPY's absolute return so far that day | Strengthens EV148, EV142; weakens single-name fades in the hour after the release |
| **Time of day of T** | Clock bucket of the event: pre-market early, pre-market late, first hour, lunch, last hour, after-hours early, late evening | Lunch and late evening → more drift (EV9, EV93); first hour → higher cost, noisier signs |
| **Day of week, holidays** | Friday, pre-holiday, the session after a long weekend | EV14, EV69, EV92 |
| **Volatility regime** | VIX close of the previous session against its 1-year range; the name's 20-day realised volatility | High VIX → no-news reversals pay more (EV6, EV8, EV13); event drift may be faster |
| **Market direction on the day** | SPY return from the previous close to the decision | Bad news on down days is piled on (stronger continuation for negative events, EV1, EV81); good news on down days is under-reacted to |
| **Size and liquidity rank** | 21-day dollar-volume rank, market cap; previous session | Smaller → larger gross edges and larger costs, everywhere |
| **Short interest and borrow** | Short interest ÷ float (from 2018), threshold-list flag, days to cover; as known | High → negative-event shorts are crowded and squeeze-prone (EV36, EV41, EV49); positive events can squeeze (stronger continuation) |
| **Rule 201 state** | Whether the name fell 10% from the previous close today or yesterday; from minute lows | Weakens intraday continuation of negative events while on (EV27); matters to any short entry |
| **Earnings proximity** | Sessions since the last release and to the expected next one (past-based or EV76's schedule) | Events just before earnings: weaker reactions, stronger at the release; analyst items just after are echo (EV80, EV127) |
| **Event history of the name** | Count of the same event type by the firm in the past year (serial 8-K filers, serial offerers, monthly-metric reporters) | Routine filers → weaker (EV81, EV90, EV97); first-ever events → stronger (EV102, EV112, EV114) |
| **Prior run-up or drawdown** | Sector-adjusted return over 5, 20 and 60 sessions through the previous close | Events against the trend carry more information (EV113, EV124, EV33); events with the trend are more often priced |
| **Sign of the event** | From the tape or the LLM | Negative events drift longer where shorting is hard; positive events fade faster in retail-heavy names |
| **First reaction size** | |z| by T+5 or of the gap | Very large first moves (above 6 z) may be complete or halted; mid-size (2-4 z) are the sweet spot for continuation rules |
| **Spread state** | Quoted spread against its norm, once built around events | High → wait (EV159); also a direct cost input |
| **LLM novelty, materiality and "already public" labels** | From EV22 and EV25, at T | Gate for every news rule; "already public" converts continuation rules into fade rules |
| **Channel base rate** | A channel's article count that month against its own trailing year | Guards against editorial shifts (the `price target` and `press releases` channels change tenfold across years) |
| **Benzinga edit flag** | `last_updated` − `published` > 60 minutes | Mark and re-test without these rows: their tickers and channels may be hindsight |
| **Offering capacity** | A shelf on file or an EFFECT in the past 3 years; cash-burn | Positive events at such firms are sold into (EV30, EV96); caps continuation of good news |
| **Option-expiry and index-event days** | From the flow calendar | Pinning and index flows distort event reactions near the close on those days; owned by the `flows` lens |

## 2. Execution ideas

1. **Auction-to-auction designs.** Wherever the signal is known before 15:30 or before 09:25, enter and exit at auctions (about 1 bp a side). EV8, EV13, EV19, EV21, EV31, EV44, EV59, EV61, EV111, EV122 and EV156 are built this way. For MOO entries the decision price is the 09:25 pre-market price; test how far the auction print is from it.
2. **Decide early, enter late.** For events in 09:30-10:00, compute the signal at once but enter after 10:00, when the effective half-spread has fallen from about 4.5 to 2.7 bp. Each early-session thesis should report both.
3. **Wait for the spread** (EV159): enter when the quoted spread has normalised. A targeted quote build (event names, T−30 to T+120 only) keeps the data job small.
4. **Limit orders with strict fill rules.** A buy limit is filled only if a later trade prints at least one tick below it (minute lows for a first pass; tick trades for the strict version, requiring traded volume at or through the limit of at least several times our order). Report fill rates and the return of unfilled signals: adverse selection shows up there.
5. **Passive-then-aggressive entries.** Rest at the midpoint proxy (last trade) for two minutes, then cross for the remainder. Suits drift trades (EV1, EV81, EV110), where a minute's delay costs little.
6. **Net across signals.** Many rules fire on the same names (an 8-K, a Story and an analyst item on one event). Combine scores per name before trading; never trade the same name twice for one event.
7. **One book for the close.** All "exit MOC" trades and all "enter MOC" trades net in the closing auction; EV8, EV19, EV61, EV78 and EV156 share one MOC order per name.
8. **Hedge with the cheapest instrument.** SPY and the sector SPDRs cost under 1 bp; hedge a day's event book once with a few ETFs, not name by name.
9. **Size by spread and by event strength, not equally.** A position's size should fall with the name's spread and rise with the first-reaction z, within a cap; small-half names get traded only on their strongest events.
10. **Holding longer is the main cost lever.** For most event rules the drift from 5 minutes to the close and to the next close is the larger part; a rule that looks marginal to T+30 can be comfortable to MOC or the next MOC with the same two crossings.
11. **After-hours and pre-market sessions.** For events after the close, small limit orders in the after-hours session (EV60, EV111) reach prices the next open will not offer; treat fills conservatively and keep size small.
12. **Borrow and Rule 201 checks before any short.** Skip threshold-list names, names with short interest above a cap, and names under the price test (a short there can only rest on the offer, so assume a limit-order fill rule).
13. **The 2-minute VWAP as the default** matches how the owner would trade and averages out the worst prints in fast markets; for events with a strong first move, compare a marketable order at the decision against the VWAP to see what the delay costs.

## 3. Data we lack

| What | Why it matters | What to acquire, or the workaround |
|---|---|---|
| **Original wire timestamps** (Business Wire, PR Newswire, GlobeNewswire, Dow Jones), 2012-2020 | The largest gap in this lens. With the true release second, EV1, EV22, EV62 and all topic rules could be tested from the real T instead of the newsroom's | A historical newswire archive with first-release timestamps. Workarounds used here: EDGAR times, the volume-burst clock (EV62), pre-move filters, the `exclusives` channel as calibration (EV50), LLM "already public" labels (EV25) |
| **Article first versions** | Channels and tickers may include later edits | Benzinga revision history if the vendor offers it; else the edit-flag conditioner |
| **Earnings conference-call times and transcripts** | EV58 and EV59 infer the call window; tone and Q&A are known to carry information beyond the release | A call calendar with start times, and transcripts with timestamps; would enable "reaction during the call" and LLM reads of Q&A |
| **Point-in-time consensus and estimate revisions** | Expected-surprise positioning, revision drift, and a clean consensus surprise at the release | I/B/E/S or a comparable history. Workaround: SUE and the price reaction |
| **Point-in-time earnings schedule** (announced dates and times, with their announcement dates) | EV65, EV70, EV76, EV77 | A calendar vendor with as-of history. Workaround: EV76's news-derived schedule |
| **Structured guidance** | EV39, EV73 | A guidance database; workaround: the LLM read |
| **Options: prices, implied volatility, volume and open interest by strike** | Implied moves before events (was the move a surprise relative to what was priced?), informed option flow before filings and news, post-event volatility trades, pinning. EV48 is a weak proxy | OPRA-derived daily summaries at least; intraday option trades for flow |
| **Index futures (ES, NQ), Treasury futures, crude and gold futures intraday** | True first reactions to macro releases at 08:30 and overnight, where ETFs are thin or closed; EV139-EV146 use ETFs' pre-market bars instead | Minute bars for the front contracts |
| **Macro consensus forecasts and actuals with release timestamps** | A real surprise measure for EV139-EV149, and the ability to separate "hot" from "cold" prints | An economic-calendar history with consensus (Bloomberg- or Econoday-style). Also the ISM releases (10:00), which are not in FRED, and Treasury auction results (13:00) |
| **EIA petroleum report and OPEC meeting calendars** | EV144 | Build from the EIA's published schedule; OPEC dates by hand |
| **Halt and LULD-pause flags with reason codes** | EV28; also protects every rule from mislabelled gaps | Exchange halt histories (Nasdaq Trader and NYSE publish them) |
| **Auction imbalance feeds** (opening and closing) | Whether the auction after an event is one-sided; would sharpen every MOO and MOC entry | NYSE and Nasdaq imbalance messages |
| **Depth of book** | Fill realism for EV60, EV160; sweep detection | Not needed for a first test; tick trades suffice |
| **Intraday short-sale volume** | Whether shorts lead negative news within the day (EV7, EV41) | FINRA and exchange intraday short-sale files exist from 2009-2010 for some venues |
| **8-K exhibits index and full text for all members** | EV82, EV83, EV85, EV89, EV154; exhibits such as EX-17 resignation letters are strong signals | Extend the text fetch to the top 2,000 and record exhibit types |
| **Form 4 footnotes and Form 144 fields, parsed** | Sell-to-cover and weighted-price footnotes sharpen EV117; proposed sale size for EV109 | Parsers over files already on disk |
| **Social-media and search attention** (message volume, search interest, with timestamps) | A direct attention measure for EV21, EV44, EV49 | Historical message-board or search data |
| **Crypto prices** | Weekend and overnight moves in crypto-exposed stocks (a clear information-arrival channel for a handful of names) | Minute bars for the two largest coins |
| **ETF holdings history** | EV67, EV153 use a SIC-and-correlation proxy | Holdings files; N-PORT from 2019 is a partial source already on the holdings card |
| **FDA calendar** (decision dates, advisory meetings) | Scheduled-event versions of EV29-EV30 (run-up, expected against surprise) | A PDUFA calendar history, or an LLM pass over company releases |
| **Government contract awards with timestamps** | EV40 from the source, not from the newsroom | The daily Department of Defense contract announcements |

## 4. Open questions

1. **How late is Benzinga, by channel and year?** Everything in sections A and B depends on it. A first measurement that needs no returns analysis beyond what is allowed for data validation: for 8-K-linked stories, the gap between `accepted` and `published`. For the rest, EV50 and the pre-move conditioner give the answer inside the tests themselves.
2. **Are `eps_sue` and `revenue_sue` available at the release minute?** They are dated by the 8-K release, but the numbers come from XBRL in the later 10-Q or 10-K. In research they are known "at the release"; live, we would have to parse the press release. Theses EV55, EV56 and EV71 assume a live parser (or the Benzinga actuals) exists; if not, they must use the price reaction only.
3. **Benzinga's calendar time against the 8-K time for 2015-2023.** Which is closer to the true release second for intraday work? The earnings card settles the session, not the minute. For pre-open and after-close releases the minute matters little (we trade at the next auction), but EV58, EV59 and EV62 use it.
4. **Latest-version tickers on list articles** (EV44-EV46). If lists are edited after publication (names added as the session goes on), list membership at 09:25 is not knowable from the stored row. `last_updated` can flag this; is it reliable for list articles?
5. **Do the pre-market and after-hours bars cover the small half well enough** for participation measures (EV11, EV12, EV59)? The card says extended-hours trades exist in the bars; coverage by rank is not stated.
6. **EDGAR dissemination lag.** The card suggests one minute after `accepted`. Before the SEC's 2015 changes, paying subscribers received filings ahead of the public site (Rogers, Skinner and Zechman 2017, *checked*); public posting could trail acceptance by tens of seconds to minutes. Should 2012-2014 use a longer lag (for example 3 minutes)?
7. **Filings accepted after 17:30** carry the next business day's filing date. Are they disseminated at acceptance or the next morning at 06:00? This changes EV92 and EV93 (and whether after-hours trading on them is possible at all).
8. **The analyst rebuild.** Sections E-F assume parsed items through 2023 with the rating level. Until it lands, analyst theses can run only to 2019.
9. **Tick-trade features for ranks 1,001-2,000** exist only for early 2023 at the time of the cards. Rules using retail or signed flow (EV7, EV16, EV18, EV72, EV94) are L1000-only until the download finishes, and the per-5-minute versions are a new build in any case.
10. **Text coverage.** 8-K text is on disk for the old top 1,000 in 2012-2021 only; EX-99 and 10-K/10-Q sections cover about 42% of the small half. LLM filing theses (EV73, EV74, EV82) start on the large half.
11. **LLM look-ahead.** A model trained after the event may "know" outcomes despite anonymisation (a distinctive deal or drug can be recognised). A before-and-after comparison around the training cut-off is not possible inside 2012-2023. Suggested check: compare each LLM-signed rule with its tape-signed variant, and treat an LLM edge that exists only in famous events as suspect.
12. **Which price is "the open" for MOO decisions?** Rules that choose a side from the gap need a pre-auction estimate (the 09:25 pre-market last). How often is there no pre-market trade (small half), and how far is the auction print from that estimate?
13. **Macro headline days.** `releases.parquet` holds every FRED publication date, including non-headline rows. A clean list of headline release days per series is needed before any of section G is run.
14. **Scope of the minute bars around membership.** Intraday data exists only for universe members (plus 5 sessions). Events at firms just outside the universe cannot be used as sources for propagation (EV64, EV150), which slightly understates those rules.
15. **Capital and count.** With about $1M, a day with 100 event names means about $10-20k per name: fine for L1000, a meaningful share of volume only for the smallest names in the first minutes. Should theses in S1000 be capped by a participation limit (for example 1% of the name's volume in the entry window)?
