# Intraday ideas, round 2: market mechanics and order flow lens (Fable 5.2, 2026-12-13)

These are ideas only; nothing has been tested yet. Every expected gross is the agent's prior. Regulatory and index-method details marked "verify" are from memory.

LOC / LOO = limit-on-close / limit-on-open; MOC / MOO = market-on-close / market-on-open.

## The agent's read-only checks on local data

- **Imbalance publication is visible in minute bars.**
  - June 2015: NYSE-listed volume share doubles in the 15:45 minute; Nasdaq spikes at 15:50 (mean absolute return 6.3 bp against 3.7).
  - June 2019: NYSE moved to 15:50 and Nasdaq to 15:55.
- **Close against the last trade:** median 1.6 bp, 98th percentile 13 bp. Close against the 15:30 price: median 17.5 bp, 98th percentile 97 bp.
- **NYSE opening print time:** after 09:32 on 7.3% of member-sessions and after 09:35 on 0.8%. Nasdaq is essentially never late.
- **Rule 201 triggers** (low 10% or more below the previous close): 576-1,584 member-days a year.
- **Dividends:** `pay_date` is present for 99.8% of rows; the median gap from the ex-date to the pay date is 16 days.
- **S&P 500 changes 2012-2019:** 174 additions and 173 deletions, 99% mapped to a security.
- **Leveraged ETFs** have daily bars in `grouped_daily`; minute bars exist only for the 33 ETFs.
- **FINRA short volume** has `short_exempt_volume`, a Rule 201 marker.
- **Offerings:** `events.parquet` has 10,829 offering rows in 2012-2019.

## A. Auction engineering

1. **LOC ladder.**
   - **Mechanism:** the print's overshoot against the last half hour reverses overnight: 7 bp at 2% tails (t 10); `ix_vwap_slip_last30` has IC t 8. This was untradable because the print is the signal. A limit-on-close order fills only when the print is beyond the limit, so the order itself selects the state.
   - **Orders:** one minute before the exchange's order cutoff, which changes over the sample (find it from the volume spike), set P0 to the last minute price. Place a LOC buy at P0·exp(−k·s) and a LOC sell at P0·exp(+k·s), where s is the 60-session robust scale of log(close / P0) and k ∈ {1.5, 2, 3}.
   - **Fill rule:** filled only if the print is at least a tick beyond the limit.
   - **Exit:** MOO; variants: 09:35-10:00 VWAP, next MOC. SPY-hedged overnight.
   - **Exclusions:** earnings tonight, and any article in the last 30 minutes.
   - **Expected:** 15-40 fills a day at 5-8 bp; 10 bp or more on witching, MSCI and Russell days. Cost about 2.3 bp.
   - **Pitfalls:** correlated fills on a late market move, so cap exposure; ties at the limit are partial fills, so exclude them.
   - **Kill:** below 3 bp or t below 3 at k=2, or the edge vanishes once days with a late SPY move are removed.
   - **Effort:** M.
2. **LOO ladder, with an expiry-morning variant.**
   - **Trigger:** no earnings and no news since 16:00. P0 is the 09:20-09:27 pre-market VWAP. LOO at P0·exp(±k·s_o).
   - **Exit:** MOC; variant: the 10:00 VWAP. A third-Friday variant on S&P 500 names only.
   - **Expected:** 6-12 bp.
   - **Pitfalls:** stale pre-market prices outside the top 300; small opening auctions; NYSE late opens leave the order live.
   - **Kill:** below 4 bp at k=2.
   - **Effort:** M (shares code with idea 1).
3. **Imbalance-publication footprint.**
   - **Trigger:** J is the stock's beta-adjusted return across the imbalance-publication minute (exchange- and year-specific). Trade when |J| is at least 3 robust scales and volume in that window is at least 3 times normal.
   - **Leg A:** ride to the close from t0+2.
   - **Leg B:** fade overnight from the print to the MOO.
   - **Expected:** B 5-8 bp at about 2 bp, 20-60 triggers a day; A 2-4 bp, which is mostly execution information.
   - **Kill:** B below 3 bp unconditionally.
   - **Effort:** M.
4. **Delayed NYSE opens.**
   - **Trigger:** opening print at or after 09:32, no earnings or news, residual gap at least 1σ_on.
   - **Trade:** fade from print +1 min (2-minute VWAP) to the MOC. Mirror: follow when there is news.
   - **Expected:** 12-20 bp, 5-10 a day.
   - **Test:** against on-time opens matched on gap size.
   - **Pitfalls:** delays cluster on stress days and fell after 2016.
   - **Kill:** no excess over the matched opens.
   - **Effort:** S.
5. **Opening participation as the gap discriminator.**
   - **Split:** gap events by opening-auction volume against its 21-day mean, and by pre-market volume surprise. The grid is gap size × participation × news.
   - **Trade:** fade low-participation gaps and follow high-participation ones.
   - **Expected:** C3 rises from 19 to 25-30 bp on the low half; the follow leg 10-15 bp.
   - **Protocol:** fix terciles on 2012-2015 and confirm on 2016-2019.
   - **Kill:** the fade is flat across participation.
   - **Effort:** S.
6. **Retail-attention MOO fade.**
   - **Trigger at 09:25:** no earnings, pre-market gap above +1.5σ, and the top decile of an attention score built from:
     - yesterday's retail share shock;
     - yesterday's retail imbalance;
     - the Wikipedia view jump;
     - yesterday's absolute return and volume surprise;
     - the tug-of-war signal.
   - **Trade:** short MOO→MOC, SPY-hedged.
   - **Expected:** 20-30 bp, 3-8 a day.
   - **Kill:** no better than the plain tug-of-war short-intraday leg at the same count.
   - **Effort:** S.

## B. Predictable index, ETF and fund flows

7. **S&P quarterly share true-up.**
   - **Mechanism:** share changes under 5% are applied after the third Friday of each quarter-end month (verify). Buybacks mean index funds sell and issuance means they buy. The score is share change × market cap / ADV, using point-in-time cover-page counts.
   - **Trades:** (a) front-run from the Friday a week before to the event MOC; (b) provide liquidity at the event MOC, exiting Monday.
   - **First stage, before any returns:** does the score predict abnormal closing-auction share?
   - **Expected:** 10-20 bp in the tails at 2 bp; 32 event days.
   - **Kill:** first-stage rank correlation below 0.05, or (b) below 5 bp.
   - **Effort:** M.
8. **Rule-based ETF reconstitution (SPLV, SPHB).**
   - **Method:** replicate the low-volatility and high-beta index rankings at the reference date (verify the method). Predicted additions and drops are known weeks ahead.
   - **Trades:** (a) with the flow, 15:30→MOC on the effective day; (b) against it, MOC→Monday; (c) anticipation drift.
   - **Expected:** 20-50 bp reversal, 50-80 name-events a year.
   - **Kill:** replication R² below 0.95 against SPLV, or (b) below 10 bp.
   - **Effort:** M.
9. **Index additions, deletions and Russell day, at the auctions.**
   - **Trades:** (a) the trade-day leg, 15:30→MOC with the flow; (b) MOC against the flow to the next MOO or MOC; (c) MOO→MOC the morning after the announcement.
   - **Expected:** 30-80 bp on (b) for additions.
   - **Kill:** |t| below 2 on additions.
   - **Effort:** S.
10. **Leveraged sector ETF residual rebalance.**
    - **Trigger at 15:30:** for IWM, GDX, XBI, SMH, XLF, XLE, XOP, KRE, QQQ and XLK, take the day return × gearing, where gearing is Σ|L(L−1)| × the leveraged funds' 21-day dollar volume / the underlying's. Trade the top decile with a residual (net of SPY) of at least 1.5σ.
    - **Trade:** the underlying, 15:30→close; second leg, reverse overnight. IWM small-cap stock version.
    - **Expected:** 6-15 bp, 30-60 days a year.
    - **Kill:** no dose-response across gearing terciles.
    - **Effort:** S-M.
11. **Vol-control clock.**
    - **Mechanism:** risk-control index leverage, computed from SPY returns through d−2 (verify the method), sets the closing flow at d.
    - **Trade:** the top-decile change in leverage; SPY 15:30→close, then reverse overnight.
    - **Expected:** 5-10 bp on 20-40 days a year.
    - **Kill:** t below 2 after controlling for the same-day move.
    - **Effort:** S.
12. **Signed month-end balanced-fund rebalance.**
    - **Trigger:** on the last two sessions of the month, |SPY − TLT month-to-date| ≥ 3%.
    - **Trade:** SPY against the sign and TLT with it, 15:30→close.
    - **Expected:** 5-15 bp on about 35 triggers.
    - **Kill:** t below 2.
    - **Effort:** S.
13. **Dividend calendar microstructure.**
    - **Trigger:** pay-date reinvestment intensity = yield × retail proxy / turnover, top quintile.
    - **Trades:** (A) MOC d−1 → MOO d; (B) SPY on heavy pay days; (C) ex-day MOO→MOC in high-yield names.
    - **Expected:** A 5-12 bp, about 400 tail events a year.
    - **Kill:** every leg below 3 bp.
    - **Effort:** S.
14. **SPY overnight inventory drift.**
    - **Trigger:** SPY's 15:00→close return in the bottom decile, or the day at −1.5% or worse.
    - **Trade:** close→open (or the 09:35 VWAP).
    - **Expected:** 8-15 bp on 25-40 nights a year.
    - **Kill:** below twice the unconditional mean, or t below 2.
    - **Effort:** S.
15. **Quarter-end marking.**
    - **Trigger:** top-decile exposure to managers holding the stock as a top-5 position (13F) / ADV.
    - **Trade:** LOC or MOC short on the last session of the quarter, cover MOO.
    - **Expected:** 5-15 bp; 32 days.
    - **Kill:** t below 2.
    - **Effort:** S once idea 1 exists.

## C. Regulatory kinks

16. **Rule 201 discontinuity.**
    - **Trigger:** the first minute with a low at or below 0.9 × the previous close.
    - **Trades:** T1, buy at t+2..4 to the MOC; T2, MOO→MOC long on d+1; T3, MOO→MOC short on d+2. Split by earnings, news and no news.
    - **Test:** a regression discontinuity, −10% to −11% against −9% to −9.9%.
    - **Expected:** T1 20-40 bp on no-news names (the rule adds 5-15 bp); T2 and T3 5-15 bp.
    - **Kill:** the discontinuity is below 5 bp in all three trades.
    - **Effort:** M.
17. **Volatility pauses and halts.**
    - **Trigger:** inferred from at least 5 empty minutes after a 4% move in 5 minutes (from April 2013); cross-check with Nasdaq Trader's free halt history.
    - **Trade:** fade without news, follow with news, from the reopen +2..4 min to the MOC.
    - **Expected:** 30-100 bp at 2-3 times normal spreads.
    - **Kill:** fewer than 300 clean events, or t below 2.
    - **Effort:** M.
18. **Reg SHO close-out clock.**
    - **Stage 1:** do fails-to-deliver spikes (data published late) show forced buying at the S+1 open?
    - **Stage 2:** predict fails in real time from chronic-fail status, short-volume spikes and days to cover.
    - **Trade:** MOC S → MOO or 10:00 S+1.
    - **Kill:** stage 1 below 5 bp.
    - **Effort:** M.
19. **Buyback safe-harbour clock.**
    - **Mechanism:** Rule 10b-18 bars issuer buying at the open and in the last 10 minutes, and blackout windows sit around earnings.
    - **Test:** heavy repurchasers × open window against blackout × overnight, open→15:50 and 15:50→close.
    - **Trades:** a long MOO→15:45-15:50 leg, and a modifier for the tug of war and close seasonality.
    - **Expected:** 2-5 bp a day, 5-10 bp in the sharp slice.
    - **Kill:** below 1 bp or the wrong sign.
    - **Effort:** M.
20. **Overnight follow-on offerings: day-one support.**
    - **Mechanism:** a supply shock, underwriter stabilisation, and Rule 105 short covering.
    - **Trigger:** offering or resale_offering events before 09:25, or a priced-offering headline; gap of −2% or worse. Exclude convertibles.
    - **Trade:** MOO→MOC, sector-hedged.
    - **Expected:** 20-50 bp, 80-150 a year.
    - **Kill:** |t| below 2.
    - **Effort:** M.
21. **Expiry pin without options data.**
    - **Trigger:** third Fridays at 14:00, price within 0.15-0.75% of a round $5 or $10 strike.
    - **Trade:** toward the strike, to the MOC.
    - **Expected:** 3-8 bp, mainly a router input.
    - **Test:** placebo days.
    - **Kill:** expiry minus placebo below 3 bp.
    - **Effort:** S.

## D. Cross-asset and relative value

22. **Scheduled-shock laggards.**
    - **Release times:** 10:00 data, 10:30 Wednesday oil, 13:00 Treasury auction results (a free calendar), 14:00 FOMC.
    - **Trigger:** a driver in {SPY, TLT, USO, GLD, HYG} moves at least 3σ in 5 minutes. Followers are high-|β| ETFs and stocks that have made less than half the implied move.
    - **Trade:** minutes 6-10 after the release, to the MOC.
    - **Expected:** stocks 5-10 bp, ETFs 3-6 bp.
    - **Kill:** stocks below 5 bp and ETFs below 3 bp.
    - **Effort:** M.
23. **Sibling-ETF dislocations.**
    - **Pairs:** KBE-KRE, XLE-XOP, XOP-OIH, IBB-XBI, XHB-ITB, XLF-KBE, XLY-XRT, QQQ-XLK, HYG-LQD.
    - **Trade:** a 30-minute spread of at least 4σ; fade both legs to the close.
    - **Expected:** 3-8 bp.
    - **Kill:** below cost + 1 bp.
    - **Effort:** S.
24. **Beta compression on basket days.**
    - **Trigger:** |SPY| ≥ 1.5% with SPY's volume share in its top decile. Score = (1−β) × SPY move × passive ownership.
    - **Trade:** 15:30→next close.
    - **Expected:** 5-10 bp; low prior.
    - **Kill:** t below 2.
    - **Effort:** M.
25. **Twin share classes.**
    - **Pairs:** GOOG/GOOGL, BRK.A/B, FOX/FOXA, NWS/NWSA, DISCA/DISCK, UA/UAA and others.
    - **Trade:** at 15:44, the log ratio minus its 20-day median at 2σ or more; long the cheap class, short the rich, at MOC; exit at 0.5σ or after 5 sessions.
    - **Expected:** 5-15 bp, 100-200 a year.
    - **Kill:** net below 2 bp.
    - **Effort:** S.

## E. Flow signatures, execution alpha and conditional versions

26. **TRF jump decomposition.**
    - **Split:** `trf_volume_share_1530` into retail (sub-penny) and the institutional remainder; find which part carries `ix_trf_chg1_1530`.
    - **Trade:** the top 1% with no news, MOC→next MOC.
    - **Expected:** 5-10 bp.
    - **Kill:** below 4 bp, or all of it from 2019.
    - **Effort:** S.
27. **Auction-leg atlas of the daily library.**
    - **Method:** run every library, ix and rx score through `auction.evaluate` (overnight and intraday legs, tails of 1%, 2% and 5%). Select on 2012-2015, confirm on 2016-2019. Leave out the `panel.vwap` alphas.
    - **Expected:** several at 4-6 bp; a composite 1.5-3 bp above composite B.
    - **Kill:** nothing passes both halves.
    - **Effort:** S-M.
28. **Auction router for the daily book.**
    - **Venues:** for each combiner order, choose among the 15:30-15:55 VWAP, MOC, next MOO, and half MOC / half LOC, by walk-forward predicted drift net of venue cost.
    - **Predictors:** close seasonality, the tug-of-war signal, retail imbalance, the 15:00-15:30 return, extension, and the flows from ideas 7-11 and 19.
    - **Expected:** 0.5-1.5 bp saved per order, about 50 bp a year per bp saved.
    - **Kill:** below 0.5 bp out of sample.
    - **Effort:** M-L.
29. **Passive entry with trade-through fills.**
    - **Fill rule:** a limit order at the last close minus the quoted half-spread fills at L in the first minute whose low is at least a tick through L; abandon after W minutes, or fall back to MOC.
    - **Apply to:** close seasonality, the 10:00 exit of opening seasonality, C1's one-hour exit, and book orders.
    - **Expected:** close seasonality net +1.5 to +3 bp.
    - **Kill:** net at or below zero.
    - **Effort:** M.
30. **Earnings gap path quality.**
    - **Split:** the gap into the headline window, the after-hours remainder and pre-market. "Confirmed" means later windows have the same sign and are at least a quarter of the headline move; "rejected" means a retrace of half or more.
    - **Trade:** MOO→MOC for confirmed names; skip rejected ones.
    - **Expected:** 30-40 bp on about 60% of auction C's trades.
    - **Kill:** confirmed minus rejected below 8 bp.
    - **Effort:** S-M. Overlaps the information lens's idea 16.
31. **Capital-state gating of the overextension fade.**
    - **Trade:** C1 and C2 only when the fade book's trailing 5-day gross, SPY's 5-day return or the trigger count is above its median.
    - **Protocol:** fit on 2012-2015, confirm on 2016-2019.
    - **Expected:** +5 bp on the kept half.
    - **Effort:** S.

## The agent's top 10

1. LOC ladder (1).
2. Auction router (28).
3. Auction-leg atlas (27).
4. Imbalance-publication footprint (3).
5. Retail-attention MOO fade (6).
6. S&P share true-up (7).
7. Passive entry (29).
8. Leveraged sector ETF residual (10).
9. Rule 201 discontinuity (16).
10. Dividend calendar (13).

Runners-up: the LOO ladder (2), earnings gap path (30), buyback clock (19) and vol-control clock (11).

## Moonshots

1. **A closing-flow forecaster:** all signed closing-imbalance predictors in one model, traded with MOC, LOC and offset orders.
2. **Tape forensics:** re-stream the trade files (about 12 hours) and keep, per bucket:
   - signed intermarket-sweep volume;
   - qualified-contingent-trade prints (an option-flow proxy);
   - midpoint dark prints;
   - venue mix;
   - the retail imbalance.
3. **A quant-deleveraging detector:** an intraday mark of the library composite book; a 3σ loss by 11:00 marks forced unwinds.
4. **Targeted quote fetching:** NBBO quotes for the windows around triggers only, plus a queue-aware fill simulator, to reopen the 30-60 minute holds.
5. **Volatility-product rebalance into 16:15:** needs minute bars for VXX, XIV, UVXY and SVXY; the sample is about 2016 to Feb 2018.
